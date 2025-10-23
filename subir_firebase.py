import csv
import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime

def inicializar_firebase():
    print("🔐 Inicializando conexión con Firebase...")
    cred = credentials.Certificate('firebase-credentials.json')
    firebase_admin.initialize_app(cred)
    db = firestore.client()
    print("✅ Conexión establecida\n")
    return db

def leer_csv(nombre_archivo='datos_ambientales_tec.csv'):
    print(f"📖 Leyendo '{nombre_archivo}'...")
    datos = []
    with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            datos.append({
                'fecha': fila['fecha'],
                'hora': fila['hora'],
                'temperatura': float(fila['temperatura']),
                'humedad': float(fila['humedad']),
                'viento': float(fila['viento'])
            })
    print(f"✅ {len(datos)} registros leídos\n")
    return datos

def subir_a_firebase(db, datos):
    print("☁️ Subiendo datos a Firebase...")
    coleccion = db.collection('datos_ambientales')
    contador = 0
    batch_size = 50
    batch = db.batch()
    
    for i, registro in enumerate(datos):
        doc_id = f"{registro['fecha']}_{registro['hora'].replace(':', '')}"
        doc_ref = coleccion.document(doc_id)
        
        registro['timestamp'] = datetime.strptime(
            f"{registro['fecha']} {registro['hora']}", 
            '%Y-%m-%d %H:%M'
        )
        
        batch.set(doc_ref, registro)
        contador += 1
        
        if contador % batch_size == 0:
            batch.commit()
            print(f"   ✓ {contador}/{len(datos)} registros...")
            batch = db.batch()
    
    if contador % batch_size != 0:
        batch.commit()
    
    print(f"\n✅ {contador} registros subidos exitosamente\n")

def main():
    print("\n" + "=" * 70)
    print("🔥 SUBIR DATOS A FIREBASE")
    print("=" * 70 + "\n")
    
    try:
        db = inicializar_firebase()
        datos = leer_csv('datos_ambientales_tec.csv')
        subir_a_firebase(db, datos)
        print("✨ Proceso completado!\n")
    except FileNotFoundError:
        print("❌ Error: 'datos_ambientales_tec.csv' no encontrado")
        print("   Ejecuta primero 'python script.py'\n")
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")

if __name__ == "__main__":
    main()
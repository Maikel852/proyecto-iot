import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime
import os

def verificar_credenciales():
    """Verifica que el archivo de credenciales exista"""
    print("=" * 70)
    print("🔍 PASO 1: VERIFICANDO CREDENCIALES")
    print("=" * 70)
    
    # Mostrar directorio actual
    print(f"📁 Directorio actual: {os.getcwd()}")
    print("\n📋 Archivos en este directorio:")
    
    archivos = os.listdir('.')
    for archivo in sorted(archivos):
        if os.path.isfile(archivo):
            size = os.path.getsize(archivo)
            print(f"   - {archivo} ({size} bytes)")
    
    print("\n🔍 Buscando 'firebase-credentials.json'...")
    
    # Intentar varias variaciones del nombre
    posibles_nombres = [
        'firebase-credentials.json',
        'firebase_credentials.json',
        'Firebase-credentials.json',
        'firebase-Credentials.json'
    ]
    
    for nombre in posibles_nombres:
        if os.path.exists(nombre):
            print(f"✅ Archivo encontrado como: '{nombre}'")
            # Si tiene un nombre diferente, sugerir renombrarlo
            if nombre != 'firebase-credentials.json':
                print(f"⚠️  NOTA: El archivo se llama '{nombre}'")
                print(f"   Renómbralo a 'firebase-credentials.json' para que funcione")
            return True
    
    print("❌ ERROR: 'firebase-credentials.json' NO encontrado")
    print("   El archivo debe estar en el mismo directorio que este script")
    return False

def verificar_csv():
    """Verifica que el archivo CSV exista"""
    print("\n" + "=" * 70)
    print("🔍 PASO 2: VERIFICANDO ARCHIVO CSV")
    print("=" * 70)
    
    if os.path.exists('datos_ambientales_tec.csv'):
        print("✅ Archivo 'datos_ambientales_tec.csv' encontrado")
        
        # Contar líneas
        with open('datos_ambientales_tec.csv', 'r') as f:
            lineas = len(f.readlines()) - 1  # -1 por el header
        print(f"📊 Registros en CSV: {lineas}")
        return True
    else:
        print("❌ ERROR: 'datos_ambientales_tec.csv' NO encontrado")
        print("   Ejecuta primero: python script.py")
        return False

def conectar_firebase():
    """Conecta con Firebase"""
    print("\n" + "=" * 70)
    print("🔍 PASO 3: CONECTANDO CON FIREBASE")
    print("=" * 70)
    
    try:
        cred = credentials.Certificate('firebase-credentials.json')
        firebase_admin.initialize_app(cred)
        db = firestore.client()
        print("✅ Conexión a Firebase exitosa")
        return db
    except Exception as e:
        print(f"❌ ERROR al conectar: {str(e)}")
        return None

def verificar_datos_firebase(db):
    """Verifica los datos en Firebase"""
    print("\n" + "=" * 70)
    print("🔍 PASO 4: VERIFICANDO DATOS EN FIREBASE")
    print("=" * 70)
    
    try:
        # Obtener todos los documentos
        docs = list(db.collection('datos_ambientales').stream())
        
        if not docs:
            print("❌ La colección 'datos_ambientales' está VACÍA")
            print("   Ejecuta: python subir_firebase.py")
            return False
        
        total = len(docs)
        print(f"✅ Documentos encontrados: {total}")
        
        # Analizar datos
        print("\n📊 ANÁLISIS DE DATOS:")
        print("-" * 70)
        
        fechas = set()
        temperaturas = []
        humedades = []
        vientos = []
        
        for doc in docs:
            data = doc.to_dict()
            fechas.add(data.get('fecha', 'N/A'))
            temperaturas.append(data.get('temperatura', 0))
            humedades.append(data.get('humedad', 0))
            vientos.append(data.get('viento', 0))
        
        # Mostrar estadísticas
        print(f"📅 Fechas únicas: {len(fechas)}")
        print(f"   Rango: {min(fechas)} → {max(fechas)}")
        
        print(f"\n🌡️  TEMPERATURA:")
        print(f"   Mínima: {min(temperaturas):.1f}°C")
        print(f"   Máxima: {max(temperaturas):.1f}°C")
        print(f"   Promedio: {sum(temperaturas)/len(temperaturas):.1f}°C")
        
        print(f"\n💧 HUMEDAD:")
        print(f"   Mínima: {min(humedades):.1f}%")
        print(f"   Máxima: {max(humedades):.1f}%")
        print(f"   Promedio: {sum(humedades)/len(humedades):.1f}%")
        
        print(f"\n🌬️  VIENTO:")
        print(f"   Mínima: {min(vientos):.1f} km/h")
        print(f"   Máxima: {max(vientos):.1f} km/h")
        print(f"   Promedio: {sum(vientos)/len(vientos):.1f} km/h")
        
        # Mostrar muestra de documentos
        print("\n" + "-" * 70)
        print("📋 MUESTRA DE LOS PRIMEROS 5 DOCUMENTOS:")
        print("-" * 70)
        print(f"{'ID Documento':<25} {'Fecha':<12} {'Hora':<8} {'Temp':<8} {'Hum':<8} {'Viento'}")
        print("-" * 70)
        
        for i, doc in enumerate(docs[:5]):
            data = doc.to_dict()
            print(f"{doc.id:<25} {data.get('fecha', 'N/A'):<12} {data.get('hora', 'N/A'):<8} "
                  f"{data.get('temperatura', 0):<8.1f} {data.get('humedad', 0):<8.1f} "
                  f"{data.get('viento', 0):.1f}")
        
        return True
        
    except Exception as e:
        print(f"❌ ERROR al verificar datos: {str(e)}")
        return False

def verificar_estructura_documento(db):
    """Verifica la estructura de un documento"""
    print("\n" + "=" * 70)
    print("🔍 PASO 5: VERIFICANDO ESTRUCTURA DE DOCUMENTOS")
    print("=" * 70)
    
    try:
        docs = list(db.collection('datos_ambientales').limit(1).stream())
        
        if not docs:
            print("❌ No hay documentos para verificar")
            return False
        
        doc = docs[0]
        data = doc.to_dict()
        
        campos_requeridos = ['fecha', 'hora', 'temperatura', 'humedad', 'viento', 'timestamp']
        campos_encontrados = list(data.keys())
        
        print("📝 Campos encontrados en el documento:")
        for campo in campos_encontrados:
            tipo = type(data[campo]).__name__
            valor = data[campo]
            
            if campo == 'timestamp':
                valor = valor.strftime('%Y-%m-%d %H:%M:%S') if hasattr(valor, 'strftime') else str(valor)
            
            print(f"   ✓ {campo:<15} ({tipo:<10}): {valor}")
        
        # Verificar campos faltantes
        faltantes = [c for c in campos_requeridos if c not in campos_encontrados]
        if faltantes:
            print(f"\n⚠️  Campos faltantes: {', '.join(faltantes)}")
        else:
            print("\n✅ Todos los campos requeridos están presentes")
        
        return True
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return False

def verificar_fechas_especificas(db):
    """Verifica datos para las fechas que usa la página web"""
    print("\n" + "=" * 70)
    print("🔍 PASO 6: VERIFICANDO FECHAS ESPECÍFICAS DE LA PÁGINA WEB")
    print("=" * 70)
    
    fechas_prueba = ['2025-10-01', '2025-10-05', '2025-10-10']
    
    for fecha in fechas_prueba:
        try:
            docs = list(db.collection('datos_ambientales').where('fecha', '==', fecha).stream())
            count = len(docs)
            
            if count > 0:
                print(f"✅ {fecha}: {count} registros encontrados")
            else:
                print(f"⚠️  {fecha}: 0 registros (puede ser normal si no hay datos para esta fecha)")
                
        except Exception as e:
            print(f"❌ {fecha}: Error - {str(e)}")

def main():
    print("\n" + "=" * 70)
    print("🔬 VERIFICADOR COMPLETO DEL SISTEMA IoT")
    print("   TEC San Carlos - Diagnóstico de Firebase")
    print("=" * 70 + "\n")
    
    # Paso 1: Verificar credenciales
    if not verificar_credenciales():
        print("\n❌ PROCESO DETENIDO: Faltan credenciales de Firebase")
        return
    
    # Paso 2: Verificar CSV
    if not verificar_csv():
        print("\n⚠️  ADVERTENCIA: No hay CSV para subir datos")
        print("   Puedes continuar para verificar datos existentes en Firebase\n")
    
    # Paso 3: Conectar a Firebase
    db = conectar_firebase()
    if not db:
        print("\n❌ PROCESO DETENIDO: No se pudo conectar a Firebase")
        return
    
    # Paso 4: Verificar datos
    if not verificar_datos_firebase(db):
        print("\n❌ No hay datos en Firebase")
        print("   👉 Ejecuta: python subir_firebase.py")
        return
    
    # Paso 5: Verificar estructura
    verificar_estructura_documento(db)
    
    # Paso 6: Verificar fechas específicas
    verificar_fechas_especificas(db)
    
    # Resumen final
    print("\n" + "=" * 70)
    print("✅ VERIFICACIÓN COMPLETA")
    print("=" * 70)
    print("\n📋 SIGUIENTE PASO:")
    print("   Abre 'index.html' en tu navegador para ver la página web")
    print("   Debería mostrar: '✅ Conectado (X registros)'\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Proceso interrumpido por el usuario")
    except Exception as e:
        print(f"\n❌ ERROR INESPERADO: {str(e)}")
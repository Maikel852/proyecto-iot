import csv
import math
import random
from datetime import datetime, timedelta

def generar_temperatura(hora, dia):
    """
    Genera temperatura realista para Santa Clara, San Carlos
    Patrón: Mínima en madrugada (5-6 AM), máxima al mediodía (12-2 PM)
    Rango: 19°C - 31°C
    """
    # Temperatura base usando función coseno (ciclo de 24 horas)
    # Desplazamos el pico a las 14:00 (2 PM)
    temp_base = 25 - 6 * math.cos((hora - 14) * math.pi / 12)
    
    # Variación por día (simula cambios climáticos día a día)
    variacion_diaria = math.sin(dia * math.pi / 5) * 1.5
    
    # Ruido aleatorio para simular fluctuaciones naturales
    ruido = random.uniform(-1.5, 1.5)
    
    temperatura = temp_base + variacion_diaria + ruido
    
    # Asegurar que esté en el rango 19-31°C
    temperatura = max(19.0, min(31.0, temperatura))
    
    return round(temperatura, 1)

def generar_humedad(temperatura, hora):
    """
    Genera humedad inversamente proporcional a la temperatura
    Rango: 80% - 95%
    Mayor humedad en la noche y madrugada
    """
    # Humedad base inversamente proporcional a temperatura
    humedad_base = 95 - (temperatura - 19) * 1.2
    
    # Mayor humedad en la noche (0-6 AM)
    if hora < 6 or hora > 20:
        humedad_base += 3
    
    # Ruido aleatorio
    ruido = random.uniform(-2, 2)
    
    humedad = humedad_base + ruido
    
    # Asegurar que esté en el rango 80-95%
    humedad = max(80.0, min(95.0, humedad))
    
    return round(humedad, 1)

def generar_viento(hora):
    """
    Genera velocidad del viento
    Patrón: Más fuerte durante el día (10 AM - 4 PM)
    Rango: 5 - 12 km/h
    """
    # Viento base usando función seno (más fuerte al mediodía)
    viento_base = 8 + 3 * math.sin(hora * math.pi / 12)
    
    # Ruido aleatorio
    ruido = random.uniform(-1.5, 1.5)
    
    viento = viento_base + ruido
    
    # Asegurar que esté en el rango 5-12 km/h
    viento = max(5.0, min(12.0, viento))
    
    return round(viento, 1)

def generar_datos_sinteticos(dias=10, intervalo_minutos=30):
    """
    Genera datos sintéticos para el período especificado
    
    Parámetros:
    - dias: Número de días a generar (por defecto 10)
    - intervalo_minutos: Frecuencia de lecturas en minutos (por defecto 30)
    
    Retorna:
    Lista de diccionarios con los datos generados
    """
    datos = []
    fecha_inicio = datetime(2025, 10, 1, 0, 0, 0)
    
    print(f"🔄 Generando datos sintéticos...")
    print(f"📅 Período: {dias} días")
    print(f"⏱️  Frecuencia: cada {intervalo_minutos} minutos")
    print(f"📊 Total de registros a generar: {dias * 24 * (60 // intervalo_minutos)}\n")
    
    for dia in range(dias):
        for hora in range(24):
            for minuto in range(0, 60, intervalo_minutos):
                fecha_actual = fecha_inicio + timedelta(days=dia, hours=hora, minutes=minuto)
                
                # Generar variables con hora decimal para cálculos
                hora_decimal = hora + minuto / 60
                
                temperatura = generar_temperatura(hora_decimal, dia)
                humedad = generar_humedad(temperatura, hora)
                viento = generar_viento(hora_decimal)
                
                registro = {
                    'fecha': fecha_actual.strftime('%Y-%m-%d'),
                    'hora': fecha_actual.strftime('%H:%M'),
                    'temperatura': temperatura,
                    'humedad': humedad,
                    'viento': viento
                }
                
                datos.append(registro)
    
    print(f"✅ Datos generados exitosamente: {len(datos)} registros\n")
    return datos

def guardar_csv(datos, nombre_archivo='datos_ambientales.csv'):
    """
    Guarda los datos en formato CSV
    """
    print(f"💾 Guardando datos en '{nombre_archivo}'...")
    
    campos = ['fecha', 'hora', 'temperatura', 'humedad', 'viento']
    
    with open(nombre_archivo, 'w', newline='', encoding='utf-8') as archivo_csv:
        escritor = csv.DictWriter(archivo_csv, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(datos)
    
    print(f"✅ Archivo guardado exitosamente\n")

def mostrar_estadisticas(datos):
    """
    Muestra estadísticas de los datos generados
    """
    temperaturas = [d['temperatura'] for d in datos]
    humedades = [d['humedad'] for d in datos]
    vientos = [d['viento'] for d in datos]
    
    print("=" * 60)
    print("📊 ESTADÍSTICAS DE LOS DATOS GENERADOS")
    print("=" * 60)
    
    print("\n🌡️  TEMPERATURA (°C)")
    print(f"   Mínima: {min(temperaturas):.1f}°C")
    print(f"   Máxima: {max(temperaturas):.1f}°C")
    print(f"   Promedio: {sum(temperaturas)/len(temperaturas):.1f}°C")
    
    print("\n💧 HUMEDAD (%)")
    print(f"   Mínima: {min(humedades):.1f}%")
    print(f"   Máxima: {max(humedades):.1f}%")
    print(f"   Promedio: {sum(humedades)/len(humedades):.1f}%")
    
    print("\n🌬️  VIENTO (km/h)")
    print(f"   Mínima: {min(vientos):.1f} km/h")
    print(f"   Máxima: {max(vientos):.1f} km/h")
    print(f"   Promedio: {sum(vientos)/len(vientos):.1f} km/h")
    
    print("\n" + "=" * 60)
    print(f"📅 Período: {datos[0]['fecha']} al {datos[-1]['fecha']}")
    print(f"📈 Total de registros: {len(datos)}")
    print("=" * 60 + "\n")

def mostrar_muestra(datos, num_registros=10):
    """
    Muestra una muestra de los primeros registros
    """
    print("👀 MUESTRA DE LOS PRIMEROS REGISTROS:")
    print("-" * 70)
    print(f"{'Fecha':<12} {'Hora':<8} {'Temp(°C)':<10} {'Humedad(%)':<12} {'Viento(km/h)'}")
    print("-" * 70)
    
    for i in range(min(num_registros, len(datos))):
        d = datos[i]
        print(f"{d['fecha']:<12} {d['hora']:<8} {d['temperatura']:<10} {d['humedad']:<12} {d['viento']}")
    
    print("-" * 70 + "\n")

def main():
    """
    Función principal
    """
    print("\n" + "=" * 60)
    print("🌤️  GENERADOR DE DATOS AMBIENTALES SINTÉTICOS")
    print("    TEC San Carlos - Proyecto IoT")
    print("=" * 60 + "\n")
    
    # Generar datos (10 días, cada 30 minutos)
    datos = generar_datos_sinteticos(dias=10, intervalo_minutos=30)
    
    # Guardar en CSV
    guardar_csv(datos, 'datos_ambientales_tec.csv')
    
    # Mostrar estadísticas
    mostrar_estadisticas(datos)
    
    # Mostrar muestra
    mostrar_muestra(datos, num_registros=10)
    
    print("✨ Proceso completado exitosamente!")
    print("📁 Archivo generado: datos_ambientales_tec.csv\n")

if __name__ == "__main__":
    main()
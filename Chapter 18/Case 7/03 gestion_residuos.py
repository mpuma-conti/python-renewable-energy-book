import pandas as pd
from datetime import datetime

# Función para generar reportes diarios de emisiones
def generar_reporte_emisiones(datos_emisiones):
    reporte = datos_emisiones.groupby('tipo_gas').agg({'cantidad': 'sum'})
    reporte.to_csv(f'reporte_emisiones_{datetime.now().date()}.csv')
    print("Reporte de emisiones generado.")

# Cargar datos de emisiones
datos_emisiones = pd.read_csv('datos_emisiones.csv')

# Generar reporte diario
generar_reporte_emisiones(datos_emisiones)
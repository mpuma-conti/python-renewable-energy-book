import pandas as pd
from sklearn.ensemble import IsolationForest

# Cargar datos históricos de sensores
datos = pd.read_csv('datos_turbinas.csv')

# Entrenar modelo de detección de anomalías
modelo = IsolationForest(contamination=0.02)
modelo.fit(datos[['temperatura', 'vibracion']])

# Detectar anomalías en nuevos datos
nuevos_datos = pd.read_csv('nuevos_datos_turbinas.csv')
predicciones = modelo.predict(nuevos_datos[['temperatura', 'vibracion']])
nuevos_datos['anomalía'] = predicciones

# Generar alertas de mantenimiento
for index, row in nuevos_datos.iterrows():
    if row['anomalía'] == -1:
        print(f"Alerta: Anomalía detectada en la turbina {row['turbina_id']}. Programar mantenimiento.")
        # Integrar con sistema de gestión de mantenimiento
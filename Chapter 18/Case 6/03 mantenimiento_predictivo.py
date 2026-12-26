import pandas as pd
from sklearn.ensemble import IsolationForest

# Cargar datos de sensores de baterías y generadores
datos = pd.read_csv('datos_sensores_microred.csv')

# Entrenar modelo de detección de anomalías
modelo = IsolationForest(contamination=0.01)
modelo.fit(datos[['temperatura_bateria', 'vibracion_generador']])

# Detectar anomalías en nuevos datos
nuevos_datos = pd.read_csv('nuevos_datos_sensores_microred.csv')
predicciones = modelo.predict(nuevos_datos[['temperatura_bateria', 'vibracion_generador']])
nuevos_datos['anomalía'] = predicciones

# Generar alertas de mantenimiento
for index, row in nuevos_datos.iterrows():
    if row['anomalía'] == -1:
        print(f"Alerta: Anomalía detectada en la batería {row['bateria_id']} o en el generador {row['generador_id']}. Programar mantenimiento.")
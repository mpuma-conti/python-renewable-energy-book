import pandas as pd
from sklearn.ensemble import IsolationForest

# Cargar datos de sensores de baterías
datos = pd.read_csv('datos_baterias.csv')

# Entrenar modelo de detección de anomalías
modelo = IsolationForest(contamination=0.01)
modelo.fit(datos[['temperatura', 'carga']])

# Detectar anomalías en nuevos datos
nuevos_datos = pd.read_csv('nuevos_datos_baterias.csv')
predicciones = modelo.predict(nuevos_datos[['temperatura', 'carga']])
nuevos_datos['anomalía'] = predicciones

# Generar alertas de mantenimiento
for index, row in nuevos_datos.iterrows():
    if row['anomalía'] == -1:
        print(f"Alerta: Anomalía detectada en la batería {row['bateria_id']}. Programar mantenimiento.")
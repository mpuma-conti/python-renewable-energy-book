import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler

# Cargar modelo y scaler previamente entrenados
modelo = joblib.load('modelo_random_forest.pkl')
scaler = joblib.load('scaler.pkl')

def predecir_fallo(datos_nuevos):
    X_new = scaler.transform(datos_nuevos[['temperatura', 'vibracion', 'velocidad_viento', 'direccion_viento']])
    prediccion = modelo.predict(X_new)
    return prediccion

# Simulación de recepción de datos en tiempo real
datos_realtime = pd.read_csv('datos_realtime_turbinas.csv')
predicciones = predecir_fallo(datos_realtime)

for index, pred in datos_realtime.iterrows():
    if predicciones[index] == 1:
        print(f"Alerta: Fallo detectado en turbina {pred['turbina_id']}!")
        # Integrar con sistema de gestión de mantenimiento
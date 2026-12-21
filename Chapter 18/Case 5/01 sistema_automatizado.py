import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Cargar datos históricos de sensores
datos = pd.read_csv('datos_turbinas_eolicas.csv')

# Preprocesamiento
datos.fillna(method='ffill', inplace=True)
X = datos[['temperatura', 'vibracion', 'velocidad_viento', 'direccion_viento']]
y = datos['fallo']  # 1 si hubo fallo, 0 si no

# Dividir en conjuntos de entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Escalar los datos
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
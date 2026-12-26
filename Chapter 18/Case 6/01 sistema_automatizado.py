import pulp

# Definición del problema
problema = pulp.LpProblem("Optimización_Microred_Comunitaria", pulp.LpMinimize)

# Variables de decisión
energia_solar = pulp.LpVariable('Energia_Solar', lowBound=0, upBound=50, cat='Continuous')
energia_eolica = pulp.LpVariable('Energia_Eolica', lowBound=0, upBound=30, cat='Continuous')
carga_bateria = pulp.LpVariable('Carga_Bateria', lowBound=0, upBound=100, cat='Continuous')
descarga_bateria = pulp.LpVariable('Descarga_Bateria', lowBound=0, upBound=100, cat='Continuous')

# Función objetivo: minimizar el costo de energía importada
problema += descarga_bateria * 0.10 + (energia_solar + energia_eolica - descarga_bateria) * 0.15, "Costo_Energia"

# Restricciones
problema += energia_solar + energia_eolica + descarga_bateria - carga_bateria >= 40, "Demanda_Energia"
problema += carga_bateria <= 100, "Capacidad_Bateria"
problema += carga_bateria >= 0, "Minima_Bateria"

# Resolver el problema
problema.solve()

# Imprimir resultados
print("Estado:", pulp.LpStatus[problema.status])
print(f"Energía Solar: {energia_solar.varValue} kWh")
print(f"Energía Eólica: {energia_eolica.varValue} kWh")
print(f"Carga Batería: {carga_bateria.varValue} kWh")
print(f"Descarga Batería: {descarga_bateria.varValue} kWh")
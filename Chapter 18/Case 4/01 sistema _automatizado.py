import pulp

# Definición del problema
problema = pulp.LpProblem("Optimización_Microred", pulp.LpMaximize)

# Variables de decisión
energia_solar = pulp.LpVariable('Energia_Solar', lowBound=0, upBound=100, cat='Continuous')
energia_eolica = pulp.LpVariable('Energia_Eolica', lowBound=0, upBound=100, cat='Continuous')
carga_bateria = pulp.LpVariable('Carga_Bateria', lowBound=0, upBound=50, cat='Continuous')

# Función objetivo: Maximizar el uso de energía renovable
problema += energia_solar + energia_eolica + carga_bateria, "Uso_Energia_Renovable"

# Restricciones
problema += energia_solar + energia_eolica == 80, "Balance_Energetico"
problema += carga_bateria <= 50, "Capacidad_Bateria"
problema += carga_bateria >= 10, "Minimo_Bateria"

# Resolver el problema
problema.solve()

# Imprimir resultados
print("Estado:", pulp.LpStatus[problema.status])
print(f"Energía Solar: {energia_solar.varValue} kWh")
print(f"Energía Eólica: {energia_eolica.varValue} kWh")
print(f"Carga Batería: {carga_bateria.varValue} kWh")
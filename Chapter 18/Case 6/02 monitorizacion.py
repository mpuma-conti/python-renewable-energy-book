import dash
from dash import dcc, html
import plotly.graph_objs as go
import pandas as pd
import numpy as np

# Generación de datos simulados
np.random.seed(0)
df = pd.DataFrame({
    'Tiempo': pd.date_range(start='2024-01-01', periods=100, freq='H'),
    'Generacion_Solar': np.random.normal(loc=40, scale=5, size=100),
    'Generacion_Eolica': np.random.normal(loc=20, scale=3, size=100),
    'Consumo': np.random.normal(loc=50, scale=4, size=100),
    'Carga_Bateria': np.random.normal(loc=70, scale=10, size=100)
})

# Inicialización de la aplicación Dash
app = dash.Dash(__name__)

# Layout de la aplicación
app.layout = html.Div([
    html.H1("Dashboard de Microred Comunitaria"),
    dcc.Graph(
        id='generacion-consumo',
        figure={
            'data': [
                go.Scatter(
                    x=df['Tiempo'],
                    y=df['Generacion_Solar'],
                    mode='lines+markers',
                    name='Generación Solar (kW)'
                ),
                go.Scatter(
                    x=df['Tiempo'],
                    y=df['Generacion_Eolica'],
                    mode='lines+markers',
                    name='Generación Eólica (kW)'
                ),
                go.Scatter(
                    x=df['Tiempo'],
                    y=df['Consumo'],
                    mode='lines+markers',
                    name='Consumo (kW)'
                )
            ],
            'layout': go.Layout(
                title='Generación y Consumo de Energía',
                xaxis={'title': 'Tiempo'},
                yaxis={'title': 'Energía (kW)'}
            )
        }
    ),
    dcc.Graph(
        id='carga-bateria',
        figure={
            'data': [
                go.Scatter(
                    x=df['Tiempo'],
                    y=df['Carga_Bateria'],
                    mode='lines+markers',
                    name='Carga Batería (kWh)',
                    line=dict(color='green')
                )
            ],
            'layout': go.Layout(
                title='Estado de la Batería',
                xaxis={'title': 'Tiempo'},
                yaxis={'title': 'Carga (kWh)'}
            )
        }
    )
])

# Ejecución de la aplicación
if __name__ == '__main__':
    app.run_server(debug=True)
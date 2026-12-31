import paho.mqtt.client as mqtt
import json

def on_connect(client, userdata, flags, rc):
    print("Conectado con código de resultado " + str(rc))
    client.subscribe("planta/biomasa/combustion/#")

def on_message(client, userdata, msg):
    datos = json.loads(msg.payload.decode())
    temperatura = datos['temperatura']
    presion = datos['presion']
    concentracion_gases = datos['concentracion_gases']
    print(f"Temperatura: {temperatura} °C, Presión: {presion} bar, Gases: {concentracion_gases} ppm")
    
    # Implementar lógica de control
    if temperatura > 800:
        print("Alerta: Temperatura excesiva. Reducir flujo de biomasa.")
    elif concentracion_gases > 500:
        print("Alerta: Concentración de gases alta. Ajustar ventilación.")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect("broker.planta-biomasa.local", 1883, 60)
client.loop_forever()
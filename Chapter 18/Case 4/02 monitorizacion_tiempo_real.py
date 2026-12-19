import paho.mqtt.client as mqtt
import json

def on_connect(client, userdata, flags, rc):
    print("Conectado con código de resultado " + str(rc))
    client.subscribe("microred/energia/#")

def on_message(client, userdata, msg):
    datos = json.loads(msg.payload.decode())
    print(f"Generación Solar: {datos['solar']} kW, Generación Eólica: {datos['eolica']} kW, Consumo: {datos['consumo']} kW")
    # Implementar lógica para ajustar la distribución de energía

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect("broker.microred.local", 1883, 60)
client.loop_forever()
import paho.mqtt.client as mqtt
import json

def on_connect(client, userdata, flags, rc):
    print("Conectado con código de resultado " + str(rc))
    client.subscribe("planta/hidro/nivel_embalse")

def on_message(client, userdata, msg):
    datos = json.loads(msg.payload.decode())
    nivel = datos['nivel_embalse']
    print(f"Nivel del embalse: {nivel} m³")
    if nivel < 450:
        print("Alerta: Nivel del embalse bajo. Ajustando flujos.")
        # Implementar lógica para aumentar flujos
    elif nivel > 550:
        print("Alerta: Nivel del embalse alto. Ajustando flujos.")
        # Implementar lógica para reducir flujos

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect("broker.planta-hidro.local", 1883, 60)
client.loop_forever()
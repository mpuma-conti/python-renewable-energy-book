import paho.mqtt.client as mqtt
import json
import time

def on_connect(client, userdata, flags, rc):
    print("Conectado con código de resultado " + str(rc))
    client.subscribe("planta/biomasa/combustion/#")

def on_message(client, userdata, msg):
    datos = json.loads(msg.payload.decode())
    temperatura = datos['temperatura']
    presion = datos['presion']
    concentracion_gases = datos['concentracion_gases']
    
    # Lógica de control
    if temperatura > 800:
        comando = {'accion': 'reducir_flux_biomasa'}
        client.publish("planta/biomasa/control", json.dumps(comando))
        print("Comando enviado: Reducir flujo de biomasa.")
    elif concentracion_gases > 500:
        comando = {'accion': 'aumentar_ventilacion'}
        client.publish("planta/biomasa/control", json.dumps(comando))
        print("Comando enviado: Aumentar ventilación.")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect("broker.planta-biomasa.local", 1883, 60)
client.loop_forever()
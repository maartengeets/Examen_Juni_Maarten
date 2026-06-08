import asyncio
import websockets
import ssl
import paho.mqtt.client as mqtt
import json

# --- WSS configs ---
URL = "wss/192.168.0.35:8443/ws"
API_KEY = "C9D2P5"  # API-Key Maarten

# --- Mosquitto configs ---
BROKER = "mosquitto"
TOPIC = "data"

ssl_context = ssl.create_default_context()
ssl_context.load_verify_locations("cert.pem")

mqtt_client = mqtt.Client()

async def client():
    print("Verbinden met de server...")

    try:
        async with websockets.connect(URL, ssl=ssl_context) as ws:
            print("Verbonden met de server.")

            # authorization
            await ws.send(API_KEY)
            print(f"API {API_KEY} verzonden, wacht op bevestiging...")

            # initiële response
            naam = await ws.recv()
            print("Initieel bericht ontvangen:", naam)

            counter = 1

            while True:
                await ws.send("get")
                print(f"{counter}: Get-commando verzonden, wacht op antwoord...")

                msg = await ws.recv()
                print(f"{counter} - {naam}: {msg}")

                await asyncio.sleep(5)  # wacht 5 seconden voordat je het volgende bericht stuurt
                counter += 1

    except Exception as e:
        print("Fout opgetreden:", e)

print("Starten Broker...")
mqtt_client.connect(BROKER, 1883, 60)

print("Starten client...")
asyncio.run(client())
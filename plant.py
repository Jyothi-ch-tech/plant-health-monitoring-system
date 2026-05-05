import Adafruit_DHT
import RPi.GPIO as GPIO
import time
import json
import paho.mqtt.client as mqtt

# -------- GPIO SETUP --------
RELAY_PIN = 17
SOIL_PIN = 18   # digital soil sensor output

GPIO.setmode(GPIO.BCM)
GPIO.setup(RELAY_PIN, GPIO.OUT)
GPIO.setup(SOIL_PIN, GPIO.IN)

# -------- DHT SETUP --------
DHT_SENSOR = Adafruit_DHT.DHT11
DHT_PIN = 4

# -------- MQTT SETUP --------
BROKER = "broker.hivemq.com"
TOPIC = "plant/simple"

client = mqtt.Client()
client.connect(BROKER, 1883, 60)

# -------- MAIN LOOP --------
while True:
    humidity, temperature = Adafruit_DHT.read(DHT_SENSOR, DHT_PIN)
    soil = GPIO.input(SOIL_PIN)

    # Soil logic (digital sensor: 0 = wet, 1 = dry)
    if soil == 1:
        GPIO.output(RELAY_PIN, GPIO.HIGH)
        pump = "ON"
        soil_status = "Dry"
    else:
        GPIO.output(RELAY_PIN, GPIO.LOW)
        pump = "OFF"
        soil_status = "Wet"

    data = {
        "temperature": temperature,
        "humidity": humidity,
        "soil": soil_status,
        "pump": pump
    }

    print("\n--- Simple Plant Monitor ---")
    print(data)

    client.publish(TOPIC, json.dumps(data))

    time.sleep(5)

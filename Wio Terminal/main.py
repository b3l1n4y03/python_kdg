import time
from machine import Pin, ADC
from umqtt.simple import MQTTClient
import dht
from tftlcd import LCD16

# MQTT-configuratie
MQTT_SERVER = SERVER
MQTT_PORT = 1883
TOPIC_BUTTON = "button"
TOPIC_TEMP = "temp"
TOPIC_HUMI = "humi"
TOPIC_AIR = "air"

# Pins en objecten
AIR_QUALITY_PIN = 0
air_quality_sensor = ADC(Pin(AIR_QUALITY_PIN))
DHT_PIN = Pin(2, Pin.IN)
dht_sensor = dht.DHT22(DHT_PIN)
BUTTON_PIN = Pin(3, Pin.IN, Pin.PULL_UP)
lcd = LCD16()

# Maak een MQTT-client
mqtt_client = MQTTClient("Wio-Terminal", MQTT_SERVER, port=MQTT_PORT)

def connect_mqtt():
    print("Connecting to MQTT broker...")
    mqtt_client.connect()
    print("MQTT connected!")

def publish_message(topic, message):
    mqtt_client.publish(topic, message)
    print(f"Published to {topic}: {message}")

def show_emergency_screen():
    lcd.fill(0xF800)  # Rood scherm
    lcd.text("EMERGENCY!", 50, 50, 0xFFFF)  # Witte tekst
    for radius in range(30, 70, 10):
        lcd.circle(80, 80, radius, 0xFFFF)  # Witte cirkels

def show_main_screen():
    lcd.fill(0x0000)  # Zwart scherm
    lcd.text("Druk op de Joystick!", 10, 10, 0xFFFF)  # Witte tekst

def read_air_quality():
    air_quality = air_quality_sensor.read_u16()
    print(f"Air Quality: {air_quality}")
    return air_quality

def read_dht():
    try:
        dht_sensor.measure()
        temp = dht_sensor.temperature()
        humi = dht_sensor.humidity()
        print(f"Temperature: {temp} Â°C, Humidity: {humi} %")
        return temp, humi
    except Exception as e:
        print("Error reading DHT sensor:", e)
        return None, None

# Setup
connect_mqtt()
show_main_screen()

# Loop
while True:
    # Check noodknop
    if not BUTTON_PIN.value():
        show_emergency_screen()
        publish_message(TOPIC_BUTTON, "Emergency Button Pressed!")
        time.sleep(5)  # Wacht even voordat we terugkeren naar hoofdscherm
        show_main_screen()

    # Lees sensorgegevens
    temp, humi = read_dht()
    air_quality = read_air_quality()

    # Publiceer MQTT-berichten
    if temp is not None and humi is not None:
        publish_message(TOPIC_TEMP, str(temp))
        publish_message(TOPIC_HUMI, str(humi))
    publish_message(TOPIC_AIR, str(air_quality))

    # Wacht 5 seconden
    time.sleep(5)
import network
import time
from machine import Pin, ADC

# WiFi-configuratie
SSID = SSID
PASSWORD = PASSWORD

# Sensor-configuratie
AIR_QUALITY_PIN = 0
air_quality_sensor = ADC(Pin(AIR_QUALITY_PIN))

def connect_wifi():
    print("Connecting to WiFi...")
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(SSID, PASSWORD)

    while not wlan.isconnected():
        print(".", end="")
        time.sleep(1)
    print("\nConnected to WiFi!")
    print("IP Address:", wlan.ifconfig()[0])

def init_sensor():
    print("Initializing air quality sensor...")
    time.sleep(5)  # Tijd voor sensorstabilisatie
    print("Sensor initialized.")

def setup():
    print("Running boot setup...")
    connect_wifi()
    init_sensor()

# Voer setup uit
setup()
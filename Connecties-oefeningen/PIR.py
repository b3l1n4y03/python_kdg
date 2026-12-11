from gpiozero import LED, MotionSensor
from time import sleep

led = LED(17)
pir = MotionSensor(23)

while True:
    pir.wait_for_motion()
    led.on()
    sleep(2)
    led.off()
    pir.wait_for_no_motion()

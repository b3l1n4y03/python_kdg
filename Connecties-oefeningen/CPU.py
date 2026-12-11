from gpiozero import CPUTemperature, LEDBarGraph
from time import sleep

cpu = CPUTemperature()
graph = LEDBarGraph(17, 27, 22, 5)

while True:
    temp = cpu.temperature
    print(f"CPU Temperature: {temp:.1f}°C")
    graph.value = temp / 100
    sleep(1)

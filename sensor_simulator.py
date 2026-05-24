import time
import math
import random

print("Starting sensor simulator...\n")

start_time = time.time()

while True:
    current_time = time.time() - start_time

    # Simulate temperature
    temperature = 30 + 5 * math.sin(current_time / 5)
    temperature += random.uniform(-0.5, 0.5)

    # Simulate pressure
    pressure = 1.2 + 0.3 * math.sin(current_time / 3)
    pressure += random.uniform(-0.05, 0.05)

    print(f"Temperature : {temperature:.2f} °C")
    print(f"Pressure    : {pressure:.2f} bar")
    print("--------------------------------")

    time.sleep(1)
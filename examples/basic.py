# 🚀 Basic example: fill and write
# 🚀 Базовый пример: заливка и отправка

from machine import Pin
from time import sleep
from FME_ws281x_fast import WS281x

# 60 LEDs on GPIO5, GRB, full brightness
strip = WS281x(pin=5, n=60, brightness=255, mode="GRB", speed=1.0)

# Fill red
strip.fill((255, 0, 0))
strip.write()
sleep(1)

# Fill green
strip.fill((0, 255, 0))
strip.write()
sleep(1)

# Fill blue
strip.fill((0, 0, 255))
strip.write()
sleep(1)

# Turn off
strip.test_off()

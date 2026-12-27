# 🔆 Brightness example: 0–255
# 🔆 Пример яркости: 0–255

from time import sleep
from FME_ws281x_fast import WS281x

strip = WS281x(pin=5, n=60, brightness=255, mode="GRB", speed=1.0)

# White at 100%
strip.fill((255, 255, 255))
strip.set_brightness(255)
strip.write()
sleep(1)

# Fade down
for b in range(255, -1, -15):
    strip.set_brightness(b)
    strip.write()
    sleep(0.05)

# Off
strip.set_brightness(0)
strip.write()

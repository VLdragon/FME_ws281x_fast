# 🎚 Speed example: change timing multiplier
# 🎚 Пример скорости: смена множителя таймингов

from time import sleep
from FME_ws281x_fast import WS281x

strip = WS281x(pin=5, n=60, brightness=128, mode="GRB", speed=1.0)

# Standard speed
strip.fill((255, 0, 0))
strip.set_speed(1.0)
strip.write()
sleep(1)

# Faster (+20%)
strip.fill((0, 255, 0))
strip.set_speed(1.2)
strip.write()
sleep(1)

# Slower (-20%)
strip.fill((0, 0, 255))
strip.set_speed(0.8)
strip.write()
sleep(1)

# Back to standard
strip.set_speed(1.0)
strip.test_off()

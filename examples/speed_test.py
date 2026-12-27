# 🧪 Diode test: 360° HSV cycle in 1 second
# 🧪 Проверка диодов: цветовой круг 360° за 1 секунду

from FME_ws281x_fast import WS281x

strip = WS281x(pin=5, n=60, brightness=255, mode="GRB", speed=1.0)

# Run 360° cycle in 1 second, 30 fps
strip.test_cycle(duration=1.0, fps=30)

# Repeat 3 times
for _ in range(3):
    strip.test_cycle(duration=1.0, fps=30)

# Off
strip.test_off()

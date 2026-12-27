# ⚡ FME_ws281x_fast

![MicroPython](https://img.shields.io/badge/MicroPython-ESP32%20%7C%20RP2040-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)
![WS281x](https://img.shields.io/badge/LED-WS2811%2FWS2812%2FWS2815-red)
![Status](https://img.shields.io/badge/Status-Active-success)

> 🚀 **Fast, lightweight WS281x driver for MicroPython**  
> ⚡ **Быстрый, лёгкий драйвер WS281x для MicroPython**

---

## 🇬🇧 English

### ✨ Features
- ⚡ Hardware acceleration: **ESP32 RMT**, **RP2040 PIO**
- 🧱 Fallback: **bitbang** for other boards
- 🎚 Speed control: `speed` multiplier (`1.0` = 800 kHz)
- 🔆 Global brightness: `0–255`
- 🌈 Color modes: `RGB`, `GRB`
- 🧪 Diode test: full **360° HSV cycle in 1 second**
- 🧩 Zero dependencies: only `machine`, `array`, `time`, `math`

### 📦 Installation

```bash
# Clone repo
git clone https://github.com/YOUR_USERNAME/FME_ws281x-fast.git

# Copy to board
mpremote cp FME_ws281x-fast/FME_ws281x_fast.py :FME_ws281x_fast.py
Or copy manually via Thonny / mpremote / rshell.

🚀 Quick Start

from FME_ws281x_fast import WS281x

strip = WS281x(
    pin=5,
    n=60,
    brightness=128,
    mode="GRB",
    speed=1.0
)

strip.fill((255, 0, 0))
strip.write()

strip.test_cycle(duration=1.0, fps=30)
strip.test_off()

📚 API

WS281x(pin, n, brightness=255, mode="GRB", speed=1.0)
Parameter	Type	Default	Description
pin	int	—	GPIO pin
n	int	—	Number of LEDs
brightness	int	255	Brightness 0–255
mode	str	"GRB"	Color order: RGB / GRB
speed	float	1.0	Speed multiplier
Methods
Method	Description
set_brightness(value)	Set brightness 0–255
set_speed(speed)	Set speed multiplier
fill(color)	Fill all LEDs
set_pixel(i, color)	Set one LED
write()	Send buffer
test_cycle(duration=1.0, fps=30)	360° color cycle
test_off()	Turn off all LEDs

⚙️ Speed Control

speed = 1.0 — standard 800 kHz

speed = 1.2 — 20% faster

speed = 0.8 — 20% slower

ESP32 RMT recalculates clock_div.
RP2040 PIO scales freq.
Bitbang scales sleep_us.

🔆 Brightness

strip = WS281x(pin=5, n=60, brightness=255)
strip.fill((255, 255, 255))
strip.write()

strip.set_brightness(64)
strip.write()

🧪 Diode Test

strip.test_cycle(duration=1.0, fps=30)

Runs a full 360° HSV cycle in 1 second.
Use it to find dead LEDs.

🖥 Platforms

Platform	Acceleration
ESP32 / S3 / C3	RMT
RP2040	PIO
Other	Bitbang

⚠️ Notes
WS281x is 8-bit per channel (24-bit RGB). 16-bit per channel is not supported by protocol.

60 LEDs/m at full white can draw ~3.6 A. Use external 5V PSU.

ESP32 outputs 3.3V; WS2812 wants 5V. Use level shifter or diode.

Always connect PSU GND and MCU GND.

🇷🇺 Русский
✨ Возможности
⚡ Аппаратное ускорение: ESP32 RMT, RP2040 PIO

🧱 Fallback: bitbang для других плат

🎚 Смена скорости: множитель speed (1.0 = 800 кГц)

🔆 Глобальная яркость: 0–255

🌈 Режимы цветов: RGB, GRB

🧪 Проверка диодов: полный цветовой круг 360° за 1 секунду

🧩 Без зависимостей: только machine, array, time, math

📦 Установка

git clone https://github.com/YOUR_USERNAME/FME_ws281x-fast.git
mpremote cp FME_ws281x-fast/FME_ws281x_fast.py :FME_ws281x_fast.py

Или скопируй вручную через Thonny / mpremote / rshell.

🚀 Быстрый старт

from FME_ws281x_fast import WS281x

strip = WS281x(
    pin=5,
    n=60,
    brightness=128,
    mode="GRB",
    speed=1.0
)

strip.fill((255, 0, 0))
strip.write()

strip.test_cycle(duration=1.0, fps=30)
strip.test_off()

📚 API
WS281x(pin, n, brightness=255, mode="GRB", speed=1.0)

Параметр	Тип	По умолчанию	Описание
pin	int	—	Пин GPIO
n	int	—	Количество диодов
brightness	int	255	Яркость 0–255
mode	str	"GRB"	Порядок цветов: RGB / GRB
speed	float	1.0	Множитель скорости

Методы

Метод	Описание
set_brightness(value)	Установить яркость 0–255
set_speed(speed)	Установить скорость
fill(color)	Залить все диоды
set_pixel(i, color)	Установить один диод
write()	Отправить буфер
test_cycle(duration=1.0, fps=30)	Цветовой круг 360°
test_off()	Выключить все диоды

⚙️ Управление скоростью

speed = 1.0 — стандарт 800 кГц

speed = 1.2 — быстрее на 20%

speed = 0.8 — медленнее на 20%

ESP32 RMT пересчитывает clock_div.
RP2040 PIO масштабирует freq.
Bitbang масштабирует sleep_us.

🔆 Яркость

strip = WS281x(pin=5, n=60, brightness=255)
strip.fill((255, 255, 255))
strip.write()

strip.set_brightness(64)
strip.write()

🧪 Проверка диодов

strip.test_cycle(duration=1.0, fps=30)

Полный круг HSV за 1 секунду.
Удобно для поиска мёртвых диодов.

🖥 Платформы

Платформа	Ускорение
ESP32 / S3 / C3	RMT
RP2040	PIO
Другие	Bitbang

⚠️ Примечания

WS281x — 8 бит на канал (24-бит RGB). 16 бит на канал протокол не поддерживает.

60 диодов/м на полной белой яркости жрут ~3.6 А. Нужен отдельный БП 5V.

ESP32 выдаёт 3.3V; WS2812 хочет 5V. Нужен level shifter или диод.

Всегда соединяй GND БП и GND MCU.

📁 Repository Structure

FME_ws281x-fast/
├── FME_ws281x_fast.py   # ⚡ main driver
├── README.md            # 📄 this file
├── LICENSE              # 📜 MIT
└── examples/
    ├── basic.py         # 🚀 basic fill/write
    ├── brightness.py    # 🔆 brightness test
    ├── speed.py         # 🎚 speed test
    └── diode_test.py    # 🧪 360° cycle test

📄 License
MIT License. See LICENSE.

👤 Author
VLdragon — GitHub

⭐ Support
If this project helps you — give it a star! ⭐
Если проект полезен — поставь звезду! ⭐

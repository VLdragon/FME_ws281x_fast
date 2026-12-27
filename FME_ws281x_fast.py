# ws281x_fast.py
import machine
import array
import time
import math


class WS281x:
    """
    Быстрая библиотека для WS281x (WS2811/WS2812/WS2815) на MicroPython.
    Поддержка: ESP32 (RMT), RP2040 (PIO), fallback bitbang.
    Возможности: скорость (speed), яркость (brightness 0-255), режимы RGB/GRB/RGBW,
                 проверка диодов (test_cycle).
    """

    def __init__(self, pin, n, brightness=255, mode="GRB", speed=1.0):
        self.n = n
        self.brightness = max(0, min(255, int(brightness)))
        self.mode = mode
        self.speed = speed
        self.pin = machine.Pin(pin, machine.Pin.OUT)
        self.buf = array.array("I", [0] * n)
        self._platform = self._detect()
        self._init_platform()

    # ---------- Платформа ----------
    def _detect(self):
        if hasattr(machine, "RMT"):
            return "esp32_rmt"
        elif hasattr(machine, "PIO"):
            return "rp2_pio"
        return "bitbang"

    def _init_platform(self):
        if self._platform == "esp32_rmt":
            import esp32
            clock_div = max(1, int(8 / self.speed))
            self.rmt = esp32.RMT(0, pin=self.pin, clock_div=clock_div)
        elif self._platform == "rp2_pio":
            from rp2 import PIO, StateMachine, asm_pio

            @asm_pio(sideset_init=PIO.OUT_LOW, out_shiftdir=PIO.SHIFT_LEFT,
                     autopull=True, pull_thresh=24)
            def ws2812():
                T1 = 2
                T2 = 5
                T3 = 3
                label("bitloop")
                out(x, 1).side(0)[T3 - 1]
                jmp(not_x, "do_zero").side(1)[T1 - 1]
                jmp("bitloop").side(1)[T2 - 1]
                label("do_zero")
                nop().side(0)[T2 - 1]

            freq = int(8_000_000 * self.speed)
            self.sm = StateMachine(0, ws2812, freq=freq, sideset_base=self.pin)
            self.sm.active(1)
        else:
            pass  # bitbang

    # ---------- Настройки ----------
    def set_speed(self, speed):
        self.speed = speed
        if self._platform in ("esp32_rmt", "rp2_pio"):
            self._init_platform()

    def set_brightness(self, value):
        self.brightness = max(0, min(255, int(value)))

    # ---------- Упаковка ----------
    def _scale(self, val):
        if self.brightness == 255:
            return val
        return (val * self.brightness) // 255

    def _pack(self, color):
        r, g, b = color
        r = self._scale(r)
        g = self._scale(g)
        b = self._scale(b)
        if self.mode == "RGB":
            return (r << 16) | (g << 8) | b
        elif self.mode == "GRB":
            return (g << 16) | (r << 8) | b
        else:  # RGBW (если 4 канала — b игнорируется, w добавляется)
            return (r << 16) | (g << 8) | b

    def _unpack(self, val):
        r = (val >> 16) & 0xFF
        g = (val >> 8) & 0xFF
        b = val & 0xFF
        return (r, g, b)

    # ---------- Пиксели ----------
    def __setitem__(self, i, color):
        if 0 <= i < self.n:
            self.buf[i] = self._pack(color)

    def __getitem__(self, i):
        if 0 <= i < self.n:
            return self._unpack(self.buf[i])
        return (0, 0, 0)

    def set_pixel(self, i, color):
        self.__setitem__(i, color)

    def fill(self, color):
        packed = self._pack(color)
        for i in range(self.n):
            self.buf[i] = packed

    # ---------- Отправка ----------
    def write(self):
        if self._platform == "esp32_rmt":
            self.rmt.write(self._make_rmt_data())
        elif self._platform == "rp2_pio":
            self.sm.put(self._make_pio_data())
        else:
            self._bitbang()

    def _make_rmt_data(self):
        data = []
        for i in range(self.n):
            val = self.buf[i]
            for b in [val >> 24, val >> 16, val >> 8, val]:
                for bit in range(7, -1, -1):
                    if (b >> bit) & 1:
                        data.append(0b1100000011000000)
                    else:
                        data.append(0b1000000011000000)
        return data

    def _make_pio_data(self):
        return self.buf

    def _bitbang(self):
        t0h = max(1, int(0.4 * self.speed))
        t1h = max(1, int(0.8 * self.speed))
        for i in range(self.n):
            val = self.buf[i]
            for b in [val >> 24, val >> 16, val >> 8, val]:
                for bit in range(7, -1, -1):
                    if (b >> bit) & 1:
                        self.pin(1)
                        time.sleep_us(t1h)
                        self.pin(0)
                        time.sleep_us(max(1, int(0.45 * self.speed)))
                    else:
                        self.pin(1)
                        time.sleep_us(t0h)
                        self.pin(0)
                        time.sleep_us(max(1, int(0.85 * self.speed)))
        time.sleep_us(50)

    # ---------- Проверка диодов ----------
    def _hsv_to_rgb(self, h, s=1.0, v=1.0):
        h = h % 360.0
        c = v * s
        x = c * (1 - abs((h / 60.0) % 2 - 1))
        m = v - c
        if h < 60:
            r, g, b = c, x, 0
        elif h < 120:
            r, g, b = x, c, 0
        elif h < 180:
            r, g, b = 0, c, x
        elif h < 240:
            r, g, b = 0, x, c
        elif h < 300:
            r, g, b = x, 0, c
        else:
            r, g, b = c, 0, x
        return (int((r + m) * 255), int((g + m) * 255), int((b + m) * 255))

    def test_cycle(self, duration=1.0, fps=30):
        """
        Проверка диодов: цветовой круг 360° за duration секунд.
        """
        frames = max(1, int(duration * fps))
        for frame in range(frames):
            h = (frame / frames) * 360.0
            r, g, b = self._hsv_to_rgb(h, 1.0, 1.0)
            self.fill((r, g, b))
            self.write()
            time.sleep(1.0 / fps)

    # ---------- Тест ----------
    def test_off(self):
        self.fill((0, 0, 0))
        self.write()
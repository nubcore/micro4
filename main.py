from machine import Pin, PWM, SoftI2C
from neopixel import NeoPixel
from time import sleep_ms
import ssd1306

i2c = SoftI2C(sda=Pin(47), scl=Pin(48), freq=100_000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

# NeoPixel GRBW
np = NeoPixel(Pin(6), 1, bpp=4)

oled.rotate(0)
oled.text('NUBcore', 0, 0, 1)
oled.show()

def blink():
 while 1:
  oled.invert(1)
  np.fill((10,0,0,0))
  np.write()
  sleep_ms(100)
  oled.invert(0)
  np.fill((0,0,0,5))
  np.write()
  sleep_ms(100)

blink()

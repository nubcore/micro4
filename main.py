from machine import Pin
from neopixel import NeoPixel
from time import sleep_ms

# LCD backlight enable
bl = Pin(Pin(23), Pin.OUT)

# NeoPixel (on back)
np = NeoPixel(Pin(26), 1)

def blink():
 while 1:
  bl.on()
  np.fill((10,0,0))
  np.write()
  sleep_ms(100)
  bl.off()
  np.fill((0,0,0))
  np.write()
  sleep_ms(100)

blink()

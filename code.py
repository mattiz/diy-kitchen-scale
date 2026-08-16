# SPDX-FileCopyrightText: 2021 ladyada for Adafruit Industries
# SPDX-License-Identifier: MIT

"""
This test will initialize the display using displayio and draw a solid white
background, a smaller black rectangle, and some white text.
"""

import board
import displayio
import busio

import time
import digitalio
from adafruit_hx711.hx711 import HX711
from adafruit_hx711.analog_in import AnalogIn


data = digitalio.DigitalInOut(board.GP4)
data.direction = digitalio.Direction.INPUT
clock = digitalio.DigitalInOut(board.GP6)
clock.direction = digitalio.Direction.OUTPUT

hx711 = HX711(data, clock)
channel_a = AnalogIn(hx711, HX711.CHAN_A_GAIN_128)




try:
    from i2cdisplaybus import I2CDisplayBus

    # from fourwire import FourWire
except ImportError:
    from displayio import I2CDisplay as I2CDisplayBus

    # from displayio import FourWire

import terminalio
from adafruit_display_text import label
import adafruit_displayio_ssd1306

displayio.release_displays()

# Use for I2C
#i2c = board.I2C()  # uses board.SCL and board.SDA
i2c = busio.I2C(board.GP1, board.GP0)
# i2c = board.STEMMA_I2C()  # For using the built-in STEMMA QT connector on a microcontroller

WIDTH=128
HEIGHT=32
BORDER=5

display_bus = I2CDisplayBus(i2c, device_address=0x3C)
display = adafruit_displayio_ssd1306.SSD1306(display_bus, width=WIDTH, height=HEIGHT)
display.rotation = 180

# Make the display context
splash = displayio.Group()
display.root_group = splash

color_bitmap = displayio.Bitmap(WIDTH, HEIGHT, 1)
color_palette = displayio.Palette(1)
color_palette[0] = 0xFFFFFF  # White

bg_sprite = displayio.TileGrid(color_bitmap, pixel_shader=color_palette, x=0, y=0)
splash.append(bg_sprite)

# Draw a smaller inner rectangle
inner_bitmap = displayio.Bitmap(WIDTH - BORDER * 2, HEIGHT - BORDER * 2, 1)
inner_palette = displayio.Palette(1)
inner_palette[0] = 0x000000  # Black
inner_sprite = displayio.TileGrid(
    inner_bitmap, pixel_shader=inner_palette, x=BORDER, y=BORDER
)
splash.append(inner_sprite)

# Draw a label
text = "Kalibrerer vekt"
text_area = label.Label(
    terminalio.FONT, text=text, color=0xFFFFFF, x=25, y=HEIGHT // 2 - 1
)
splash.append(text_area)


#time.sleep(1)
#hx711.tare_value_a = channel_a.value

def read_average(times):
    sum = 0
    for i in range(times):
        sum += channel_a.value
        time.sleep(0.001)
    return sum / times


# Kalibrering av vekt:
# - Legg på 1 kg vekt (1000g)
# - Les av tall fra ADC
# - Finn omregningsfaktoren med <målt tall> / 1000
#
# https://github.com/bogde/HX711/issues/70#issuecomment-634475201

#time.sleep(1)
#OFFSET = read_average(3)
OFFSET = 4294511616
print(f"{OFFSET:f}")
SCALE = 438.028328612

while True:
    val = read_average(3) - OFFSET
    val_in_g = (val) / SCALE
    print(f"Reading: {val:f} --> {val_in_g}")
    text_area.text = "{:3.0f} gram".format(val_in_g)
    time.sleep(0.5)


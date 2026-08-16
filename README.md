# Digital Scale (RP2040-Zero + HX711 + OLED)

A DIY digital scale project built with a load cell, HX711 amplifier/ADC module, RP2040-Zero microcontroller, and an I2C OLED display programmed in CircuitPython.

---

![Project image](./images/diy-kitchen-scale.jpg)

## 🛠 Bill of Materials (BOM)

| Component | Description / Specification | Quantity | Notes |
| :--- | :--- | :---: | :--- |
| **Microcontroller** | Waveshare RP2040-Zero | 1 | USB-C connection, Raspberry Pi RP2040 chip |
| **ADC / Scale Module** | HX711 24-bit ADC for load cells | 1 | Green PCB for weight measurement |
| **Load Cell** | Strain gauge weight sensor | 1 | Mounted inside acrylic frame |
| **Display** | 0.91" OLED Display (I2C, 128x32, SSD1306) | 1 | Default I2C address: `0x3C` |
| **Breadboard** | Half-size breadboard (400 tie-points) | 1 | Standard prototyping board |
| **Wiring** | Jumper wires (Male-to-Female, Male-to-Male) | Multiple | Circuit connections |
| **Mechanical Frame** | Laser-cut acrylic plates + screws/spacers | 1 set | Holds the load cell assembly stable |

---

## 🔌 Wiring Diagram

### 1. Load Cell to HX711
Connect the four wires from the load cell to the terminal/solder pads on the HX711 module:

| Load Cell Wire | HX711 Pin | Description |
| :--- | :--- | :--- |
| **Red** | `E+` | Excitation + (Power) |
| **Black** | `E-` | Excitation - (GND) |
| **White** | `A-` | Signal - (Channel A Negative) |
| **Green** | `A+` | Signal + (Channel A Positive) |

---

### 2. HX711 to RP2040-Zero
Connect the HX711 control pins to the corresponding GPIO pins configured in the code:

| HX711 Pin | RP2040-Zero Pin | Code Reference | Description |
| :--- | :--- | :--- | :--- |
| `DT` / `DOUT` | `GP4` | `board.GP4` | Data Output (Input to MCU) |
| `SCK` / `CLK` | `GP6` | `board.GP6` | Serial Clock (Output from MCU) |
| `VCC` | `5V` (or `3.3V`) | — | Power Supply |
| `GND` | `GND` | — | Ground |

---

### 3. OLED Display (I2C) to RP2040-Zero
The OLED display communicates via I2C using the following pin mapping:

| OLED Display Pin | RP2040-Zero Pin | Code Reference | Description |
| :--- | :--- | :--- | :--- |
| `SDA` | `GP0` | `board.GP0` | I2C Data |
| `SCK` / `SCL` | `GP1` | `board.GP1` | I2C Clock |
| `VCC` | `3.3V` / `5V` | — | Power Supply |
| `GND` | `GND` | — | Ground |

---

## 📐 Connection Schematics

```text
               +----------------------------------+
               |          RP2040-Zero             |
               |                                  |
               | [5V]  [GND]  [GP0] [GP1] [GP4] [GP6]
               +--|------|------|-----|----|-----|--+
                  |      |      |     |    |     |
      +-----------+      |      |     |    |     |
      | +----------------+      |     |    |     |
      | |                       |     |    |     |
+-----v-v-----+                 |     |    |     |
| OLED Display|                 |     |    |     |
| GND  -> GND |                 |     |    |     |
| VCC  -> 5V/3V3                |     |    |     |
| SDA  -> GP0 |-----------------+     |    |     |
| SCK  -> GP1 |-----------------------+    |     |
+-------------+                            |     |
                                           |     |
                           +---------------+-----+-----+
                           |        HX711 Module       |
                           | VCC  -> 5V/3V3            |
                           | GND  -> GND               |
                           | DT   -> GP4 --------------+
                           | SCK  -> GP6 -------------------+
                           +-------------+------------------+
                                         |
                        +----------------+----------------+
                        |  E+ (Red)     E- (Black)        |
                        |  A+ (Green)   A- (White)        |
                        +----------------+----------------+
                                         |
                                  +------v-----+
                                  | Load Cell  |
                                  +------------+
```

## 💻 Software and Libraries
The code is written in CircuitPython.

Required Libraries (inside the `/lib` folder on `CIRCUITPY`):

- adafruit_hx711
- adafruit_display_text
- adafruit_displayio_ssd1306
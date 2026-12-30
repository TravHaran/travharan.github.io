Ultrasonic Rangefinder — Make 09 become 10
Electronics · Build 2 of 7
Wire the decimal counters and seven-segment displays. Test every connection with a slow pushbutton clock.

If the display reads 08, the next two pulses should produce 09 and 10. That second pulse is the one I care about. It tests both digits, the carry connection and the choice of counter all at once.

![The units counter reaches nine, enabling the tens counter on the following shared clock edge.](/art/rf-count.svg)

## Why four wires can mean two different things

Four bits represent 16 possible values. A decimal digit only needs ten of them. **Binary-coded decimal**, or BCD, gives each digit its own four bits. At 42 the tens wires carry 0100 and the units wires carry 0010, most significant bit first.

Figure 9 on page 16 of my report labels the counters 74HC161. Those are binary counters. Left to themselves they advance from nine to ten on the same four wires, where a decimal decoder expects a new digit. For this revision use two [74HC160 decade counters](https://assets.nexperia.com/documents/data-sheet/74HC160.pdf). Both see the same clock. A carry enables the next digit.

## Build a clock you can press

Use U1, the [74HC14](https://www.ti.com/product/SN74HC14). A button can bounce between open and closed several times during one press. A capacitor smooths the voltage, and the Schmitt inverter switches at different thresholds on the way up and down.

1. Connect U1.1 to +5 V through 100 kΩ and to ground through 100 nF. Connect the normally open button from U1.1 through 1 kΩ to ground.
2. Wire U1.2 to U1.3. Call U1.2 **HELD** and U1.4 **READY**. With the button pressed, HELD is high. On release, READY rises after a short delay.
3. Temporarily ground unused U1 inputs 5, 9, 11 and 13. Remove each temporary link before driving that input later.

## Wire the two digits

U10 and U12 form the right digit. U11 and U13 form the left. Use the power table in Part 1 for every IC. For **both counters**, ground pins 3–6, take pin 9 high to disable parallel loading and join the two pin 2 clock inputs.

| Connection | Units U10 | Tens U11 |
|---|---|---|
| Clock, pin 2 | READY for test | Same clock |
| Reset, pin 1 | Shared reset | Shared reset |
| Enable P, pin 7 | High for test | High for test |
| Enable T, pin 10 | High | U10.15 |
| Terminal count, pin 15 | To U11.10 | Leave open for now |

Pull the shared reset up with 10 kΩ. Briefly jumper it to ground to clear both digits. The four output wires from each counter go to the matching [CD4511B](https://www.ti.com/lit/ds/symlink/cd4511b.pdf).

| Value | Counter pin | Decoder pin |
|---|---|---|
| 1 | 14 | 7 (A) |
| 2 | 13 | 1 (B) |
| 4 | 12 | 2 (C) |
| 8 | 11 | 6 (D) |

Take decoder pins 3 and 4 high to disable lamp test and blanking. Ground pin 5 so the display follows the inputs. Connect outputs **13, 12, 11, 10, 9, 15, 14** to segments **a, b, c, d, e, f, g**, respectively. Each wire needs its **own 1.5 kΩ resistor**. Ground the common cathodes. Leave the decimal point unconnected. Use your display’s pin diagram because the package pin numbers vary.

![Seven-segment labels viewed from the front. Repeat the resistor connection for each segment of both digits.](/art/rf-segments.svg)

## The first useful test

Clear both digits. Release the button once per count. At 09, U10.15 should be high. On the next rising edge the units return to zero and the tens advance. Keep going to 20.

- **The display skips numbers.** Probe U1.4 for extra rising edges and check that the button really opens across its two chosen legs.
- **A digit goes dark after nine.** Read the part marking and look for a binary counter. Check decoder blanking pin 4.
- **The digits count together.** Check that U11.10 goes to U10.15 rather than the supply.

Don’t move on until 09 becomes 10 reliably. We’re about to replace your finger with 17,150 pulses per second.

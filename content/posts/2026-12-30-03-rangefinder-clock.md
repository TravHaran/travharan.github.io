Ultrasonic Rangefinder — Give the 555 two jobs
Electronics · Build 3 of 7
Build a centimetre clock and an ultrasonic carrier. Learn why two square waves need very different frequencies.

The same chip can tell the transmitter how fast to vibrate and the display how much distance has passed. What changes between those jobs is the time it takes a capacitor to charge and discharge.

![A timing capacitor cycles between one-third and two-thirds of the supply. The output is high while it charges.](/art/rf-timer.svg)

## Follow one cycle

In the usual astable connection, the capacitor charges through two resistors, RA and RB. Near two-thirds of the supply, the timer switches its output low and opens a discharge path through RB. Near one-third of the supply it switches high again. At 5 V, look for a curved ramp between about 1.67 V and 3.33 V.

The high time is approximately 0.693(RA + RB)C. The low time is 0.693 RB C. Add them and take the reciprocal.

**f ≈ 1.44 / [(RA + 2RB) C]**

RB appears twice because current passes through it on both halves of the cycle. Use ohms and farads to get hertz.

## Wire one oscillator, then copy it

Use [TLC555CP CMOS timers](https://www.ti.com/lit/ds/symlink/tlc555.pdf) for U5 and U4. Give each timer its own 100 nF bypass from pin 8 to pin 1 and 10 nF from control pin 5 to ground.

1. Join pins 2 and 6. Connect the timing capacitor C from this junction to ground.
2. Connect RA from +5 V to pin 7. Connect RB from pin 7 to the 2/6 junction.
3. Hold reset pin 4 high for the bench test. Pin 3 is the square-wave output. Keep the transducer disconnected for now.

| Timer | RA | RB | C |
|---|---|---|---|
| U5 · count | 2.2 kΩ | 36 kΩ + 10 kΩ trim | 1 nF |
| U4 · sound | 2.2 kΩ | 16.5 kΩ | 1 nF |

![Astable wiring by pin number. For U4 only, move pin 4 from the supply to BURST in the next chapter. The local supply bypass is omitted here.](/art/rf-astable.svg)

For U5, wire the trimmer as a variable resistor with its wiper tied to one outer leg. Put the remaining outer leg and that pair in series with 36 kΩ. Start near 5 kΩ of trim. Use short leads and measure frequency at pin 3. A probe on the small timing capacitor can change its value appreciably.

**Bench check.** Adjust U5 to 17.15 kHz, about 58.3 µs per cycle. U4 should be near 40.9 kHz, about 24.4 µs per cycle. I measured the strongest response near 41 kHz on my original pair. Yours may peak closer to 40 kHz.

## A useful check on the original calculation

Page 15 lists 2.2 kΩ, 100 kΩ and 3813 pF for the count oscillator. Substituting them into the standard formula gives roughly **1.87 kHz**. That’s why I’ve specified a new timing network here and asked you to measure its output.

Power down and disconnect the test clock from the two counter pin 2 inputs. Connect both to U5.3. Ground both enable P pins temporarily instead of tying them high. The numbers should now stay put despite a running clock. In Part 6 we’ll decide exactly when to enable them.

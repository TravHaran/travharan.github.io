Ultrasonic Rangefinder — Find a millivolt echo
Electronics · Build 5 of 7
Bias an op amp, filter the return and give the comparator a threshold it can cross cleanly.

Imagine a 1 mV peak-to-peak echo. Put it through an amplifier with a gain of 9.2 and you have 9.2 mV. Do it again and you get 84.6 mV. A third stage gives about 779 mV. A fourth would ask for more than 7 V on a 5 V supply.

We’ve learned something before touching a wire. We need access to the intermediate stages. The loudest output may have lost the shape of the echo.

![A weak signal centred on a reference grows through the amplifier chain. The comparator switches when it crosses a threshold.](/art/rf-echo.svg)

## Give the signal room to swing

The receiver makes an alternating voltage. With a single 5 V supply, I want it to swing around 2.5 V. Make **MID** with two 10 kΩ resistors in series between +5 V and ground. Bypass their junction to ground with 10 µF, positive to MID, and 100 nF in parallel. MID is a signal reference. Keep the oscilloscope ground on circuit ground.

Use the [MCP6024](https://www.microchip.com/en-us/product/MCP6024) quad op amp. Its 10 MHz gain-bandwidth product gives room for a gain around nine at 41 kHz. That’s a design check, not a guarantee that a breadboard with four high-gain stages will be stable.

| U6 stage | + input | − input | Output |
|---|---|---|---|
| A | 3 | 2 | 1 |
| B | 5 | 6 | 7 |
| C | 10 | 9 | 8 |
| D | 12 | 13 | 14 |

## Build one stage at a time

Connect one terminal of the MA40S4R receiver to ground, using its case-connected lead for ground where marked. Use the other as the source for A. Each later source is the preceding stage’s output.

1. Couple the source through the capacitor in the table below to the + input. Add the listed bias resistor from that input to MID.
2. Connect 82 kΩ from output to − input. Connect 10 kΩ from − input to MID. This feedback sets the nominal gain around MID to 1 + 82/10 = 9.2.
3. While a stage is unused, tie its + input to MID and connect its output directly to its − input as a follower. Remove both temporary links before configuring it as an amplifier.

| Stage | Series capacitor | Bias resistor |
|---|---|---|
| A | 10 nF | 47 kΩ |
| B | 1 nF | 10 kΩ |
| C and D, each | 1 nF | 3.9 kΩ |

![Repeat this non-inverting amplifier four times. Both MID labels connect to the same 2.5 V reference. Supply pins are omitted.](/art/rf-amplifier.svg)

Each input network is a high-pass filter. Slowly varying voltages have trouble getting through a small series capacitor. For a low-impedance source the corner frequency is **1 / (2πRC)**. With 3.9 kΩ and 1 nF it’s about 40.8 kHz. The 3980 Ω and 1 nF in my report give about 40 **kHz**, despite the 40 Hz label on page 12. Near the corner a filter passes only about 71% of the input amplitude, so the simple gain calculation above overestimates the final swing.

**Bench check.** Each output should idle near MID. If you have a generator, disconnect the receiver and feed a 41 kHz sine through the input capacitor. Start around 1 mV peak-to-peak at the source, verified on the scope. A 100 mV signal through a 10 kΩ series resistor with 100 Ω to ground gives roughly 1 mV at their junction. Reconnect the receiver after the test. Look for a packet that moves later when the target moves away. If C is clean and D has flat tops, use C.

## Turn the echo into a logic edge

Use the first half of an [LM393P](https://www.ti.com/product/LM393). Its output transistor can pull a wire low but needs a resistor to bring it high.

- Connect the selected U6 output through 10 kΩ to U7.2, then another 10 kΩ from U7.2 to ground. The comparator sees half the signal and idles near 1.25 V.
- Connect +5 V through 10 kΩ to the top of the second 10 kΩ trimmer. Ground its bottom. Run the wiper to U7.3. Start near 1.4 V measured at pin 3.
- Fit 4.7 kΩ from U7.1 to +5 V and 470 kΩ from U7.1 to U7.3. This small amount of positive feedback creates two switching thresholds, reducing chatter near the trip point.
- Ground U7.5, tie U7.6 to MID and leave U7.7 open. Remove the temporary ground on U1.11, connect U7.1 there and call U1.10 **ECHO**.

At rest U7.1 should be high. A positive peak at U7.2 above the threshold pulls U7.1 low and produces a rising edge at ECHO. Raise the threshold if noise fires it continuously. Lower it toward the measured idle level if a clear echo never triggers.

My report used a receive-side one-shot and a low-pass filter. Its appendix gives 1 kΩ and 1 µF, which make a **1.1 ms** pulse, despite a conflicting microsecond label. In this build a flip-flop remembers the first accepted edge. That lets us omit both parts of that pulse-stretching circuit.

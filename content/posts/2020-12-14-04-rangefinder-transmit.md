Ultrasonic Rangefinder — Send eight cycles, then listen
Electronics · Build 4 of 7
Use a pair of one-shot timers to send a short acoustic burst and ignore the first part of the return.

Put two ultrasonic transducers side by side. The first sound the receiver hears may travel directly from the transmitter. It can also travel through the board holding them. Neither path goes anywhere near the target.

That gives us two timing decisions. How long should the transmitter run? How soon should we trust the receiver?

![The transmit burst ends near 198 microseconds. The receiver stays inhibited until about 396 microseconds, before the ideal ten-centimetre echo.](/art/rf-burst.svg)

## Choose a window

At 41 kHz, eight cycles last about 195 µs. A 10 cm target returns an echo after about 583 µs. Let’s aim for a burst near 200 µs and ignore the first 396 µs after launch. That leaves about 190 µs between opening the receiver and the earliest intended echo.

These are starting values. A vibrating transducer continues ringing after its drive stops. If ringing lasts longer than the available gap, a reliable 10 cm reading may be impossible with that mounting.

## Make a falling-edge trigger

A monostable 555 produces one timed pulse when pin 2 falls below about one-third of the supply. Holding the trigger low can extend the pulse. We need a short dip, even if someone holds the button down.

Use **HELD** from Part 2. On release it falls from 5 V to 0 V. Connect U1.2 through a 1 nF capacitor and a 1 kΩ series resistor to a new node called TRIG. Pull TRIG up to +5 V with 10 kΩ. Fit a BAT54 with its anode at TRIG and cathode at +5 V to clamp the positive kick on button press. Join TRIG to pin 2 of both U2 and U3.

Probe TRIG on release. It should dip below 1.67 V and return high well before the burst ends.

## Wire the two one-shots

For each TLC555, take pin 4 high and bypass pin 5 to ground with 10 nF. Join pins 6 and 7. Connect R from +5 V to this junction and the timing capacitor from the junction to ground. The pulse at pin 3 lasts approximately **1.1 RC**.

| Timer | R | Timing C | Output |
|---|---|---|---|
| U2 | 18 kΩ | 10 nF | BURST ≈ 198 µs |
| U3 | 36 kΩ | 10 nF | BLANK ≈ 396 µs |

Use a second 36 kΩ resistor for U3. Disconnect U4.4 from +5 V and connect it to U2.3. This controls the carrier through its reset input while its supply stays steady. U3.3 will inhibit the receiver logic in Part 6.

## Drive the transmitter

With power off, connect U4.3 through 470 Ω to the marked drive terminal of the MA40S4S transmitter. Connect the other terminal to ground. Use the transmitter, not its similarly shaped receiver. Check the [Murata drive specification](https://www.murata.com/products/productdata/8797589340190/MASPOPSE.pdf) for your exact part.

My original driver used a non-inverting op amp. The resistor ratio gives a nominal gain of 1 + 2000/680 ≈ 3.94. A 5 V supply cannot produce a 19.7 V output just because the gain equation asks for it. This revision starts with a modest direct drive and a series resistor. Its usable range needs measuring.

**Bench check.** Trigger the scope on U2.3 rising. Observe U4.3 on the other channel. Expect roughly eight cycles per release, with the first cycle slightly different as the oscillator starts. Then check U3.3. Its falling edge should come later than the end of the burst. Space manual launches by at least 100 ms.

## Why I changed the automatic trigger

Figure 6 uses 20 kΩ, 1 kΩ and 470 µF. Those values give a repetition period near 7.2 seconds. Inverting the output gives a high interval of about 326 ms, far longer than the 5.77 ms round trip to 99 cm. The revised pushbutton keeps the repetition rate independent of the burst length.

Ultrasonic Rangefinder — How long is a centimetre?
Electronics · Build 1 of 7
Set up the bench and explore how a sound wave turns into a two-digit distance without a microcontroller.

Hold a baking sheet 30 cm in front of an ultrasonic transmitter. How long should we wait for the echo?

The sound has to travel **60 cm**. At about 343 m/s, that takes 1.75 milliseconds. Now imagine a clock that ticks exactly 30 times in that interval. If we start counting when we send the sound and stop when it returns, the counter already contains the answer in centimetres.

<!--bench-->

## Design the clock before the circuit

One centimetre of target distance adds 0.02 m to the round trip. Divide by 343 m/s and you get **58.31 µs per centimetre**. Its reciprocal is **17,150 ticks per second**. This is a different frequency from the roughly 40 kHz sound we send through the air.

| Target | Echo delay | Ideal ticks |
|---|---|---|
| 10 cm | 583 µs | 10 |
| 30 cm | 1.749 ms | 30 |
| 60 cm | 3.499 ms | 60 |
| 99 cm | 5.773 ms | 99 |

## What we’re building

In December 2020 I built this instrument on breadboards. [Pages 5–8 of my report](https://github.com/TravHaran/Ultrasonic-RangeFinder/blob/main/UltrasonicRangeFInder_Report.pdf) show the blocks, Multisim circuit, timing diagram and physical build. The interesting part of the experiment was getting the receiver to distinguish the target from everything else it heard.

This series explains that prototype and proposes a **revised, untested 5 V build**. The wiring below belongs to the revision. Keep it separate from the Multisim drawings. I’ve replaced the slow automatic trigger with a pushbutton, added a short interval that ignores transmitter leakage, and given the decimal counter a stop at 99. Treat 99 as a limit indication. A missing echo and a target at the upper limit look identical.

## Lay out the bench

Use a regulated, current-limited 5 V supply, several linked solderless breadboards, jumpers, a multimeter and a two-channel oscilloscope with ×10 probes. A function generator makes the receiver test easier. Use 5 V logic throughout. Disconnect power before changing wiring. Connect scope ground clips only to circuit ground. Check for split breadboard rails with power off.

| References | Parts |
|---|---|
| U1 | SN74HC14N Schmitt inverter |
| U2–U5 | Four TLC555CP CMOS timers |
| U6 | MCP6024-I/P quad op amp |
| U7 | LM393P dual comparator |
| U8, U9 | SN74HC08N AND gates and SN74HC74N dual D flip-flop |
| U10, U11 | Two 74HC160 BCD counters, SO16 on breakout boards if needed |
| U12, U13 | Two CD4511BE decoders and two red common-cathode seven-segment digits |
| TX, RX | Matched 40 kHz air transducers, e.g. Murata MA40S4S and MA40S4R |
| Controls | Normally open button, BAT54 Schottky diode on adapter, two 10 kΩ multiturn trimmers |

For the wiring in Parts 2–6, set aside the following. Use 1% resistors and stable C0G or film timing capacitors where possible.

- Resistors: 14 × 1.5 kΩ, 2 × 2.2 kΩ, 2 × 1 kΩ, 1 × 470 Ω, 1 × 16.5 kΩ, 2 × 36 kΩ, 1 × 18 kΩ, 2 × 3.9 kΩ, 1 × 100 kΩ, 1 × 47 kΩ, 1 × 4.7 kΩ, 1 × 470 kΩ. Stock at least 15 × 10 kΩ and 4 × 82 kΩ.
- Capacitors: 13 × 100 nF for local bypassing plus four more 100 nF for the button, reference and spares. Bring 7 × 10 nF, 6 × 1 nF, 1 × 10 µF and 1 × 47 µF. Keep extra 1 nF and 10 nF parts for adjustments. For the optional generator test, add one 100 Ω resistor.

## Wire power first

Read pin numbers from the top of each package, counting counterclockwise from the pin-one mark. Ux.y means pin y of chip Ux. A high connection means +5 V and a low connection means ground unless a different signal is named.

| Chips | +5 V | Ground |
|---|---|---|
| U1, U8, U9 | 14 | 7 |
| U2–U5 | 8 | 1 |
| U7 | 8 | 4 |
| U6 | 4 | 11 |
| U10–U13 | 16 | 8 |

Fit 100 nF directly across each chip’s supply pins and 47 µF across the rail at the supply entry, positive lead to +5 V. Keep the receiver at the opposite end from the displays and transmitter. Run separate return wires from those sections to the supply ground. Install one stage at a time. Tie unused logic inputs to defined levels and leave unused outputs open.

**Bench check.** Before inserting the chips, confirm 5 V at every intended supply pair. Remove power. In the next session we’ll build the readout first, so the rest of the circuit has a visible test instrument.

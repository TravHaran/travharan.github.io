Ultrasonic Rangefinder — Why did 60 cm become 16?
Electronics · Build 7 of 7
Calibrate against a ruler and learn to distinguish clock error from a false echo using the original measurements.

On page 21 of my report, I measured a target at 60 cm twice. The first reading was 63. The second was 16.

If I adjust the clock until 63 becomes 60, what happens to 16? It becomes roughly 15. That’s a useful clue. One calibration adjustment can’t explain both measurements.

![Two trials at each distance from the report. Large downward jumps appear at 60, 70, 90 and 99 centimetres.](/art/rf-results.svg)

## First, check the electrical timing

Disconnect power before moving a wire. Start each test with the button held for at least 50 ms, then release. Trigger the scope on READY rising. Keep the scope reference at circuit ground and use the second channel to walk through the circuit.

| Probe | What to expect |
|---|---|
| U2.3 | About 198 µs high |
| U4.3 | Roughly eight carrier cycles |
| U3.3 | About 396 µs high |
| U5.3 | Continuous 17.15 kHz |
| U6.8 or U6.14 | A delayed packet around 2.5 V bias |
| U9.5 | Low until first accepted echo, then high |
| U8.6 | High during counting, then low |

If U9.5 never rises and the display stops at 99, the limit circuit is doing its job. It hasn’t proved that a target exists at 99 cm.

## Give the sound a predictable path

Mount TX and RX side by side, facing forward at the same height. Keep their faces clear of the breadboard and use a soft divider to reduce direct coupling. Measure from the plane of the transducer faces to a flat sheet perpendicular to the beam. I found a baking sheet more reliable than a textbook in the original experiment.

Start at 30 cm, then move the sheet to 40 cm. A real echo should move about **583 µs later**. A spike that stays put is probably tied to the electronics, mounting or direct sound. Look for that distinction before turning the threshold knob.

## Separate three kinds of error

- **A fixed offset.** If every reading is about two centimetres high, compare the first arrival with the accepted edge. Ring-up and the comparator threshold can delay detection. Also check where the ruler starts.
- **A scale error.** If the error grows proportionally with distance, verify the clock. For stable readings m₁ and m₂ at known distances d₁ and d₂, a first correction is new frequency = old frequency × (d₂ − d₁)/(m₂ − m₁). Never use this on a saturated or erratic pair.
- **An occasional implausible result.** Watch U7.1 and U9.5. At 60 cm the expected echo arrives near 3.50 ms. A 16-count stop corresponds to roughly 0.93 ms. Look for an earlier threshold crossing. The old table alone can’t identify its cause.

## Measure the range you actually get

Try 10, 20, 30, 40, 50, 60, 70, 80 and 90 cm. Take ten readings at each position. Record the reference, all ten readings, limit indications, target material and room temperature. Repeat the near end in smaller steps to find the first distance where ringing no longer masks the echo. If you lengthen blanking, retest that minimum.

There’s one correction I’d make to my original analysis. The calculation on page 22 sums absolute errors and divides by 18. That’s a **mean absolute error** of about 1.44 cm on the selected readings. It isn’t a standard deviation. Including all 22 entries from Table 2 gives a mean absolute error of about **13.73 cm**, with four errors over 40 cm.

A useful final result is a pair of numbers. Report how often the instrument gives a usable reading, and how far those readings are from the ruler. State the rejection rule in advance. For this revision I’d count 99 as unresolved and report it separately. A one-centimetre display step alone tells us nothing about accuracy.

[Compare the original measurements and discussion on pages 20–24](https://github.com/TravHaran/Ultrasonic-RangeFinder/blob/main/UltrasonicRangeFInder_Report.pdf)

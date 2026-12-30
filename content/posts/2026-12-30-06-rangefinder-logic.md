Ultrasonic Rangefinder — Remember the first echo
Electronics · Build 6 of 7
Use flip-flops and logic gates to count during flight, ignore early noise and hold the result.

A single reflection can produce several comparator pulses. The first useful edge tells us when the sound arrived. The others belong to the same measurement. How do we make a circuit remember just one event?

## Start with the truth table

In my report, a pair of JK flip-flops recorded whether sound had been transmitted and received. Call those bits T and R. The circuit computed T AND (T XOR R).

| T | R | T XOR R | Count |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |

Only one row counts. We can say the same thing more simply as **sent AND not received**. The revision uses READY as the launch state and a D flip-flop to remember receipt. This also avoids relying on the edge polarity of the JK device in Figure 8.

![Echo pulses during blanking are ignored. The first later rising edge sets the memory and the next clock sample ends counting.](/art/rf-logic.svg)

## Finish the inverter connections

Remove each temporary ground from Part 2 before connecting its signal. U1.1–4 handle the button and U1.11–10 handle the comparator.

| Source | U1 input → output | Meaning |
|---|---|---|
| U5.3 | 5 → 6 | Inverted count clock |
| U3.3 | 9 → 8 | Blanking has ended |
| U11.15 | 13 → 12 | Below 99 |

When both digits are nine, the units terminal count enables the tens terminal count. Inverting that last signal gives us a way to stop before the next rising edge wraps the display back to 00.

## Two AND gates and two memory bits

Use [SN74HC08](https://www.ti.com/product/SN74HC08) for U8 and [SN74HC74](https://www.ti.com/product/SN74HC74) for U9. Work with power disconnected. Check the supply pairs in Part 1.

1. **Arm the receiver.** Wire READY to U8.1 and U1.8 to U8.2. U8.3 goes to U9.1, the active-low clear of the first flip-flop. Pressing the button or asserting BLANK clears the memory.
2. **Save the first return.** Tie U9.2 (data) and U9.4 (inactive preset) high. Connect ECHO to U9.3. The first rising edge after clear is released stores a one at U9.5. More edges simply store one again. U9.6 gives the inverse, meaning “still waiting.”
3. **Sample between counts.** Connect U9.6 to U9.12, U1.6 to U9.11, READY to U9.13 and +5 V to U9.10. The second flip-flop samples “still waiting” on the falling edge of the original clock. U9.9 is the run request. This gives the enable signal time to settle before the counters’ rising edge. An echo very near a sampling edge can still shift the result by a tick.
4. **Stop at 99.** Connect U9.9 to U8.4 and U1.12 to U8.5. Remove the temporary grounds from U10.7 and U11.7. Join both to U8.6. Ground unused U8 inputs 9, 10, 12 and 13. Leave unused outputs open.
5. **Reset both digits.** Remove the temporary reset jumper and pull-up from Part 2. Connect READY directly to pin 1 of U10 and U11. The count clock remains connected to pin 2 of both. Keep the carry wiring from Part 2.

The clock runs continuously. Only the enable changes. In particular, **counting starts during blanking**. If we waited 396 µs to start the clock, every reading would lose almost seven centimetres.

## Trace the wires before power-up

Here’s my final check for leftover test jumpers. Each row names one signal with a single driver. The receiving pins share that wire.

| Driver | Receiving pins |
|---|---|
| READY · U1.4 | U8.1, U9.13, U10.1, U11.1 |
| BURST · U2.3 | U4.4 |
| BLANK · U3.3 | U1.9 |
| CLOCK · U5.3 | U1.5, U10.2, U11.2 |
| Comparator · U7.1 | U1.11 |
| ECHO · U1.10 | U9.3 |
| Units carry · U10.15 | U11.10 |
| Tens carry · U11.15 | U1.13 |
| Count enable · U8.6 | U10.7, U11.7 |

## Test without sound

With power off, disconnect U1.10 from U9.3. Temporarily ground U9.3. Power up, press and hold the button for at least 50 ms, then release. The display should clear to 00 while pressed and stop at 99 about 5.8 ms after release. Check the timing with a scope, since the transition is too fast to follow by eye.

For a second test, power down and move U9.3 from ground to an external delayed pulse source if available. Trigger that source from READY rising. Verify a ground-referenced 0–5 V positive pulse about 20 µs wide at the actual load before connecting. A delay of 1.75 ms should produce about 30 counts. A lone pulse at 100 µs should be ignored and give 99.

Remove the test source and reconnect U1.10 to U9.3 with power off. Press and release once before interpreting the display after each power-up.

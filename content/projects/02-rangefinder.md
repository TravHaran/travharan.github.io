Ultrasonic Rangefinder
Electronics
Analog circuits · Digital logic
Ultrasonic-RangeFinder
art/echo.svg
Measure distance with a burst of ultrasound, a pair of transducers and a breadboard full of logic.

I wanted to see how much of a distance sensor I could build from individual components. My design target was a readout from 10 to 99 cm with 1 cm resolution. The whole instrument runs without a microcontroller.

## Turning time into centimetres

I tested frequencies around the transducer’s nominal 40 kHz and got the strongest response at 41 kHz. A 555 timer drives the burst. The transmitter sends it out, and the receiver picks up the reflection. The pulse travels to the object and back, so the distance is half the speed of sound multiplied by the elapsed time.

At 343 metres per second, a centimetre of distance adds about 58 microseconds to the round trip. That gave me a way to build the calculation into the hardware. Set the counting clock to roughly one tick per 58 microseconds, count until the echo arrives, then decode the count for the display.

## When the display jumps

At the far end of the range, the readout sometimes jumped to seemingly random values. A weak echo made it harder to distinguish the return from electrical noise. Even a perfectly calibrated clock gives the wrong distance if the receiver stops it at the wrong time.

[See the circuit diagrams, breadboard and measurements in my report (PDF) →](https://github.com/TravHaran/Ultrasonic-RangeFinder/blob/main/UltrasonicRangeFInder_Report.pdf)

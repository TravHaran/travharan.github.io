How I stopped checking every number
Algorithms
A COMP 1400 lab, four circled divisors and a faster way to generate perfect numbers in C++.

The first thing I did was write a loop. In Lab 3 of COMP 1400 at the University of Windsor, the task was to print every perfect number between two bounds. We already had pseudocode for `isPerfect(n)`. All I had to do was call it for each number in the range.

On my original run from 0 to 100,000, the program took **9,615 milliseconds** to print four numbers.

    6    28    496    8128

I wanted to know what those four had in common. So I went back to pencil and paper.

## The numbers I circled

A perfect number equals the sum of its positive divisors smaller than itself. For example, 28 = 1 + 2 + 4 + 7 + 14. If I include 28 in that sum, I get 56. This second way of looking at it turned out to be the useful one.

On page two of [my handwritten notes](https://github.com/TravHaran/generate_perfects/blob/main/generate_perfect_nums.pdf), I circled one prime factor in each row. Here’s what happened when I divided it out.

| Number | Circled factor | What’s left |
| ------ | -------------- | ----------- |
| 6      | 3              | 2           |
| 28     | 7              | 4           |
| 496    | 31             | 16          |
| 8128   | 127            | 64          |

The middle column is always one less than a power of two. The last column is a power of two. Better yet, I could get from the last column to the middle one by doubling and subtracting one.

For 496, that’s **16 × (32 − 1)**. Could I use this relationship to generate the answers directly?

## Why 496 works

I wrote every divisor of 496, including 496 itself, in two rows.

    1    2     4     8     16
    31   62    124   248   496

Each entry in the second row is 31 times the one above it. Since 496 = 2⁴ × 31 and 31 is prime, those two rows cover every divisor exactly once.

The first row adds up to 31. Together the rows add up to (1 + 31) × 31 = 992. Subtract 496 itself and I’m left with exactly 496.

The same argument works for any prime **M = 2<sup>p</sup> − 1**, called a Mersenne prime. Set **N = 2<sup>p−1</sup> × M**. The powers of two from 1 through 2<sup>p−1</sup> sum to M. Multiply that row by M to get the other divisors. Their combined sum is M(1 + M) = M × 2<sup>p</sup> = 2N.

That proves the construction. The converse is the other half of the Euclid–Euler theorem. Every **even** perfect number has this form. My generator covers that family. The proof in my notebook doesn’t rule out odd perfect numbers.

## The trap at 11

My first few examples suggested that any prime exponent would work. Then I hit 11.

**2¹¹ − 1 = 2047 = 23 × 89.**

A prime exponent is necessary because if p = ab with a and b greater than one, then 2<sup>a</sup> − 1 divides 2<sup>ab</sup> − 1. But 11 shows why I still have to check the resulting number.

That gave me the three stages in [my C++ implementation](https://github.com/TravHaran/generate_perfects/blob/main/generate_perfects.cpp).

1. Use a sieve to get candidate prime exponents.
2. Compute 2<sup>p</sup> − 1 for each candidate and test it for primality by trial division.
3. Multiply each surviving prime by 2<sup>p−1</sup> and keep the results inside the requested interval.

## What the stopwatch missed

In [the original run](https://github.com/TravHaran/generate_perfects/blob/main/generate_perfect_nums_output.png), the second method took **2 milliseconds** and printed the same four numbers. Those timings describe one run on one machine. The biggest change was the amount of work. Testing every divisor up to n/2 for each n through B takes quadratic time in B. My generator still initializes a table proportional to B, but it does expensive primality checks for only a handful of candidates.

A smaller test revealed something the big benchmark missed. Set the upper bound to 6. The original loop finds 6, but the optimized version returns nothing. Its sieve stops before the integer square root of the upper bound. For 6, that means it stops before it even tries the exponent 2.

If I rewrote it today, I’d use the formula itself as the stopping condition. Start at p = 2 and stop once 2<sup>p−1</sup>(2<sup>p</sup> − 1) exceeds the upper bound, using checked arithmetic. The expression grows with every step, so no later candidate can fit.

That would also settle the question mark I left next to 8191 on page two. Its exponent is 13, so the next answer is 4096 × 8191 = **33,550,336**. Now I know why the last 91,872 iterations of my first loop came up empty.

[Explore the repository →](https://github.com/TravHaran/generate_perfects)

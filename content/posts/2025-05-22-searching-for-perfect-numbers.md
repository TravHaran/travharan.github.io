Perfect Number Generator — From divisors to Mersenne primes
Algorithms
How I used Mersenne primes to solve a COMP 1400 lab problem, starting with the factors of 6, 28, 496 and 8128.

In Lab 3 of COMP 1400 at the University of Windsor, one of the questions asked us to generate all the perfect numbers between two values, A and B.

We were given pseudocode for a function called `isPerfect(n)`. So a straightforward way to solve the problem would be to loop from A to B and check each number individually.

I wanted to see if there was a way to generate the perfect numbers directly. Before we get into the algorithm, let’s take a look at what makes a number perfect.

## What is a perfect number?

The smallest perfect number is 6. If we add up its proper factors (all its positive factors excluding itself), we get the number back.

**1 + 2 + 3 = 6**

Another way to look at this is to include 6 in the sum. Now the sum of all its positive factors is twice the number.

**1 + 2 + 3 + 6 = 12 = 2 × 6**

Let’s try this with the next two perfect numbers.

- 28 = 1 + 2 + 4 + 7 + 14
- 496 = 1 + 2 + 4 + 8 + 16 + 31 + 62 + 124 + 248

The next perfect number is 8128. We’ll leave its factors for a little later.

## Mersenne primes

A Mersenne prime is a prime number of the form **2<sup>n</sup> − 1**. Let’s plug in some values for n and see if we notice a pattern.

| n | 2<sup>n</sup> − 1 | Is it prime? |
|---|---|---|
| 1 | 1 | No |
| 2 | **3** | Yes |
| 3 | **7** | Yes |
| 4 | 15 | No |
| 5 | **31** | Yes |
| 6 | 63 | No |
| 7 | **127** | Yes |
| 8 | 255 | No |
| 9 | 511 | No |
| 10 | 1023 | No |
| 11 | 2047 | No |

The first pattern that stood out to me was that whenever n was prime, 2<sup>n</sup> − 1 seemed to be prime as well. But 11 is prime and 2047 = 23 × 89.

What if we reverse the statement?

**If 2<sup>n</sup> − 1 is prime, then n must be prime.**

To see why, suppose n = ab, where a and b are both greater than 1. Then 2<sup>ab</sup> − 1 is divisible by 2<sup>a</sup> − 1, since x<sup>b</sup> − 1 has a factor of x − 1. That gives us a proper factor, so the result can’t be prime.

This means we can restrict our search to prime exponents. We’ll still have to check whether each result is prime.

## Where do these primes show up?

Let’s revisit the factors of our perfect numbers. I’ve highlighted the Mersenne prime in each list, just as I circled it on the second page of [my handwritten notes](https://github.com/TravHaran/generate_perfects/blob/main/generate_perfect_nums.pdf).

- 6 → 1, 2, **3**, 6
- 28 → 1, 2, 4, **7**, 14, 28
- 496 → 1, 2, 4, 8, 16, **31**, 62, 124, 248, 496
- 8128 → 1, 2, 4, 8, 16, 32, 64, **127**, 254, 508, 1016, 2032, 4064, 8128

What do we have to multiply each Mersenne prime by to get its corresponding perfect number?

| n | Mersenne prime | Perfect number |
|---|---|---|
| 2 | 3 | 3 × **2** = 6 |
| 3 | 7 | 7 × **4** = 28 |
| 5 | 31 | 31 × **16** = 496 |
| 7 | 127 | 127 × **64** = 8128 |
| 13 | 8191 | ? |

Notice that 2, 4, 16 and 64 are all powers of two. More specifically, their exponents are 1, 2, 4 and 6. Each is exactly one less than the corresponding n.

So the pattern is that if 2<sup>n</sup> − 1 is a Mersenne prime, then

**(2<sup>n</sup> − 1) × 2<sup>n−1</sup> is a perfect number.**

We can now fill in the question mark. For n = 13, we get 8191 × 4096 = 33,550,336.

## Let’s prove it using 496

Recall that the sum of all the factors of a perfect number equals twice that number. Write out the factors of 496 in two rows.

    1    2    4     8     16
    31   62   124   248   496

Notice that we can factor 31 out of the entire second row. Adding both rows gives us

    (1 + 2 + 4 + 8 + 16) + 31(1 + 2 + 4 + 8 + 16)
    = (1 + 31)(1 + 2 + 4 + 8 + 16)
    = 32 × 31
    = 992
    = 2 × 496

Where did 32 and 31 come from? For n = 5, they’re exactly 2⁵ and 2⁵ − 1. We can use this same idea to prove the general case.

## Proof for the general case

Let M = 2<sup>n</sup> − 1 be prime and let N = 2<sup>n−1</sup>M.

Since M is an odd prime, every positive divisor of N is either a power of two from 1 through 2<sup>n−1</sup>, or one of those powers multiplied by M.

Let T be the sum of the first row. Multiplying by 2 shifts each term over by one power.

T = 1 + 2 + 2² + … + 2<sup>n−1</sup>

2T = 2 + 2² + … + 2<sup>n−1</sup> + 2<sup>n</sup>

Subtracting the first equation from the second cancels every term except the first and last. Hence T = 2<sup>n</sup> − 1.

Now let S be the sum of all positive divisors of N.

S = T + MT<br>
= (1 + M)T<br>
= (1 + 2<sup>n</sup> − 1)(2<sup>n</sup> − 1)<br>
= 2<sup>n</sup>(2<sup>n</sup> − 1)<br>
= 2 × 2<sup>n−1</sup>(2<sup>n</sup> − 1)<br>
= 2N.

Therefore the sum of the proper divisors is S − N = N, so **N is perfect**.

This proves one direction of the Euclid–Euler theorem. The converse tells us that every even perfect number can be generated this way. The question of whether an odd perfect number exists is separate.

## Putting it together in C++

We now have a way to generate even perfect numbers between A and B.

1. **Generate prime exponents.** My approach uses a sieve. In the usual sieve of Eratosthenes, start at 2 and mark its multiples as composite. Move to the next unmarked number and repeat. Once we’ve processed primes through the square root of the sieve bound, the remaining unmarked integers greater than 1 are prime.
2. **Generate Mersenne primes.** For each prime exponent n, compute M = 2<sup>n</sup> − 1. Since M is odd, try odd divisors starting at 3 through √M. We can stop there because if M has a factor larger than √M, its paired factor must be smaller than √M.
3. **Generate the perfect numbers.** For each surviving pair (M, n), compute N = M × 2<sup>n−1</sup>. Keep N if A ≤ N ≤ B.

In [my original run from 0 to 100,000](https://github.com/TravHaran/generate_perfects/blob/main/generate_perfect_nums_output.png), both methods returned 6, 28, 496 and 8128. The original loop took 9,615 ms and the generator took 2 ms on that run.

**Implementation note.** The sieve in my original C++ file stops collecting exponents too early for some small bounds. For example, when B = 6 it skips n = 2. A better stopping rule is to start at n = 2 and continue until the formula itself exceeds B, taking care to avoid integer overflow.

[View the C++ code and original handwritten derivation →](https://github.com/TravHaran/generate_perfects)

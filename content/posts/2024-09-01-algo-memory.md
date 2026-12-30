Algo Fundamentals — How arrays live in RAM
Arrays
Trace [1, 3, 5] through memory, then grow a full array without making every append expensive.

## Byte addresses

If I know where an array starts, how can I read its thousandth element without walking through the first 999? I start with a simple model of RAM. Memory is addressed in bytes, and on the machines I’m considering, one byte holds eight bits.

In [1, 3, 5], the first value is 1. On a machine with four-byte integers that takes 32 bits. In binary I can write it as 00000000 00000000 00000000 00000001.

I’ll put the first integer at byte address 40. Each slot in the drawing shows the value and the address where its bytes begin.

<figure class="note"><img src="/figures/0.webp" alt="Four-byte integers 1, 3 and 5 occupy consecutive slots starting at addresses 40, 44 and 48." loading="lazy" decoding="async"><figcaption>Four-byte integers 1, 3 and 5 occupy consecutive slots starting at addresses 40, 44 and 48.</figcaption></figure>

The three integers sit in a contiguous block. Moving to the next one advances the address by four bytes.

Now compare that with three characters.

<figure class="note"><img src="/figures/1.webp" alt="One-byte characters a, b and c advance the address by one each time." loading="lazy" decoding="async"><figcaption>One-byte characters a, b and c advance the address by one each time.</figcaption></figure>

Here each character takes one byte. For either array the rule is the same. The address of element i is the base address plus i × sizeof(element). With four-byte integers, the third value starts at 40 + 2 × 4 = 48.

~~~cpp
array<int, 3> values{1, 3, 5};
int third = *(values.data() + 2); // 5, the same as values[2]
~~~

## Static Arrays

A fixed array puts every element at a predictable offset. Reading or writing one index takes O(1) time. Visiting all n elements takes O(n).

If I declare three slots and need a fourth, the next address is outside my array. Even if the memory happens to be free, using it would be undefined behavior in C++.

If I track a logical length inside a fixed buffer, writing the next free slot or reducing the length by one takes O(1). Inserting or removing near the front shifts the suffix and costs O(n). A full fixed buffer has no spare slot.

These costs assume that the buffer has space for the insertion.

<figure class="note"><img src="/figures/2.webp" alt="Access and writing into spare space at the end take constant time. Middle insertions shift the suffix." loading="lazy" decoding="async"><figcaption>Access and writing into spare space at the end take constant time. Middle insertions shift the suffix.</figcaption></figure>

## Dynamic Arrays

My array holds [0, 4, 7]. Its three slots are full and I want to append 9. One possible growth policy allocates six slots, moves the three values and writes 9 in the fourth. The last two slots belong to the allocation but are outside the logical array.

<div class="data-table" tabindex="0"><table><tr><th>Capacity</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr><tr><td>Before · 3</td><td>0</td><td>4</td><td>7</td><td>—</td><td>—</td><td>—</td></tr><tr><td>After · 6</td><td>0</td><td>4</td><td>7</td><td>9</td><td>free</td><td>free</td></tr></table></div>

Why double instead of adding one slot? If I grow by one every time, the copies alone cost 1 + 2 + … + (n − 1). With doubling I pay for copies of 1, 2, 4, 8, … elements. The sum is less than 2n over n appends. A vector’s exact growth factor depends on the implementation.

Over the whole sequence, each append therefore costs O(1) amortized time. A particular append can still take O(n).

Here is how the costs compare when the order of the elements must be preserved.

<div class="data-table" tabindex="0"><table><tr><th>Operation</th><th>Fixed storage</th><th>Growing vector</th></tr><tr><td>Index</td><td>O(1)</td><td>O(1)</td></tr><tr><td>Append</td><td>O(1) if space remains</td><td>Amortized O(1)</td></tr><tr><td>Insert at front</td><td>O(n) if space remains</td><td>O(n)</td></tr><tr><td>Remove last</td><td>O(1)</td><td>O(1)</td></tr><tr><td>Grow storage</td><td>Unavailable</td><td>O(n)</td></tr></table></div>

~~~cpp
vector<int> a{0, 4, 7};
a.reserve(6); // guarantees space for at least six
a.push_back(9); // four live elements
~~~

<details class="recall"><summary><small>Quick check</small>Why can I jump straight to element 80?</summary><p>For a contiguous array I add 80 times the element size to the base address. The calculation takes the same number of steps for index 8 or 80.</p></details>

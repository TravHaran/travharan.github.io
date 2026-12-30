Algo Fundamentals — Binary search without overflow
Binary search
Trace the interval that still contains the answer and compute a safe midpoint.

<p>Suppose you are given the problem of finding an item in a sorted array. The most obvious approach would be to linearly scan the list for our target. This gives an O(n) time complexity, can we do better than that? Binary search allows us to do this in O(log n) time.</p>

## Search Array

<p>Binary search is an efficient algorithm for finding an item from a sorted list of elements. It works by repeatedly dividing the search interval in half. If the value of the target element is less than the value at the middle of the current interval, the search continues on the left half, otherwise, it continues on the right half. The process is repeated until the target value is found or the interval is empty.</p>

## Why Binary Search Works

<ul>
<li>Binary search assumes that the array or list is sorted.</li>
<li>Each comparison cuts the search space in half, which makes it faster than linear search, especially for large datasets.</li>
</ul>

## Steps of Binary Search

<ul>
<li><strong>Initial Setup</strong> · Start with two pointers (low and high) that define the current search boundaries. Initially, low is at the start of the array (index 0), and high is at the last element (index n-1).</li>
<li><strong>Find Middle</strong> · Calculate the middle index, mid = (low + high) / 2. This splits the current interval into two halves.</li>
</ul>

<p><strong>Comparison</strong></p>

<ul>
<li>If the target equals the value at the middle index, the search is successful, and the index of the target is returned.</li>
<li>If the target is smaller than the middle value, move the high pointer to mid - 1 (search left half).</li>
<li>If the target is larger than the middle value, move the low pointer to mid + 1 (search right half).</li>
<li>Repeat the process until the low pointer exceeds the high pointer, at which point the target is not in the array.</li>
</ul>

<p>Note that most common binary search implementations name these pointers as low &amp; high, or l &amp; r.</p>

## Binary Search Example

<p>let us consider the input sorted array [1, 3, 3, 4, 5, 6, 7, 8], with a target of 8.</p>

<figure class="note"><img src="/figures/41.webp" alt="The midpoint value 4 is too small for target 8." loading="lazy" decoding="async"><figcaption>The midpoint value 4 is too small for target 8.</figcaption></figure>

The interval starts at [0, 7]. Rounding down, mid = 0 + (7 − 0)/2 = 3.

<p>So the midpoint is arr[3] = 4 which is less than our target so we know our target should be located in the second half of our search space. To reflect this we define our search space by setting the left pointer to mid+1 as shown below.</p>

<p>Note that if the target was less than the midpoint we would set our right pointer to mid-1 instead.</p>

<figure class="note"><img src="/figures/42.webp" alt="The new midpoint, 6, also rules out the left side." loading="lazy" decoding="async"><figcaption>The new midpoint, 6, also rules out the left side.</figcaption></figure>

Now the interval is [4, 7]. The midpoint is 4 + floor(3/2) = 5.

<p>So the midpoint is arr[5] = 6 which is less than our target. So we move our search space to the second half.</p>

<figure class="note"><img src="/figures/43.webp" alt="Only 8 remains after comparing with 7." loading="lazy" decoding="async"><figcaption>Only 8 remains after comparing with 7.</figcaption></figure>

The interval becomes [6, 7], so the midpoint is 6.

<p>So the midpoint arr[6]=7 which is again less than our target. We move our search space to the second half.</p>

<figure class="note"><img src="/figures/44.webp" alt="The final candidate equals the target." loading="lazy" decoding="async"><figcaption>The final candidate equals the target.</figcaption></figure>

Only [7, 7] remains. The midpoint and both bounds now agree.

<div data-trace="binary"></div>

<p>So we see that when our left pointer and right pointer are equal to each other, our search space has narrowed down to a single element giving us arr[7] as the midpoint which we find is equal to our target. So our search is complete.</p>

<p>If this value was less than our target our left and right pointers would cross leading us to return -1 as the value indicating that our target was not found.</p>

<p>We can see that this search took us 4 iterations, whereas if we were doing a linear search we would have to check each element in order giving us 8 iterations until we found our target.</p>

## Binary Search Implementation

~~~cpp
int binarySearch(vector<int>& nums, int target){
    int l = 0, r = int(nums.size())-1;
    while(l <= r){
        int mid = l + (r-l)/2;
        if(target < nums[mid]) // search left half
            r = mid-1;
        else if(target > nums[mid]) // search right half
            l = mid+1;
        else // target found
            return mid;
    }
    return -1; // target not found
}
~~~

## Time Complexity: O(log n)

<ul>
<li>Each iteration of the loop reduces the search space by half. In the worst case, it takes log n comparisons to find the target (or to conclude it isn't in the array).</li>
<li><strong>Example</strong> · If there are 1000 elements, binary search will need at most log₂(1000) ≈ 10 comparisons.</li>
</ul>

## Space Complexity: O(1)

<ul>
<li>Binary search uses a constant amount of extra space, as it only requires a few integer variables for l, r, and mid.</li>
</ul>

## Overflow-safe Mid Computation

The obvious midpoint is (l + r) / 2. I used l + (r − l) / 2 in the code for a reason.

<p>However this is something we want to avoid, because if both left and right pointers are large integers, their sum (l + r) could exceed the maximum value an integer can store (e.g., in 32-bit systems, INT_MAX is 231−1231−1). This leads to integer overflow, where the sum wraps around to a negative value or a much smaller value, causing incorrect results.</p>

<p><strong>For example</strong></p>

<ul>
<li>Let’s say l = INT_MAX - 1 and r = INT_MAX.</li>
<li>Then, l + r = (INT_MAX - 1) + INT_MAX = 2 * INT_MAX - 1, which is greater than the maximum value a 32-bit integer can represent. This would cause overflow.</li>
</ul>

<p>To avoid this overflow, the formula is rewritten as: mid = l+(r-l)/2</p>

## Why This Works

For nonnegative indices l ≤ r, the difference r − l is at most r. If the search spans the full signed integer range, C++20 also offers std::midpoint.

<ul>
<li>If l = 1 and r = INT_MAX, then r - l = INT_MAX - 1, which is still a safe value.</li>
<li><strong>Halving the difference</strong> · We then divide this difference by 2, which effectively finds the midpoint relative to l.</li>
<li><strong>Adding to l</strong> · Finally, we add this halved difference back to l, ensuring that the result falls within the valid integer range without causing overflow.</li>
</ul>

<p>So by avoiding direct addition of low and high, this formula ensures the intermediate result stays within the bounds of the integer type.</p>

## Variations of Binary Search

<p><strong>Binary search can also be applied to problems like</strong></p>

<ul>
<li>Finding the first occurrence of a target element (instead of just any occurrence).</li>
<li>Finding the last occurrence of a target element.</li>
<li>Finding the smallest element that is greater than or equal to a given value (useful in range queries or problems like finding an insertion position).</li>
</ul>

<p>For each of these problems, minor modifications in the logic are required, but the core idea of halving the search space remains the same.</p>

<details class="recall"><summary><small>Quick check</small>Why update an inclusive bound to mid + 1 or mid − 1?</summary><p>A failed comparison rules out mid. Keeping it can stall a two-element search.</p></details>

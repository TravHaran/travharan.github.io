Algo Fundamentals — When to start a new subarray
Arrays
Derive Kadane’s algorithm from the quadratic search and recover the winning indices.

Given positive and negative integers, which nonempty contiguous stretch has the largest sum? I’ll start with the brute-force search, then keep just enough information to decide what to do with the next value.

## Brute Force

Fix the left endpoint. Add one element at a time as the right endpoint advances, and record the largest total. Repeat for every possible start. There are n(n + 1)/2 intervals, so this takes O(n²) time.

~~~cpp
// Brute Force O(n^2)
int bruteForce(const vector<int>& nums){
    int maxSum = nums[0];
    for(int i = 0; i < nums.size(); i++){
        int curSum = 0;
        for(int j = i; j < nums.size(); j++){
            curSum += nums[j];
            maxSum = max(maxSum, curSum);
        }
    }
    return maxSum;
}
~~~

Two consecutive candidate subarrays share most of their values. The useful question is whether the best sum ending one position earlier helps the next value. A negative running total hurts every extension. A negative element on its own can still connect two profitable stretches.

## Optimized Approach (Kadane’s algorithm)

<p>The key idea here is that as you scan through the array, you want to keep track of the best subarray sum at each position. The trick is to realize that when you’re at a particular element, you only have two choices:</p>

<ul>
<li>start a new subarray from this element</li>
<li>continue the subarray from the previous element</li>
</ul>

For a value x, compare x with x plus the best sum ending at the previous index. Store the larger of the two, then update the overall best.

<p>Let’s walk through Kadane's Algorithm step by step with the array [4, -1, 2, -7, 3, 4] to see how it decides when to continue the current subarray and when to start a new one.</p>

<figure class="note"><img src="/figures/6.webp" alt="Kadane’s running sum on [4, −1, 2, −7, 3, 4]. Restarting at 3 makes the final pair worth 7." loading="lazy" decoding="async"><figcaption>Kadane’s running sum on [4, −1, 2, −7, 3, 4]. Restarting at 3 makes the final pair worth 7.</figcaption></figure>

<div data-trace="kadane"></div>

<p>We see from the above example that the only time it makes sense to start a fresh subarray is at i=4, and continuing that subarray to the end gives us [3, 4] with a max_sum of 7, which is our final answer.</p>

<p><strong>This linear algorithm can be implemented as follows</strong></p>

~~~cpp
// kadane's algo O(n)
int kadanes(const vector<int>& nums){
    // initial state
    int max_sum = INT_MIN;
    int cur_sum = 0;
    for(int i = 0; i < nums.size(); i++){
        // continue subarray or start fresh
        cur_sum = max(cur_sum + nums[i], nums[i]);
        // update max
        max_sum = max(max_sum, cur_sum);
    }
    return max_sum;
}
~~~

## Sliding Window Variation

The sum tells us how good the answer is. I also want to know which elements produced it.

<p>You are given an array of integers which could be positive or negative, and you want to find a non-empty subarray with the largest sum, and return the left and right index of the max subarray sum, assuming there’s exactly one result (no ties).</p>

<p>We can have two pointers l and r, and modify our approach above to simply return the window of the max subarray we have. This can be simply implemented as follows:</p>

~~~cpp
// kadane's algo O(n)
pair<int, int> kadanes(const vector<int>& nums){
    // initial state
    int max_sum = INT_MIN;
    int cur_sum = 0, l = 0;
    pair<int, int> result;
    for(int r = 0; r < nums.size(); r++){
        // continue subarray or start fresh
        if(nums[r] > cur_sum + nums[r]){ // start fresh
            l = r;
            cur_sum = nums[r];
        } else cur_sum += nums[r]; // continue subarray

        // update max sum if needed
        if(cur_sum > max_sum){
            max_sum = cur_sum;
            result = {l, r}; // store indices of max subarray
        }
    }
    return result;
}
~~~

The right boundary moves on every iteration. Move the left boundary only when restarting gives a better sum. Save both indices whenever the best improves.

<details class="recall"><summary><small>Quick check</small>What does [−4, −2, −7] return?</summary><p>−2. Initializing the best sum to zero would allow an empty answer.</p></details>

Algo Fundamentals — When a window should shrink
Arrays
Compare a run of identical values with the shortest subarray that reaches a target.

## Expanding-only (one-directional)

<p>The key idea behind this sliding window pattern is that the window expands to maintain a property and resets when violated.</p>

<p><strong>To expand further on this let’s consider the following problem</strong></p>

<p>Given an array, find the length of the longest subarray, with the same value in each position.</p>

<p>To solve this problem we can initiate two pointers l &amp; r to represent our sliding window, and increment r as long as arr[r]==arr[l], as soon as arr[r]!=arr[l] then we set l = r. While we are moving our window we keep track of the max length of the window. This approach can be implemented as follows:</p>

~~~cpp
// O(n) Sliding Window
int longestSubarray(const vector<int>& nums){
    int l = 0, maxLen = 0;
    for(int r = 0; r < nums.size(); r++){
        if(nums[r] != nums[l]) l = r; // reset window
        maxLen = max(maxLen, r-l +1);
    }
    return maxLen;
}
~~~

## Expanding and shrinking (two-directional)

Here the goal is to find the shortest contiguous subarray whose sum reaches a positive target. Assume all input values are positive.

<p>Given an array of positive integers, find the minimum length subarray, where the sum is greater than or equal to the target. If there is no such subarray, return 0 instead.</p>

<p>The key idea here is to grow our window until the sum equals or exceeds our target, then we shrink our window until we are below the target, and repeat this process until we’ve gone through the entire array.</p>

To start, we can initiate a window with l & r pointers on the first element of the array and expand the window until the sum of elements in the window is greater than or equal to the target. Once this condition is satisfied we keep track of this window length and update the minimum window length as necessary, then we move the left pointer until this condition is no longer satisfied. We must make sure to keep track of the sum of elements in our window as we expand and shrink.

~~~cpp
// O(n) Sliding Window
int minSubarray(const vector<int>& nums, int target){
    int l = 0, curSum = 0, minLen = INT_MAX;
    for(int r = 0; r < nums.size(); r++){
        curSum += nums[r];
        while(curSum >= target){ // shrink window
            minLen = min(minLen, r-l+1);
            curSum -= nums[l];
            l++;
        }
    }
    return minLen==INT_MAX ? 0 : minLen;
}
~~~

<p>Now looking at the above approach you may be thinking: there is an inner while loop inside another for loop, isn't the time complexity O(n²)?</p>

The right pointer moves at most n times. The left pointer also moves at most n times across the entire scan. Even though one expansion may trigger many removals, there are at most 2n pointer advances in total. The scan is linear.

<details class="recall"><summary><small>Quick check</small>Why do we require positive values for the shrinking sum window?</summary><p>Removing a negative can increase the sum. In [1, −1, 5] with target 5, stopping as soon as the sum drops below 5 misses [5].</p></details>

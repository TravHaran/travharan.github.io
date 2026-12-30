Algo Fundamentals — A fixed sliding window
Arrays
Find nearby duplicates by keeping just the values that could still match.

<p><strong>Let’s consider the following problem</strong></p>

<p>Given an array, return true if there are two elements within a window of size k that are equal.</p>

## Brute Force

<p>The brute force approach would be to look at every possible window of size k and do a check.</p>

<p>Since each window could start at each index of the array, and from each index a window could go up to length k, going through all possible windows would take O(n × k) time. The implementation of this approach would be as follows:</p>

~~~cpp
// Check if array contains a pair of duplicate values
// where the two duplicates are fewer than k positions from each other
// O(n*k)
bool closeDuplicatesBruteForce(vector<int>& nums, int k){
    int n = nums.size();
    for(int l = 0; l < n; l++){
        for(int r = l+1; r < min(l+k, n); r++){
            if(nums[l]==nums[r]) return true;
        }
    }
    return false;
}
~~~

## Optimized with hash set

<p>The brute force approach above can be optimized to a linear algorithm if we use a hash set. The idea is to maintain a set of elements in the current window of size k, using a rolling hash set. If you encounter a duplicate within this window, you return true; otherwise, you slide the window by removing the element that goes out of bounds. We will use two pointers l &amp; r to represent the bounds of our sliding window. This approach is implemented below.</p>

~~~cpp
// O(n) Sliding Window
bool closeDuplicates(vector<int>& nums, int k){
    if (k < 2) return false;
    unordered_set<int> window;
    int l = 0;
    for(int r = 0; r < nums.size(); r++){
        // If the window length exceeds k, remove the leftmost element
        if(r - l + 1 > k){
            window.erase(nums[l]);
            l++;
        }
        if(window.count(nums[r])) return true; // found duplicate
        window.insert(nums[r]);
    }
    return false;
}
~~~

The set holds at most k values. Every insertion and removal takes constant expected time, giving O(n) expected time and O(k) extra space. If the question instead allows an index difference of k, use a window of k + 1 positions.

<details class="recall"><summary><small>Quick check</small>Does [4, 1, 4] contain a duplicate in a window of two?</summary><p>No. The indices differ by two, so the smallest window containing both has length three.</p></details>

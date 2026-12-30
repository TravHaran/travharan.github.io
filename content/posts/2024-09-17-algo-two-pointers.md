Algo Fundamentals — Two pointers moving inward
Arrays
Use the same pair of indices for palindrome checks and a target sum in sorted data.

<p>While the two pointer approach is similar to the sliding window approach in concept it does have its distinction. The sliding window pattern maintains a dynamic, contiguous subarray or substring (the "window") and adjusts its size by expanding or shrinking the window to meet specific conditions. On the other hand,The two-pointer pattern typically involves two pointers moving independently, often towards each other, to compare elements or find pairs, without necessarily focusing on a contiguous range.</p>

## Opposing Two-Pointer

<p>This is a common approach where you initialize two pointers on both ends, and have the left and right pointers move toward each other while comparing corresponding characters.</p>

<p><strong>To see this in action let’s consider the following problem</strong></p>

<p>Given an array check if it is a palindrome</p>

<p>An array is a palindrome if it is the same array if it were to be reversed.</p>

<p>We can solve this problem in an efficient manner using a two pointer approach. Since the array must be symmetrical we can initialize two pointers l &amp; r. The left pointer, l, would be at the beginning of the array, and r would be at the end, and then we would simply compare the elements at these two points to make sure that they are equal and then bring the pointers closer. We can continuously repeat this process until the left pointer doesn’t cross the right pointer and if at any point the elements are not equal we simply return false.</p>

~~~cpp
// O(n) Two Pointer
bool isPalindrome(string word){
    int l = 0, r = int(word.size())-1;
    while(l < r){
        if(word[l]!=word[r]) return false;
        l++;
        r--;
    }
    return true;
}
~~~

<p><strong>Now let’s take a look at a more complicated problem</strong></p>

<p>Given a sorted input array, return the two indices of two elements which sum up to the target value. Assume there’s exactly one solution.</p>

<p>To solve this problem efficiently we can combine opposing two-pointer approach with the fact that the array is sorted. We know that for a sorted array (increasing) as we go from right to left the value decreases, and as we go from left to right the value increases. Therefore we can initialize our opposing left and right pointers and if the sum of the arr[l] + arr[r] is less than our target, we know that we can increase the sum by incrementing the left pointer. In the same manner we know that if our sum is greater than the target then we can decrease the sum by decrementing the right pointer. In the final case where the sum is equal to the target then we know that we have found our pair, however if the two pointers cross then we know that the pair does not exist.</p>

~~~cpp
// O(n) Two Pointer
pair<int, int> targetSum(vector<int>& nums, int target){
    int l = 0, r = int(nums.size())-1;
    while(l < r){
        int sum = nums[l]+nums[r];
        if(sum > target) r--;
        else if(sum < target) l++;
        else return {l, r}; // pair found
    }
    return {-1,-1}; // pair not found
}
~~~

<div data-trace="pair"></div>

<details class="recall"><summary><small>Quick check</small>Why can I discard the left value when the sum is too small?</summary><p>It already has the largest available partner. Every other partner makes that same left value no more useful.</p></details>

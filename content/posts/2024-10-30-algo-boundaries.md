Algo Fundamentals — First, last and lower bound
Binary search
Adapt one binary search to three questions about duplicate values.

## Find First Occurrence

<p>In this problem, we need to find the first occurrence of a target element in a sorted array. The key difference is that even after finding the target, you have to continue searching in the left half to ensure that there isn't an earlier occurrence.</p>

## Intuition

When arr[mid] equals the target, remember mid as a candidate.

If mid is zero or arr[mid − 1] differs, this is already the first occurrence. The implementation also works without a special neighbor check.

Keep searching on the left by setting high to mid − 1. Return the last saved candidate.

## Implementation

~~~cpp
int binarySearchFirst(vector<int>& nums, int target){
    int l = 0, r = int(nums.size())-1;
    int first = -1;
    while(l <= r){
        int mid = l+(r-l)/2;
        if(target < nums[mid]) // search left half
            r = mid-1;
        else if(target > nums[mid]) // search right half
            l = mid+1;
        else { // target found
            first = mid; // potential first occurrence
            // continue search in left half
            r = mid-1;
        }
    }
    return first;
}
~~~

## Find Last Occurrence

<p>In this variation, we need to find the last occurrence of a target element in a sorted array. The key difference is that even after finding the target, you have to continue searching in the right half to ensure that there isn't an earlier occurrence.</p>

## Intuition

When arr[mid] equals the target, save the index and check for a later match.

The current match is the last one if mid is the final index or arr[mid + 1] differs from the target.

The code keeps searching on the right by setting low to mid + 1. A later match replaces the saved index.

## Implementation

~~~cpp
int binarySearchLast(vector<int>& nums, int target){
    int l = 0, r = int(nums.size())-1;
    int last = -1;
    while(l <= r){
        int mid = l+(r-l)/2;
        if(target < nums[mid]) // search left half
            r = mid-1;
        else if(target > nums[mid]) // search right half
            l = mid+1;
        else { // target found
            last = mid; // potential last occurrence
            // continue search in right half
            l = mid+1;
        }
    }
    return last;
}
~~~

## Find Smallest Element Greater than or equal to value

<p>In this problem, we want to find the smallest element that is greater than or equal to a given target. The idea is to keep track of any candidate element that satisfies this condition while still trying to find a smaller valid element. This variation of binary search is very useful for cases where we need to find the insertion position in a sorted array.</p>

## Intuition

<ul>
<li>When arr[mid] &gt;= target, store mid as a candidate because it satisfies the condition.</li>
<li>Then, continue searching the left half (move high to mid - 1) to see if there's an even smaller valid element.</li>
<li>If arr[mid] &lt; target, move to the right half.</li>
</ul>

## Implementation

~~~cpp
int binarySearchInsert(vector<int>& nums, int target){
    int l = 0, r = int(nums.size())-1;
    int res = -1;
    while(l <= r){
        int mid = l+(r-l)/2;
        if(nums[mid] >= target){
            res = mid; // current smallest valid element
            r = mid-1; // continue search left
        } else {
            l = mid+1; // search right
        }
    }
    return res;
}
~~~

This version returns −1 if no element qualifies. For a general insertion position, return the array length in that case, as std::lower_bound does.

<details class="recall"><summary><small>Quick check</small>In [1, 3, 3, 7], what does lower bound return for 4?</summary><p>Index 3, the position of 7. A search for exact equality would fail.</p></details>

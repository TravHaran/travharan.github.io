Algo Fundamentals — Merge sort, from leaves to root
Sorting
Split an array down to single elements, then merge sorted runs with two pointers.

<p>The main idea with merge sort is to take the input array and split it into two approximately equal halves, and continue splitting in this manner until we can’t split anymore. Then you are left with the array broken into single elements which we know are already sorted. Now when you have two sorted arrays you can merge them back into sorted order. This merge process can be done with a two pointer approach where we compare the values to ensure that we insert the smallest element from either sorted array in the merged array. This is illustrated in the image below:</p>

<p>First we divide the array until we reach our base case of individual elements:</p>

<figure class="note"><img src="/figures/30.webp" alt="Split [3, 2, 4, 1, 6] down to singletons." loading="lazy" decoding="async"><figcaption>Split [3, 2, 4, 1, 6] down to singletons.</figcaption></figure>

<p><strong>Next we merge our subarrays into sorted order</strong></p>

<figure class="note"><img src="/figures/31.webp" alt="Merging from the leaves produces [1, 2, 3, 4, 6]." loading="lazy" decoding="async"><figcaption>Merging from the leaves produces [1, 2, 3, 4, 6].</figcaption></figure>

~~~cpp
void merge(vector<int>& nums, int l, int m, int r);
void mergeSort(vector<int>& nums, int l , int r){
    if(l >= r) return; // base case, no sort required
    int m = l + (r-l)/2; // compute middle
    mergeSort(nums, l, m); // sort left half
    mergeSort(nums, m+1, r); // sort right half
    merge(nums, l, m, r); // merge sorted halves
}

void merge(vector<int>& nums, int l, int m, int r){
    // copy sorted left & right halves to temp arrays
    vector<int> L = {nums.begin()+l, nums.begin()+m+1};
    vector<int> R = {nums.begin()+m+1, nums.begin()+r+1};
    // use three pointers
    int p1 = 0; // pointer to first half
    int p2 = 0; // pointer to second half
    int i = l; // array insert position
    // merge by inserting smallest value
    while(p1 < L.size() && p2 < R.size()){
        nums[i] = (L[p1] <= R[p2]) ? L[p1++] : R[p2++];
        i++;
    }
    // merge left over elements
    while(p1 < L.size()) nums[i++] = L[p1++];
    while(p2 < R.size()) nums[i++] = R[p2++];
}

vector<int> sortArray(vector<int>& nums) {
    int l = 0, r = int(nums.size())-1;
    mergeSort(nums, l, r);
    return nums;
}
~~~

<p>This is known as a divide and conquer technique, as we’re breaking the problem down into subproblems and solving them. One thing to note here is how we handle the equality when merging the left and right portions: (L[p1] &lt;= R[p2])</p>

<p>This maintains the order for equal values since if the value in the left is equal to the value in the right, we will merge the left one first since that comes before the right one in the original array. Therefore this sorting algorithm is stable.</p>

## Time Complexity

<p>Each time the array is split into two halves, the number of subarrays doubles, and the size of each subarray is halved. This step runs in O(log n) time because we divide the array in half at each level until we reach individual elements. The number of levels in this recursive splitting is log₂(n), where n is the number of elements in the array.</p>

## 2. Merge Step

<p>At each level of recursion, the merging process compares elements from two halves and combines them into a single sorted array. This process takes O(n) time at each level, since every element needs to be considered during the merging process.</p>

<p><strong>Total</strong></p>

<p>Since there are log n levels of recursion, and at each level we spend O(n) time merging, the overall time complexity is:</p>

## Space Complexity

<p>Merge Sort requires O(n) additional space for the temporary arrays used during merging. This is because we need space to hold the two halves while merging them back into a single array.</p>

<p>Thus, the time complexity of Merge Sort is O(n log n), and the space complexity is O(n).</p>

<details class="recall"><summary><small>Quick check</small>Why take the left item on ties?</summary><p>The left run came first in the original input. Choosing it first preserves stability across the split.</p></details>

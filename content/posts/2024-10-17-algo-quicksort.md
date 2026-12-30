Algo Fundamentals — Quicksort and the pivot
Sorting
Partition [6, 2, 4, 1, 3] by hand and see what median-of-three changes.

Merge sort splits by position. Quicksort chooses a pivot value and partitions the data around it. For the first trace I’ll take the rightmost element and keep all strictly smaller elements in a prefix.

<p>Let’s illustrate this process with the example input array: [6, 2, 4, 1, 3]</p>

<figure class="note"><img src="/figures/32.webp" alt="Start with pivot 3 at the right edge." loading="lazy" decoding="async"><figcaption>Start with pivot 3 at the right edge.</figcaption></figure>

<p>As seen above we chose our pivot as the right most element, and started a left pointer at the leftmost element. Then we begin the process where we iterate from the start of the array to the end, just before our pivot, checking if the value at each step is less than or equal to our pivot value. If it is then we swap it with the left pointer and increment the left pointer. The idea here is to partition the array in place without using extra memory. As seen above at the first iteration 6 is greater than our pivot: 3, so we move on.</p>

<figure class="note"><img src="/figures/33.webp" alt="The first candidate, 6, stays on the larger side." loading="lazy" decoding="async"><figcaption>The first candidate, 6, stays on the larger side.</figcaption></figure>

<p>Now as we move to the next iteration we notice that our current value is indeed less than our pivot, so we can swap it with the element at our left pointer, increment our left pointer and move to the next iteration where we find that 4 &gt; 3, so no swap is necessary.</p>

<figure class="note"><img src="/figures/34.webp" alt="Swap 2 into the next smaller slot. Skip 4." loading="lazy" decoding="async"><figcaption>Swap 2 into the next smaller slot. Skip 4.</figcaption></figure>

<p>In the next iteration we find that the element 1 is indeed less than 3, so we swap with the left pointer and increment the left pointer, and move onto the next iteration.</p>

<figure class="note"><img src="/figures/35.webp" alt="Move 1 beside 2." loading="lazy" decoding="async"><figcaption>Move 1 beside 2.</figcaption></figure>

<p>Now at our current iteration we see that we have reached the end of our array and the element is equal to the pivot, in which case we need to place our pivot element in the correct position. We know that every element behind our left pointer is less than the pivot. Therefore, our pivot should go at the position where the left pointer points to. So our final step in the partition process is to swap the pivot element with the left pointer element. Now our array is properly partitioned, with our pivot element, 3, at its correct position. Now we recursively run our partitioning process on the left and right partition until we are left with our sorted array as shown below:</p>

<figure class="note"><img src="/figures/36.webp" alt="Put 3 between the smaller and larger partitions and sort each side." loading="lazy" decoding="async"><figcaption>Put 3 between the smaller and larger partitions and sort each side.</figcaption></figure>

Only the two sides still need work. Stop when a range has zero or one element. A pivot that lands at an endpoint leaves one empty side and can still leave a long range on the other.

~~~cpp
void quickSort(vector<int>& nums, int s, int r){
    // base case
    if(s>=r) return;
    // chose pivot
    int p = r;
    // partition
    int l = s;
    for(int i = l; i < r; i++){
        if(nums[i] < nums[p]){
            // swap
            int temp = nums[l];
            nums[l] = nums[i];
            nums[i] = temp;
            l++;
        }
    }
    // place partition in correct spot
    int temp = nums[l];
    nums[l] = nums[p];
    nums[p] = temp;
    // recursively partition left and right
    // ignore our pivot element at position l
    quickSort(nums, s, l-1);
    quickSort(nums, l+1, r);
}

vector<int> sortArray(vector<int>& nums){
    int l = 0, r = int(nums.size())-1;
    quickSort(nums, l, r);
    return nums;
}
~~~

<p>One thing to note here is that we are selecting our pivot in a very naive manner, and we should be more careful in selecting our pivot as that determines how balanced the partitions are which directly impacts our algorithm runtime.</p>

<p>The goal is to choose a pivot that divides the array into two balanced subarrays, minimizing the recursion depth and ensuring the time complexity remains closer to the optimal O(n log n). Here are several common strategies for choosing a good pivot:</p>

<p><strong>1. First or Last Element (Naive Approach)</strong></p>

<ul>
<li><strong>Description</strong> · Choose the first or last element of the array as the pivot.</li>
<li><strong>Pros</strong> · Simple and easy to implement.</li>
<li><strong>Cons</strong> · Can lead to the worst-case time complexity O(n²) when the array is already sorted or nearly sorted, since the pivot won't split the array well.</li>
<li><strong>Use Case</strong> · Rarely recommended unless the array is random and the likelihood of the worst case is low.</li>
</ul>

<p><strong>2. Random Pivot</strong></p>

<ul>
<li><strong>Description</strong> · Randomly select any element from the array as the pivot.</li>
<li><strong>Pros</strong> · Helps reduce the likelihood of consistently choosing bad pivots (like in the sorted array case). Ensures better partitioning on average.</li>
<li><strong>Cons</strong> · Though better than picking the first/last element, random selection still doesn't guarantee perfectly balanced partitions.</li>
<li><strong>Use Case</strong> · Useful in practice because it’s simple to implement and usually improves performance compared to fixed pivots (like the first or last element).</li>
</ul>

<p><strong>3. Median of Three (or Five)</strong></p>

<ul>
<li><strong>Description</strong> · Choose the pivot as the median of the first, middle, and last elements of the array. In some variations, the median of five random elements is chosen.</li>
<li><strong>Pros</strong> · Often gives a better estimate of the "true" median of the array than a random pivot. Helps avoid worst-case behavior on already sorted arrays or reverse sorted arrays.</li>
<li><strong>Cons</strong> · Slightly more overhead due to calculating the median of the three elements, but this is still negligible compared to the overall sorting time.</li>
<li><strong>Use Case</strong> · Common in practical implementations as it balances simplicity and performance, and it avoids worst-case scenarios more effectively than a purely random pivot.</li>
</ul>

<p><strong>4. Median of Medians (Deterministic Select)</strong></p>

<ul>
<li><strong>Description</strong> · This is a more complex method where the array is divided into small groups (e.g., groups of 5), and the median of each group is found. Then the median of those medians is used as the pivot.</li>
<li><strong>Pros</strong> · Guarantees a pivot close to the true median, ensuring that the partitioning is very balanced, which avoids the worst-case scenario. Leads to a time complexity of O(n log n) consistently.</li>
<li><strong>Cons</strong> · More computationally expensive because finding the median of medians takes O(n) time. This can slow down the algorithm's constant factors, even though it avoids the worst case.</li>
<li><strong>Use Case</strong> · Rarely used in practice for general sorting due to the overhead. It's typically applied in special algorithms where worst-case performance guarantees are needed, like deterministic selection algorithms.</li>
</ul>

<p>Median of Three is often the most practical choice for typical Quicksort implementations, as it provides good performance with minimal overhead. The modified quicksort algorithm with median of three pivot selection, and c++ in built swap method (to reduce code) is shown below:</p>

~~~cpp
int medianOfThree(vector<int>& nums, int s, int r){
    int mid = s+(r-s)/2;
    if(nums[s] > nums[mid]) swap(nums[s], nums[mid]);
    if(nums[s] > nums[r]) swap(nums[s], nums[r]);
    if(nums[mid] > nums[r]) swap(nums[mid], nums[r]);
    return mid;
}

void quickSort(vector<int>& nums, int s, int r){
    // base case
    if(s>=r) return;
    // chose pivot using median of three
    int p = medianOfThree(nums, s, r);
    swap(nums[p], nums[r]); // Move median element to the end as pivot
    p = r;
    // partition
    int l = s;
    for(int i = l; i < r; i++){
        if(nums[i] < nums[p]){
            swap(nums[l], nums[i]);
            l++;
        }
    }
    // place partition in correct spot
    swap(nums[l], nums[p]);
    // recursively partition left and right
    // ignore our pivot element at position l
    quickSort(nums, s, l-1);
    quickSort(nums, l+1, r);
}

vector<int> sortArray(vector<int>& nums) {
    int l = 0, r = int(nums.size())-1;
    quickSort(nums, l, r);
    return nums;
}
~~~

<p>One thing to note here is that Quicksort is not a stable sorting algorithm.</p>

<p>The partitioning process involves swapping elements based on comparisons with the pivot. These swaps can disrupt the original order of equal elements. For example, if two equal elements appear in different parts of the array and they are swapped during partitioning, their relative order can change.</p>

## Time Complexity

<ul>
<li><strong>Best Case</strong> · O(n log n)</li>
<li>If the pivot divides the array into two roughly equal halves at each step, Quick Sort behaves optimally.</li>
<li>This happens when the pivot is chosen well, so the partitioning process occurs evenly. In this case, the recursive depth is log n because we halve the array each time, and at each level, we spend O(n) time to partition.</li>
<li>Total time = O(n log n).</li>
<li><strong>Average Case</strong> · O(n log n)</li>
<li>On average, Quicksort behaves like the best case, where the array is not perfectly split, but the partitions are fairly balanced.</li>
<li>This gives a similar time complexity to the best case, i.e., O(n log n).</li>
<li><strong>Worst Case</strong> · O(n²)</li>
<li>The worst-case occurs when the pivot divides the array in a highly unbalanced way, such as when the pivot is the smallest or largest element repeatedly.</li>
<li>In this case, the recursion depth becomes O(n) because the partitioning step only reduces the array size by 1 element, and we still spend O(n) time at each level to partition.</li>
<li>Total time = O(n²).</li>
</ul>

<p>The worst case typically occurs when the input array is already sorted (in ascending or descending order) and the pivot is chosen as the first or last element, but this can be mitigated with good pivot selection strategies like randomization or choosing the median.</p>

## Space Complexity

<ul>
<li><strong>In-Place Sorting</strong> · O(log n)</li>
<li>Quick Sort is an in-place sorting algorithm, so it does not require extra space for an additional array. However, the recursive function calls add to the space complexity.</li>
<li>In the best and average cases, the recursion depth is O(log n), so the space complexity due to the call stack is O(log n).</li>
<li><strong>Worst Case</strong> · O(n)</li>
<li>In the worst case, the recursion depth can be as large as O(n), leading to a space complexity of O(n) due to the call stack.</li>
</ul>

<details class="recall"><summary><small>Quick check</small>Can median-of-three prevent the worst case?</summary><p>No. If all keys are equal, this strict two-way partition leaves one side empty every time.</p></details>

Algo Fundamentals — Stability and insertion sort
Sorting
Grow a sorted prefix one item at a time and count every comparison in reverse order.

<p>When it comes to sorting algorithms, there are two categories: stable and unstable. The difference between a stable and unstable sort lies in how they handle elements with equal values during the sorting process.</p>

## Stable Sort

<p>A sorting algorithm is stable if it preserves the relative order of elements with equal keys (values). In other words, if two elements are equal, they remain in the same relative order as they were in the original array.</p>

## Example

<ul>
<li>Suppose you are sorting a list of people by age, and some people have the same age. A stable sort will ensure that people with the same age remain in the same relative order as they appeared before sorting.</li>
</ul>

<p><strong>Before sorting</strong></p>

<ul>
<li><strong>(Name</strong> · A, Age: 25), (Name: B, Age: 20), (Name: C, Age: 25)</li>
</ul>

<p><strong>After stable sort (by age)</strong></p>

<ul>
<li><strong>(Name</strong> · B, Age: 20), (Name: A, Age: 25), (Name: C, Age: 25)</li>
<li>(The relative order of A and C is preserved.)</li>
</ul>

## Unstable Sort

<p>A sorting algorithm is unstable if it does not guarantee preserving the relative order of elements with equal keys. The relative order of equal elements may change after sorting.</p>

## Example

<p>Sorting the same list of people by age using an unstable sort may result in:</p>

<p><strong>Before sorting</strong></p>

<ul>
<li><strong>(Name</strong> · A, Age: 25), (Name: B, Age: 20), (Name: C, Age: 25)</li>
</ul>

<p><strong>After unstable sort (by age)</strong></p>

<ul>
<li><strong>(Name</strong> · B, Age: 20), (Name: C, Age: 25), (Name: A, Age: 25)</li>
<li>(The relative order of A and C has changed.)</li>
</ul>

## Common Sorting Algorithms

<ul>
<li><strong>Stable sorts</strong> · Merge Sort, Bubble Sort, Insertion Sort</li>
<li><strong>Unstable sorts</strong> · Quick Sort, Heap Sort, Selection Sort</li>
</ul>

<p>Stable sorting is often important when multiple attributes need to be sorted in phases, ensuring the earlier sort order is preserved in later phases. We will explore these various sorting algorithms in the sections to follow.</p>

## Insertion Sort

<p><strong>Suppose we are given the following array</strong> · [2, 3, 4, 1, 6], and we want to sort it in increasing order to get [1, 2, 3, 4, 6].</p>

<p>The key idea here is to break the problem into subproblems. So we start off with just the first portion of the array, considering only the first element, where we know that an array of a single value is already sorted. The next subproblem is to sort the first two elements of the array, next the first three, and so on until the entire array is sorted. If we encounter elements of equal value then we don’t do anything either since the order is already maintained. Therefore since the relative order of equal value elements doesn’t change, we know that this is a stable sorting algorithm.</p>

<p>So we can solve this iteratively with loops starting with the second element since we know the first element is already in sorted order as shown in the image below:</p>

<figure class="note"><img src="/figures/25.webp" alt="The first element, 2, is already a sorted prefix." loading="lazy" decoding="async"><figcaption>The first element, 2, is already a sorted prefix.</figcaption></figure>

<p>Now we check the next element to see if it’s in sorted order, we do this by simply comparing it to the element to the left of it. Since it’s greater than it we don't need to do anything as shown below:</p>

<figure class="note"><img src="/figures/26.webp" alt="The prefix grows to [2, 3]." loading="lazy" decoding="async"><figcaption>The prefix grows to [2, 3].</figcaption></figure>

<p>Next element, 4, is also greater than three so we can continue since so far the elements are in sorted order:</p>

<figure class="note"><img src="/figures/27.webp" alt="The next value extends it to [2, 3, 4]." loading="lazy" decoding="async"><figcaption>The next value extends it to [2, 3, 4].</figcaption></figure>

<p>The next element is less than the element to the left of it, indicating that it is out of order. So now we need to insert this element into the sorted array which is all the elements to the left of it. The idea here is to compare it to each element and swap if necessary. So since 1 &lt; 4 we will swap, since 1 &lt; 3 we swap, and since 1 &lt; 2 we swap. Essentially, once we find an out of order element we keep swapping backwards until we can’t swap anymore. This is shown in below:</p>

<figure class="note"><img src="/figures/28.webp" alt="Move 1 past 4, 3 and 2 to reach the front." loading="lazy" decoding="async"><figcaption>Move 1 past 4, 3 and 2 to reach the front.</figcaption></figure>

<p>After this swap process is completed and 1 is inserted in the correct position our resulting array will be [1, 2, 3, 4, 6], then as we move to the final element we see that it is indeed already in order as 6 is less than 4. Therefore our final sorted array is shown below:</p>

<figure class="note"><img src="/figures/29.webp" alt="The final 6 is already in place." loading="lazy" decoding="async"><figcaption>The final 6 is already in place.</figcaption></figure>

<p><strong>This algorithm can be implemented as shown below</strong></p>

~~~cpp
void insertionSort(vector<int>& nums){
    // start with second element
    for(int i = 1; i < nums.size(); i++){
        int j = i-1; // get previous element
        while (j >= 0 && nums[j+1] < nums[j]){
            // swap elements
            int tmp = nums[j+1];
            nums[j+1] = nums[j];
            nums[j] = tmp;
            j--;
        }
    }
}
~~~

## Time Complexity

<p>To understand the time complexity of insertion sort let’s consider a couple cases.</p>

<p>Suppose we wanted to run insertion sort on a sorted array: [1, 2, 3, 4]</p>

<p>We know that our algorithm would iterate through each element and since everything is in sorted order the while loop would never execute leading us to an O(n) time complexity. This is the best case time complexity.</p>

<p>Suppose we wanted to run insertion sort on an array sorted in decreasing order, and we want to sort it in increasing order: [4, 3, 2, 1]</p>

<p>We know that our while loop would execute at each iteration continuing swaps all the way throughout the array. So at every iteration the inner while loop would run the max amount of times until the value is shifted all the way to the left. The worst case time complexity for this case is O(n²), but let’s see why this is the case.</p>

<p><strong>Initial state</strong> · [4, 3, 2, 1]</p>

<ul>
<li>The first element 4 is considered sorted.</li>
</ul>

<p><strong>Step 1 (Insert 3)</strong></p>

<ul>
<li>Compare 3 with 4. Since 3 &lt; 4, shift 4 to the right and insert 3 in the first position.</li>
<li><strong>Result</strong> · [3, 4, 2, 1]</li>
<li><strong>Comparisons in this step</strong> · 1</li>
</ul>

<p><strong>Step 2 (Insert 2)</strong></p>

<ul>
<li>Compare 2 with 4. Since 2 &lt; 4, shift 4 to the right.</li>
<li>Compare 2 with 3. Since 2 &lt; 3, shift 3 to the right and insert 2 in the first position.</li>
<li><strong>Result</strong> · [2, 3, 4, 1]</li>
<li><strong>Comparisons in this step</strong> · 2</li>
</ul>

<p><strong>Step 3 (Insert 1)</strong></p>

<ul>
<li>Compare 1 with 4. Since 1 &lt; 4, shift 4 to the right.</li>
<li>Compare 1 with 3. Since 1 &lt; 3, shift 3 to the right.</li>
<li>Compare 1 with 2. Since 1 &lt; 2, shift 2 to the right and insert 1 in the first position.</li>
<li><strong>Result</strong> · [1, 2, 3, 4]</li>
<li><strong>Comparisons in this step</strong> · 3</li>
</ul>

<p><strong>Total Comparisons</strong></p>

<ul>
<li><strong>First step</strong> · 1 comparison</li>
<li><strong>Second step</strong> · 2 comparisons</li>
<li><strong>Third step</strong> · 3 comparisons</li>
</ul>

<p>In general, for an input of size n, the number of comparisons in the worst case (which occurs when the array is in reverse order) would be:</p>

<ul>
<li><strong>Step 1</strong> · 1 comparison</li>
<li><strong>Step 2</strong> · 2 comparisons</li>
<li><strong>Step 3</strong> · 3 comparisons</li>
<li>...</li>
<li><strong>Step n−1</strong> · n−1 comparisons</li>
</ul>

The total is 1 + 2 + … + (n − 1) = n(n − 1)/2. Pairing the first and last terms shows why each pair adds up to n.

<p>This is O(n²) in Big-O notation because the quadratic term n² dominates as n grows larger.</p>

<p>So the worst time complexity of insertion sort is O(n²).</p>

## Space Complexity

<p>The space complexity of this algorithm is O(1). This is because we only use a few additional variables for tracking the current element being sorted and for shifting elements within the array. The sorting is done within the input array itself by repeatedly inserting elements into their correct positions, so no additional space proportional to the size of the input is needed.</p>

<details class="recall"><summary><small>Quick check</small>Why use a strict comparison when shifting?</summary><p>Equal keys keep their original order. Moving them past one another would break stability.</p></details>

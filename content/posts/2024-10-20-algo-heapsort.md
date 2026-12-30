Algo Fundamentals — Building a heap to sort in place
Sorting
Map a tree onto an array, repair subtrees and move each maximum into a sorted suffix.

If heap indexing is new, see [the priority queue chapter](/blog/algo-heap/) for a second walkthrough.

Heap Sort is a comparison-based sorting algorithm that leverages the properties of a binary heap data structure. Heap sort can be implemented with either a max heap or a min heap, but here we will take the max heap approach.

## Heap Structure

<p><strong>The following are some important terms to know</strong></p>

<ul>
<li><strong>complete binary tree</strong> · a binary tree in which all levels are completely filled except the last one. If the last level is filled partially, it should be filled from left to right</li>
<li><strong>max heap</strong> · every parent, including the root of the tree, should be greater than or equal to its child nodes, so the largest value becomes the root.</li>
<li><strong>min heap</strong> · every parent including the root of the tree, should be less than or equal to its child nodes, so the smallest value becomes the root.</li>
</ul>

<p>The heap structure takes the form of a complete binary tree which we can map to our input array to perform heap sort as shown below:</p>

<figure class="note"><img src="/figures/37.webp" alt="Level order maps the unsorted array into a complete tree." loading="lazy" decoding="async"><figcaption>Level order maps the unsorted array into a complete tree.</figcaption></figure>

Using zero-based indices, a node at i has children at 2i + 1 and 2i + 2. For a non-root node, its parent is at floor((i − 1)/2).

<p>The above tree is obviously not in heap form, so in order for the above array to be represented as a max heap it could be rearranged to look as follows:</p>

<figure class="note"><img src="/figures/38.webp" alt="After heap construction the maximum, 16, is at the root." loading="lazy" decoding="async"><figcaption>After heap construction the maximum, 16, is at the root.</figcaption></figure>

In a max heap, a parent is at least as large as either child. Siblings need not be ordered.

## Heapify

<p>The process of converting a tree/array into a max heap is known as heapify. It is also essential to understand that once the root node is popped off the heap, the tree structure may no longer satisfy the heap property. Therefore the heapify function will need to be called to restore the max heap property.</p>

<p>To represent removing the top element of our heap we can simply swap the root node with the last element in the heap. This process is depicted below:</p>

<figure class="note"><img src="/figures/39.webp" alt="Swap 31 to the end and shrink the active heap by one." loading="lazy" decoding="async"><figcaption>Swap 31 to the end and shrink the active heap by one.</figcaption></figure>

<p>As seen from the image above, the last element, 31, is no longer considered to be part of our heap since it’s now in its correctly sorted position, so we omit it from our heap. So the idea here is to keep placing the largest value at the end of our heap and omit it such that after each iteration the heap is left with one less element. Now after each swap we will have to heapify our max heap as mentioned before.</p>

<p>Heapify works in a bottom up manner. Starting from a node, it checks whether the node satisfies the heap property:</p>

<ul>
<li>compare the node with its children</li>
<li>if the node violates the heap property (i.e. in a max heap a violation would occur if the node is less than the children), swap the node with the larger child.</li>
<li>recursively apply the same operation on the swapped child to ensure the heap property is maintained throughout the subtree</li>
</ul>

<p>Essentially if an element in the array violates the max heap property, heapify will correct it by trickling the element down the tree, until the subtree rooted at index i is a max heap and the violation is corrected.</p>

<p>The heapify implementation is shown below, where heapify takes three inputs, the array, the heap size, and the index at which we need to heapify.</p>

~~~cpp
void heapify(vector<int>& nums, int n, int i){
    int largest = i;
    int left = 2*i+1;
    int right = 2*i+2;
    if(left < n && nums[largest] < nums[left]) largest = left;
    if(right < n && nums[largest] < nums[right]) largest = right;
    // check for violation
    if(largest != i){
        swap(nums[largest], nums[i]);
        heapify(nums, n, largest); // percolate down
    }
}
~~~

## Build Heap

<p>The next key component for heapsort is understanding how to build a max heap from an unsorted input array. The idea here is to apply heapify in a bottom up manner, starting from the last non-leaf node and moving up to the root. This ensures that every subtree satisfies the heap property by the time the process is finished.</p>

<p>The intuition behind starting the heapification from the last non-leaf node and working up to the root is as follows:</p>

<ul>
<li>Leaf nodes are already heaps</li>
<li>Leaf nodes are nodes without children, and as such they trivially satisfy the heap property.</li>
<li>So there is no need to run heapify on these leaf nodes.</li>
<li>Heapify fixes local violations</li>
<li>Heapify corrects the heap property for a subtree rooted at a given node.</li>
<li>It therefore assumes that the subtree rooted at the node's children are already heaps.</li>
<li>Therefore we must apply a bottom up approach starting from the last non-leaf node and working upwards.</li>
<li>By doing so we can ensure that when we heapify a node, its children are already heaps.</li>
</ul>

<p>In a binary heap represented as an array, the last non-leaf node is at index (n/2)-1. This is because in a complete binary tree, the leaf nodes make up half of the total nodes of the tree, so any index greater than or equal to n/2 is a leaf node. So to implement build-heap we call heapify on every node from (n/2)-1 to 0.</p>

~~~cpp
void buildHeap(vector<int>& nums){
    int n = nums.size(); // heap size
    int start = (n/2)-1; // last non-leaf node
    for(int i = start; i >= 0; i--){
        heapify(nums, n, i); // heapify each node
    }
}
~~~

## HeapSort Algorithm

<p>Putting everything together, the heapsort algorithm sorts a heap array, nums, as follows:</p>

<ul>
<li>build a max heap from an unsorted array</li>
<li>find the maximum element, which is located at nums[0]</li>
<li>swap elements nums[n] and nums[0] so that the maximum element is at the end of the array where it belongs.</li>
<li>decrement the heap size by one (this omits the node we just moved to the bottom of the heap, which was the largest element)</li>
<li>now run heapify on the heap in case the new root violates the max heap property</li>
<li>return to step 2</li>
</ul>

<p>Essentially the idea here is to start at the last element and iterate to the first element, where at each iteration we swap the front of the heap with the end to omit it. Then we need to reduce the heap size and run heapify from the front of the heap in case a violation occurs from the swap. So overall the sorted portion of the array grows from the end, while the heap shrinks.</p>

~~~cpp
void heapSort(vector<int>& nums){
    int n = nums.size(); // heap size();
    buildHeap(nums); // build max heap from unsorted array
    for(int i = n-1; i>= 0; i--){
        swap(nums[0], nums[i]);
        heapify(nums, --n, 0);
    }
}
~~~

## Putting the pieces together

~~~cpp
void heapify(vector<int>& nums, int n, int i){
    int largest = i;
    int left = 2*i+1;
    int right = 2*i+2;
    if(left < n && nums[largest] < nums[left]) largest = left;
    if(right < n && nums[largest] < nums[right]) largest = right;
    // check for violation
    if(largest != i){
        swap(nums[largest], nums[i]);
        heapify(nums, n, largest); // percolate down
    }
}

void buildHeap(vector<int>& nums){
    int n = nums.size(); // heap size
    int start = (n/2)-1; // last non-leaf node
    for(int i = start; i >= 0; i--){
        heapify(nums, n, i); // heapify each node
    }
}

void heapSort(vector<int>& nums){
    int n = nums.size(); // heap size();
    buildHeap(nums); // build max heap from unsorted array
    for(int i = n-1; i>= 0; i--){
        swap(nums[0], nums[i]);
        heapify(nums, --n, 0);
    }
}
~~~

<p>A key thing to note here is that heapsort is not stable. Heap sort rearranges elements based on the heap property. During the heapification process, when elements are swapped to maintain the heap, their relative order might change, even if they have equal values. This happens because heap sort treats elements based solely on their values and does not preserve their original order when equal values are encountered.</p>

## Time Complexity

<p><strong>Heap sort consists of two main phases</strong></p>

<ul>
<li>Building a max-heap (or min-heap depending on sorting order).</li>
<li>Extracting the maximum (or minimum) element from the heap repeatedly and placing it in the correct position in the sorted array.</li>
</ul>

## Phase 1: Building the Max-Heap

<p>We build a max-heap from an unsorted array, and this step ensures that the largest element is at the root of the heap. This phase uses the heapify function, which "bubbles down" a node to restore the heap property.</p>

<p><strong>Time complexity for building the heap</strong></p>

<ul>
<li>We start heapification from the last non-leaf node and move upwards to the root. Each call to heapify for a node takes O(log n) time since the node may have to move down to the leaf level in the worst case.</li>
<li>However, not all nodes require O(log n) operations. Nodes at the bottom of the tree (closer to leaves) require fewer operations.</li>
<li>The time complexity for heapifying a single node is proportional to the height of the node in the tree. Thus, the overall time complexity for building the heap from an unsorted array is O(n).</li>
<li>A more precise analysis uses the fact that half of the nodes are near the leaves, and the cost to heapify them is much lower than for nodes higher up. This amortized analysis shows that building the heap takes linear time, O(n), not O(n log n).</li>
</ul>

## Phase 2: Extracting Elements and Maintaining the Heap

<p>After building the heap, the next phase repeatedly extracts the maximum element (the root of the heap) and swaps it with the last element in the heap. Then, we reduce the heap size by one and call heapify on the new root to restore the heap property. This is repeated until the heap is empty.</p>

## The cost of repeated extraction

<ul>
<li>We perform n extractions, and each extraction requires a call to heapify, which takes O(log n) time because the height of the heap is log n.</li>
<li>Thus, the time complexity for this phase is O(n log n).</li>
</ul>

## Overall Time Complexity of Heap Sort

<p><strong>The two phases have the following time complexities</strong></p>

<ul>
<li><strong>Building the heap</strong> · O(n).</li>
<li><strong>Extracting elements (n times)</strong> · O(n log n)</li>
</ul>

Together these two phases take O(n log n).

<p>This is similar to other comparison-based sorting algorithms like merge sort and quicksort in the average case.</p>

Heapsort takes O(n log n) time in the worst case. Its array holds both the remaining heap and the growing sorted suffix.

Quicksort often has lower overhead on typical inputs, but a poor sequence of pivots can make it quadratic.

Heapsort keeps its O(n log n) upper bound regardless of the initial ordering.

## Space Complexity

The recursive heapify above needs O(log n) stack space in the worst case. A loop that updates i to the selected child instead of making a recursive call reduces auxiliary storage to O(1).

<details class="recall"><summary><small>Quick check</small>Why is building the heap linear?</summary><p>Most nodes are near the leaves. Summing heights gives n/4 + 2n/8 + 3n/16 + …, bounded by a constant times n.</p></details>

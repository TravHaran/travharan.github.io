Algo Fundamentals — Heapify and C++ priority queues
Heaps
Build a heap bottom-up and compare the default comparator with a custom one.

<p>Heapify is a process to rearrange elements in an array to satisfy the heap property.</p>

<ul>
<li>In an unsorted array, the heapify function (often applied in a bottom-up manner) transforms the array into a valid heap.</li>
<li>Used in heap construction and the heapsort algorithm.</li>
<li><strong>Time Complexity</strong> · Building a heap from an unsorted array has a complexity of O(n), as heapify starts from the last non-leaf node and works up the tree.</li>
</ul>

~~~cpp
class MinHeap{
private:
    vector<int> heap;
    int parent(int i) { return i/2; }
    int left(int i) { return 2*i; }
    int right(int i) { return 2*i + 1; }
public:
    void heapify(vector<int>& nums){
        // Reserve index 0 for the dummy node.
        heap = {0};
        heap.insert(heap.end(), nums.begin(), nums.end());
        int cur = (heap.size()-1)/2; // last non-leaf node
        while(cur > 0){
            // heapify down
            int i = cur;
            while(left(i) < heap.size()){
                if(right(i) < heap.size()
                    && heap[right(i)] < heap[left(i)]
                && heap[i] > heap[right(i)]){
                    // swap right
                    swap(heap[i], heap[right(i)]);
                    i = right(i);
                } else if(heap[i] > heap[left(i)]){
                    // swap left
                    swap(heap[i], heap[left(i)]);
                    i = left(i);
                } else // no more swaps
                break;
            }
            cur--;
        }
    }
};
~~~

## Putting the pieces together

~~~cpp
class MinHeap{
private:
    vector<int> heap;
    int parent(int i) { return i/2; }
    int left(int i) { return 2*i; }
    int right(int i) { return 2*i + 1; }
public:
    MinHeap(){
        heap = {0};
    }

    void push(int n){
        // insert at end
        heap.push_back(n);
        int i = heap.size()-1;
        // heapify up
        while(i > 1 && heap[i] < heap[parent(i)]){
            swap(heap[i], heap[parent(i)]);
            i = parent(i);
        }
    }
    int pop(){
        // empty heap
        if(heap.size() <= 1)
            throw std::out_of_range("Heap is empty");
        // swap last element with first
        int n = heap.size()-1;
        swap(heap[1], heap[n]);
        // remove the last element (previous first element)
        int res = heap.back();
        heap.pop_back();
        // heapify down from root
        int i = 1;
        while(left(i) < heap.size()){
            if(right(i) < heap.size() && heap[right(i)] < heap[left(i)]
            && heap[i] > heap[right(i)]) {
                // swap right child
                swap(heap[i], heap[right(i)]);
                i = right(i);
            } else if (heap[i] > heap[left(i)]){
                // swap left child
                swap(heap[i], heap[left(i)]);
                i = left(i);
            } else // heap satisfied
            break;
        }
        return res;
    }
    void heapify(vector<int>& nums){
        // Reserve index 0 for the dummy node.
        heap = {0};
        heap.insert(heap.end(), nums.begin(), nums.end());
        int cur = (heap.size()-1)/2; // last non-leaf node
        while(cur > 0){
            // heapify down
            int i = cur;
            while(left(i) < heap.size()){
                if(right(i) < heap.size()
                    && heap[right(i)] < heap[left(i)]
                && heap[i] > heap[right(i)]){
                    // swap right
                    swap(heap[i], heap[right(i)]);
                    i = right(i);
                } else if(heap[i] > heap[left(i)]){
                    // swap left
                    swap(heap[i], heap[left(i)]);
                    i = left(i);
                } else // no more swaps
                break;
            }
            cur--;
        }
    }
};
~~~

## Summary of Key Operations

<div class="data-table" tabindex="0"><table><tr><th>Operation</th><th>Worst-case time</th></tr><tr><td>Read top</td><td>O(1)</td></tr><tr><td>Sift up or down</td><td>O(log n)</td></tr><tr><td>Build from array</td><td>O(n)</td></tr></table></div>

## Using Heaps in C++

<p>In C++, the Standard Template Library (STL) provides a priority_queue container for implementing heaps, which can be used as both min-heaps and max-heaps. By default, C++'s priority_queue is a max-heap (i.e., the largest element has the highest priority). However, you can modify it to work as a min-heap as well.</p>

<p><strong>Here’s how to use priority_queue for both max-heaps and min-heaps</strong></p>

## Max-Heap (Default Behavior)

<p>The priority_queue in C++ defaults to a max-heap, so no additional setup is required to make it a max-heap.</p>

~~~cpp
#include <queue>
int main(){
    // create max heap
    std::priority_queue<int> maxHeap;
    // push elements
    maxHeap.push(10);
    maxHeap.push(5);
    maxHeap.push(20);
    maxHeap.push(15);
    // access and remove elements
    while(!maxHeap.empty()){
        std::cout<<maxHeap.top()<<'\n'; // access top
        maxHeap.pop(); // remove top
    }
    return 0;
}
~~~

## Explanation

<ul>
<li><strong>push</strong> · Adds an element to the heap.</li>
<li><strong>top</strong> · Returns the top element (maximum in max-heap).</li>
<li><strong>pop</strong> · Removes the top element.</li>
</ul>

## Min-Heap

<p><strong>To make a priority_queue into a min-heap, you can use a little trick by</strong></p>

<ul>
<li>Storing elements as negative values in a max-heap, so the smallest element is treated as the largest.</li>
<li>Using a custom comparator or specifying a container type.</li>
</ul>

<p><strong>Here are two methods</strong></p>

## Method 1: Using greater&lt;&gt;

<p>This is the most common method.</p>

~~~cpp
#include <queue>
int main(){
    // create min heap
    std::priority_queue<int, std::vector<int>, std::greater<>> minHeap;
    // push elements
    minHeap.push(10);
    minHeap.push(5);
    minHeap.push(20);
    minHeap.push(15);
    // access and remove elements
    while(!minHeap.empty()){
        std::cout<<minHeap.top()<<'\n'; // access top
        minHeap.pop(); // remove top
    }
    return 0;
}
~~~

## Explanation

<ul>
<li>std::greater&lt;&gt; is used as the comparator, making the priority_queue act as a min-heap.</li>
</ul>

## Method 2: Using a Custom Comparator

<p>Alternatively, you can define a custom comparator if you need more control over the sorting.</p>

~~~cpp
#include <queue>
struct MinComparator{
    bool operator()(int a, int b){
        return a > b; // this makes it a min-heap
    }
};

int main(){
    // create min heap with custom comparator
    std::priority_queue<int, std::vector<int>, MinComparator> minHeap;
    // push elements
    minHeap.push(10);
    minHeap.push(5);
    minHeap.push(20);
    minHeap.push(15);
    // access and remove elements
    while(!minHeap.empty()){
        std::cout<<minHeap.top()<<'\n'; // access top
        minHeap.pop(); // remove top
    }
    return 0;
}
~~~

## Choosing the comparator

<ul>
<li><strong>Max-Heap</strong> · Use priority_queue&lt;int&gt; maxHeap; (default behavior).</li>
<li><strong>Min-Heap</strong> · Use priority_queue&lt;int, vector&lt;int&gt;, greater&lt;int&gt;&gt; minHeap;.</li>
<li><strong>Custom Comparators</strong> · You can create your own comparator struct to control the priority order.</li>
</ul>

<p>This approach makes priority_queue very flexible for both max-heap and min-heap configurations in C++.</p>

<details class="recall"><summary><small>Quick check</small>Why start at the last parent?</summary><p>Every node after it is a leaf and already satisfies the heap property.</p></details>

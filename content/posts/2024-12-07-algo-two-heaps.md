Algo Fundamentals — A running median with two heaps
Heaps
Balance a lower and upper half so the middle is always available.

<p>Suppose you wanted to find the median of an array. This can be done by sorting the array and getting the middle element. We know that if the array is of even length then we need to get the average of the two middle elements, and if it’s odd then we simply get the single middle element as our median. The time complexity of this solution would be O(n log n) to sort the array, and O(1) to get the median. So clearly getting the median item can be done in constant time if the sorted property is maintained. However, suppose instead of being given the entire array, we are given a stream of numbers as our input where we are given one number at a time, and at any point we have to return the median of the numbers we have collected so far.</p>

To solve this the naive approach would be to maintain a sorted array, where every time we receive a value we scan the entire array to figure out where it’s supposed to be inserted in sorted order, and then shift our elements to make place for that item. Now each time we insert an element we can maintain the sorted property which takes O(n) time, but still finding the median can be done in O(1) time. This isn’t a terrible solution however, we can do better and reduce the time complexity of our insert operation to O(logn) while still maintaining a find median operation of O(1) time. We can do this by using two heaps.

<p>The idea here is to maintain a small heap, and a large heap to split the stream of numbers in an even fashion that makes it easy for us to get the median. We will store one half of the numbers encountered so far in a maxHeap to store our smaller values, and use a minHeap to store the other half of the numbers as our larger values. This might seem counter intuitive, however it makes sense if we think of this approach as simulating getting the median from a sorted array. We know that the median is the middle of the sorted array, and the small values are represented by the numbers to the left of the median, so we store those in a heap, however to compute the median we only care about the numbers directly beside the median, so by storing those smaller numbers to the left in a maxHeap we can get the number directly to the left of the median by simply getting the top element of the maxHeap. In this same manner by storing the numbers to the right of the median, which are the larger numbers, in a minHeap we can immediately get the number directly to the right of the median by calling top() on the maxHeap. We also know that inserting a single element into a heap takes O(log n) time since the element needs to percolate down.</p>

So now as we receive our stream of input numbers we just need to organize it into these two heaps in an even fashion and we can compute our median in O(1) time while having insert operations run in O(logn) time. How do we make sure that our small heap and large heap actually divide our input stream in such a fashion. Suppose to keep things simple we immediately start off by inserting new elements in the small heap, then from there we can go about redistribution. There are some cases that we will need to handle.

<ul>
<li>Both heaps are empty. At the start both heaps are empty so we can arbitrarily choose the small heap (maxHeap) to store our first input stream value, since it doesn’t matter. This case we won’t run into as we always initially insert into the small heap so at least one heap won't be empty.</li>
<li>If the top element of the small heap is larger than the top element of the large heap, after inserting our new element, then we need to redistribute by moving the top from the small heap into the large heap. It’s after this step that we check if we need to redistribute based on heap size.</li>
<li>If both heaps are of equal size don’t do anything since that means that we have gotten an even number of input values so far, and computing the median is as simple as getting the average between the top element from the maxHeap (small) and the top element from the minHeap (large).</li>
<li>If the two heaps differ in size by 1, that means that we have gotten an odd number of input values so far, and our median value would be located at the top of the larger heap. So even in this case no redistribution is required.</li>
<li>If the two heaps differ in size by more than one, then we need to re-distribute an element from the heap with more elements to the heap with less. This can be done by simply popping from the heap with more elements and inserting it into the heap with less elements.</li>
</ul>

<p>So if we were to arbitrarily choose a heap, suppose the small heap (maxHeap), and always immediately insert our new stream value into that heap, then we can run through the logical steps of the cases listed above to redistribute if necessary and maintain our sorted order.</p>

~~~cpp
class MedianFinder{
private:
    priority_queue<int> small; // maxHeap
    priority_queue<int, vector<int>, greater<>> large; // minHeap
public:
    MedianFinder(){
        small = {};
        large = {};
    }

    void addNum(int value){
        // initially insert in small
        small.push(value);
        // redistribute based on heap top value
        if(!large.empty() && small.top() > large.top()){
            large.push(small.top());
            small.pop();
        }
        // redistribute based on heap size
        int n = small.size();
        int m = large.size();
        if(abs(n-m)>1){
            if(n > m){ // move to large
                large.push(small.top());
                small.pop();
            } else { // move to small
                small.push(large.top());
                large.pop();
            }
        }
    }

    double getMedian(){
        int n = small.size();
        int m = large.size();
        if (!n && !m) throw underflow_error("No observations");
        if(n==m) // even
            return (double(small.top())+large.top())/2;
        else // odd
            return (n > m) ? small.top() : large.top();
    }
};
~~~

<details class="recall"><summary><small>Quick check</small>Where is the median after inserting 5, 1, 9, 2?</summary><p>The two boundary values are 2 and 5. Their average is 3.5.</p></details>

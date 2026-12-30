Algo Fundamentals — A queue from two pointers
Linked lists
Build FIFO operations and handle the moment the last node leaves.

<p>This is another important data structure similar to stacks, except queues follow a FIFO order (First in, First out), whereas stacks are LIFO. There are two key operations in a Queue:</p>

<figure class="note"><img src="/figures/11.webp" alt="Enqueue at the back and dequeue at the front. Each operation touches one end." loading="lazy" decoding="async"><figcaption>Enqueue at the back and dequeue at the front. Each operation touches one end.</figcaption></figure>

<p>We can see that both operations run in O(1) time, where we can pop from the front with a dequeue operation, and push to the back with an enqueue operation.</p>

<p>While it is possible to push to the back of an array in O(1) time, removing from the front would cost us O(n) time as all the array elements would need to be shifted to maintain order. Therefore the implementation of a queue is better suited for a linked list.</p>

With a linked queue, dequeue advances the head. In the full implementation I also release the old node and clear the tail if the queue becomes empty.

~~~cpp
head = head->next;
~~~

<p><strong>then when we need to enqueue we update the tail</strong></p>

~~~cpp
tail->next = newNode;
tail = newNode;
~~~

~~~cpp
#include <stdexcept>
class ListNode{
public:
    int _val;
    ListNode* next = nullptr;
    ListNode(int val) {
        _val = val;
    }
};

class Queue {
public:
    ListNode* front = nullptr;
    ListNode* back = nullptr;
    Queue() = default;
    Queue(const Queue&) = delete;
    Queue& operator=(const Queue&) = delete;
    ~Queue() { while (front) dequeue(); }

    void enqueue(int val){
        ListNode* newNode = new ListNode(val);
        // queue empty
        if (front==nullptr) front = back = newNode;
        else { // queue non-empty
            back->next = newNode;
            back = newNode;
        }
    }

    int dequeue(){
        // queue empty
        if(front==nullptr)
            throw std::underflow_error("Queue empty, can’t dequeue");
        else { // queue non-empty
            int val = front->_val;
            auto old = front;
            front = front->next;
            delete old;
            if (!front) back = nullptr;
            return val;
        }
    }

    void print(){
        ListNode* cur = front;
        while(cur){
            std::cout << cur->_val << " ->";
            cur = cur->next;
        }
        std::cout<<std::endl;
    }
};
~~~

<details class="recall"><summary><small>Quick check</small>What does an empty queue look like?</summary><p>Both front and back are null. Leaving the old tail in place risks a dangling pointer.</p></details>

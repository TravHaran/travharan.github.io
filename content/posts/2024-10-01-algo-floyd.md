Algo Fundamentals — Fast and slow pointers
Linked lists
Use Floyd’s tortoise and hare to find a midpoint, detect a cycle and locate its entry.

## Find Middle Element

<p><strong>Suppose you were given the following problem</strong></p>

<p>Given a linked list, find the middle element.</p>

<p>The easiest way to do this would be to count the length of the linked list, then find the midway point and start at the beginning again and traverse there. So this would be an O(n) algorithm.</p>

<p>Floyd’s algorithm also solves this problem in linear time except we don’t need to traverse from the beginning again, so there is a constant improvement in time complexity. The idea here is to initialize a fast and a slow pointer at the head of the linked list. At each iteration we move the fast pointer two spots, and move the slow pointer by one spot. We would continue this process until the fast pointer reaches the end of the list (i.e. the fast pointer is equal to the tail or null).</p>

<figure class="note"><img src="/figures/12.webp" alt="With five nodes, the fast pointer reaches the tail as the slow pointer reaches node 3." loading="lazy" decoding="async"><figcaption>With five nodes, the fast pointer reaches the tail as the slow pointer reaches node 3.</figcaption></figure>

<p>We can see above that by the time the Fast pointer has reached the end, the Slow pointer has reached the midpoint. So this works perfectly when the linked list has odd length and there is a middle element, but what happens for an even length list. Suppose we remove the last element of the list above, which leaves us with a list of length 4. We see in this case we have two possible middle elements (2 and 3), for now let’s set the middle element to be the rightmost of the two elements.</p>

<figure class="note"><img src="/figures/13.webp" alt="Starting both pointers at the head gives the second middle node for an even length." loading="lazy" decoding="async"><figcaption>Starting both pointers at the head gives the second middle node for an even length.</figcaption></figure>

The usual loop picks the second middle node. To get the first, start the fast pointer one step ahead when the list is nonempty.

<figure class="note"><img src="/figures/14.webp" alt="Starting fast one node ahead gives the first middle node instead." loading="lazy" decoding="async"><figcaption>Starting fast one node ahead gives the first middle node instead.</figcaption></figure>

<p>Now we can see it only takes two iterations to reach the end, so as a result the slow pointer lands at 2 as expected.</p>

<p>The implementation of Floyd’s Tortoise &amp; Hare Algorithm to find the middle of a linked list is shown below:</p>

~~~cpp
class ListNode {
public:
    int _val;
    ListNode* next;
    ListNode(int val) {_val = val; next = nullptr; }
};

// Time: O(n), Space: O(1)
ListNode* middleOfList(ListNode* head){
    ListNode* slow = head, *fast = head;
    while(fast && fast->next){
        slow = slow->next;
        fast = fast->next->next;
    }
    return slow;
}
~~~

## Cycle Detection

<p>What would happen if we ran Floyd's algorithm on a linked list with a cycle? We would never reach the end and as a result the while loop from the above code wouldn’t break. However we can still use fast and slow pointers to detect if a cycle occurs. So consider the following problem:</p>

<p>Determine if a linked list has a cycle.</p>

<p>The idea here is that if a cycle exists, we will eventually see the same node twice. This can be done with a hash set where we keep track of the elements we encounter as we traverse through the linked list, and check if we find a duplicate, which in that case indicates we have a cycle. However, while this is an O(n) time algorithm, this still requires O(n) memory to keep track of the elements. We can solve this problem in linear time with constant memory using fast and slow pointers.</p>

<p>The idea here is that if the fast and slow pointers intersect that means we have a cycle:</p>

<figure class="note"><img src="/figures/15.webp" alt="Inside the cycle the distance between the two pointers changes by one link per step." loading="lazy" decoding="async"><figcaption>Inside the cycle the distance between the two pointers changes by one link per step.</figcaption></figure>

<p>We can see that from the above image that the fast and slow pointers intersect at element 5. Why does this algorithm work?</p>

<p>This because we know that our fast pointer should always be ahead of our slow pointer, since it moves twice as fast, however the only way the slow pointer would be able to meet the fast pointer would be if there was a loop, which caused the fast pointer to lap the slow pointer. The fact that the fast pointer is going twice as fast also means that if there is a loop it is guaranteed that the fast and slow pointer will intersect. This is because for every jump that the slow pointer makes in a loop, the fast pointer moves two spots, therefore the distance between them decreases by 1, and this can be observed in the image above.</p>

<p>We see that when the distance between them is zero is when we get the intersection between the fast and slow pointer.</p>

<p>Additionally it is guaranteed that if there is a cycle, this intersection will happen in O(n) time, this is because the slow pointer won’t have to traverse longer than the length of the cycle for the intersection to occur. If a list has a cycle the Fast pointer will have to go through the length of the list twice to lap the slow pointer, which still leads to an overall time complexity of O(n).</p>

<p>To reiterate, The fast pointer is guaranteed to catch up with the slow pointer within fewer steps than the total cycle length because, once they are both inside the cycle, the fast pointer closes the gap by 1 step per iteration. This difference in speed ensures that they meet before the slow pointer has traveled a full cycle.</p>

<p>This is known as Floyd’s cycle detection algorithm and can be implemented as shown below:</p>

~~~cpp
// Time: O(n), Space: O(1)
bool hasCycle(ListNode* head){
    ListNode* slow = head, *fast = head;
    while(fast && fast->next){
        slow = slow->next;
        fast = fast->next->next;
        if(slow==fast) return true;
    }
    return false;
}
~~~

## Cycle Head

<p><strong>Now suppose we’re given a similar problem</strong></p>

<p>Determine if a linked list has a cycle, and if so return it’s head.</p>

<p>This problem can also be solved with a fast and slow pointer.</p>

<figure class="note"><img src="/figures/16.webp" alt="The pointers meet at node 5. A fresh pointer starts at node 1." loading="lazy" decoding="async"><figcaption>The pointers meet at node 5. A fresh pointer starts at node 1.</figcaption></figure>

<p>Looking at our previous example for cycle detection, we know that the fast and slow pointers don’t necessarily intersect at the head of the cycle which is element 2. So in order to find the head of the cycle, we initialize a second slow pointer at the actual head of the linked list, and increment both the original slow pointer from its cycle detection point and the second slow pointer until they intersect. This point of intersection is guaranteed to be the head of the linked list cycle. Why is this the case?</p>

<p>Let’s prove it mathematically…</p>

<figure class="note"><img src="/figures/17.webp" alt="The distance to the entry is a, the remaining arc is b and a full lap has length c." loading="lazy" decoding="async"><figcaption>The distance to the entry is a, the remaining arc is b and a full lap has length c.</figcaption></figure>

<p>Let’s first establish what we know.</p>

<p>Our fast pointer travels twice as fast as our slow pointer. So let S represent the distance traveled by our slow pointer and F represent the distance traveled by our fast pointer.</p>

Let a be the distance from the head to the cycle entry, b the forward distance from the meeting point back to the entry and c the cycle length. The slow pointer travels S links, the fast pointer travels F = 2S.

When they meet, they are at the same position on the cycle. Their distances differ by some whole number of laps, so F − S = kc. The fast pointer might have made many laps before the slow pointer even entered.

Substitute F = 2S. Then S = kc. Starting from the head, the slow pointer used a links to enter the cycle. Its offset from the entry is therefore S − a, taken modulo c.

Walk another a links from that meeting point. The offset becomes S, a multiple of c, so we reach the entry. In the drawing a = b. In general a and b can differ by whole laps.

Now put a second slow pointer at the head. Advance both by one link per step. After a steps they meet at the cycle entry, exactly where the second pointer first enters the loop.

~~~cpp
ListNode* cycleStart(ListNode* head){
    ListNode* slow = head, *fast = head;
    while(fast && fast->next){
        slow = slow->next;
        fast = fast->next->next;
        if(slow == fast) break;
    }
    // check if we reached end of list (i.e. no cycle)
    if(!fast || !fast->next) return nullptr;
    // find head of cycle
    ListNode* slow2 = head;
    while(slow2 != slow){
        slow = slow->next;
        slow2 = slow2->next;
    }
    return slow;
}
~~~

<details class="recall"><summary><small>Quick check</small>What happens in a list with a one-node loop?</summary><p>Both pointers meet on the first move once they are in the loop. Resetting one to the head still finds the entry.</p></details>

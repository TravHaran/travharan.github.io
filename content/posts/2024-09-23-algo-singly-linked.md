Algo Fundamentals — Following a singly linked list
Linked lists
Compare addresses in RAM, walk a chain and splice a node into place.

<p>A linked list is a linear data structure where elements (called nodes) are connected by pointers. Each node contains data and a reference (or pointer) to the next node in the sequence. Linked lists allow for efficient insertions and deletions without reallocating or reorganizing the entire structure, unlike arrays.</p>

<figure class="note"><img src="/figures/8.webp" alt="The arrows connect list nodes in logical order even when their addresses are far apart." loading="lazy" decoding="async"><figcaption>The arrows connect list nodes in logical order even when their addresses are far apart.</figcaption></figure>

<p>As shown in the image above, unlike in arrays, when a linked list is created, the structure isn’t necessarily maintained as a contiguous block in memory (notice how Node 3 is addressed before Node 2). Instead the structure of the list is maintained with pointers to the next element in the list. Also note how the last element of the list points to null, this element is called the Tail (Node 3). The beginning of the list (Node 1) is called the Head.</p>

## Singly Linked Lists

<ul>
<li><strong>Data</strong> · stores the value.</li>
<li><strong>Next</strong> · a pointer to the next node.</li>
</ul>

<p>Operations like traversal only go forward, as nodes only point to the next one.</p>

<p><strong>Example node structure</strong></p>

~~~cpp
struct Node {
    int data;
    Node* next;
};
~~~

<p>Iterating forwards through all elements in a linked list can be done by starting with the head node, and moving to the next pointer until we reach null. This is shown below:</p>

~~~cpp
Node* cur = head;
while(cur!=nullptr){
    cur = cur->next;
}
~~~

<p>So we can see that iterating through all elements of the linked list takes O(n) time.</p>

if we wanted to append a new node to the list we could simply set the tail node’s next pointer to the new node and update the new node to be the tail. This is shown below.

~~~cpp
Node* newNode = new Node{4, nullptr};
tail->next = newNode;
tail = newNode;
~~~

To delete the second node, keep its address long enough to free it. Then link the first node directly to the third.

~~~cpp
// The first two nodes exist and the list owns them.
Node* second = head->next;
head->next = second->next;
delete second;
~~~

<p>This can be done in an O(1) operation since we know that the Head node points to Node1 so in order to delete Node2 we just need Node1’s next pointer to be set to Node3. However if we did not know where the node to be deleted is, then we would need to iterate through the linked list to find it and delete it which could take O(n) time.</p>

<details class="recall"><summary><small>Quick check</small>Is deleting the last node constant time with a tail pointer?</summary><p>Usually no. I still need its predecessor to become the new tail.</p></details>

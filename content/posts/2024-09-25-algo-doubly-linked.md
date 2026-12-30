Algo Fundamentals — Links in both directions
Linked lists
Trace the four pointers involved in inserting and removing a node.

<p><strong>Each node has three parts</strong></p>

<ul>
<li><strong>Data</strong> · stores the value.</li>
<li><strong>Next</strong> · a pointer to the next node.</li>
<li><strong>Prev</strong> · a pointer to the previous node.</li>
</ul>

<p>Supports both forward and backward traversal, allowing more flexibility but with higher memory overhead due to extra pointers. In other words, singly linked lists use less memory but offer unidirectional traversal, while doubly linked lists use more memory to allow bidirectional traversal.</p>

<p><strong>Example node structure</strong></p>

~~~cpp
struct Node {
    int data;
    Node* next;
    Node* prev;
};
~~~

<p>if we wanted to add a new node to the end of the list we would need to make sure that we assign the prev and next pointers correctly as shown in the image below:</p>

<figure class="note"><img src="/figures/9.webp" alt="Appending node 4 requires setting both its backward link and the old tail’s forward link." loading="lazy" decoding="async"><figcaption>Appending node 4 requires setting both its backward link and the old tail’s forward link.</figcaption></figure>

<p><strong>the code for this is shown below</strong></p>

~~~cpp
tail->next = Node4;
Node4->prev = tail;
tail = tail->next;
~~~

<p>removing a node is much easier in a doubly linked list since we already have access to the previous node, whereas in a singly linked list we’d need to traverse the list to find the previous node to remove the current node. This can be implemented below:</p>

<p>* the node we want to delete is curNode *</p>

~~~cpp
// Remove an interior node owned by this list.
Node* PrevNode = curNode->prev;
PrevNode->next = curNode->next;
curNode->next->prev = PrevNode;
delete curNode;
~~~

The table assumes we already hold the link needed to change the list.

<figure class="note"><img src="/figures/10.webp" alt="Array indexing wins on access. A known list position saves shifts during insertion." loading="lazy" decoding="async"><figcaption>Array indexing wins on access. A known list position saves shifts during insertion.</figcaption></figure>

An array gives O(1) access by index. Walking to the same position in a linked list takes O(n) in the worst case. Once I have a pointer to an interior node, I can splice it out of a doubly linked list in O(1).

<details class="recall"><summary><small>Quick check</small>Which links change when removing B from A ⇄ B ⇄ C?</summary><p>A.next points to C and C.prev points to A. Update the head or tail separately at a boundary.</p></details>

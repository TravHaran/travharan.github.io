Algo Fundamentals — Stacks and the cost of undo
Arrays
Build a stack on a vector and compare it with a chain of nodes.

<p>A stack is a linear data structure that follows the Last In, First Out (LIFO) principle. This means the last element added to the stack is the first one to be removed. You can think of a stack like a stack of plates—each new plate is placed on top, and when you need one, you take the top plate first.</p>

## Basic Operations

<p>Stacks support a limited set of operations, which makes them both simple and useful in many algorithms:</p>

<ul>
<li><strong>Push</strong> · Add an element to the top of the stack. This operation has a time complexity of O(1) because it simply involves adding the element to the end of the data structure.</li>
<li><strong>Pop</strong> · Remove the top element from the stack. Like push, popping an element is an O(1) operation since it only involves removing the most recent element.</li>
<li><strong>Peek (Top)</strong> · Retrieve the value of the top element without removing it. This also takes O(1) time, as it just accesses the last added element.</li>
<li><strong>IsEmpty</strong> · Check whether the stack is empty. This is an O(1) operation since it just checks whether the internal data structure contains any elements.</li>
</ul>

<div class="data-table" tabindex="0"><table><tr><th>Stack operation</th><th>Cost</th></tr><tr><td>Push</td><td>Amortized O(1) on a vector</td></tr><tr><td>Pop, top, empty</td><td>O(1)</td></tr></table></div>

## Stack Implementations

<p>Stacks can be implemented using either arrays or linked lists, each with its own trade-offs:</p>

<ul>
<li><strong>Array-based stack</strong> · This uses a fixed-size array, where pushing an element past the array’s limit requires resizing the array. This resizing is an O(n) operation, but it happens infrequently, making the amortized time complexity for push O(1).</li>
<li><strong>Linked list-based stack</strong> · In a linked list stack, each element points to the next, and there is no need to worry about resizing. Every push and pop is O(1) since it only involves manipulating a few pointers. However, linked lists consume more memory because of the extra storage required for pointers.</li>
</ul>

~~~cpp
// Implementing a stack is trivial using a dynamic array
class Stack {
public:
    vector<int> stack_;
    Stack() {};

    void push(int n) {
        stack_.push_back(n);
    }

    int pop() {
        if (stack_.empty()) throw underflow_error("Empty stack");
        int res = stack_[stack_.size() - 1];
        stack_.pop_back();
        return res;
    }
};
~~~

## Use Cases of Stacks

<p>Stacks are used in many practical scenarios where a LIFO structure is beneficial:</p>

<ul>
<li><strong>Undo Mechanism</strong> · In applications like text editors, the undo functionality is often implemented using a stack, where the most recent action is reversed first.</li>
<li><strong>Expression Evaluation</strong> · Stacks are heavily used in compilers and interpreters for evaluating expressions (e.g., infix, postfix notation).</li>
<li><strong>Function Call Stack</strong> · The stack also plays a key role in handling function calls in programming languages. When a function is called, its local variables and state are pushed onto the call stack, and when the function returns, its state is popped off the stack.</li>
</ul>

## Limitations

<p>One limitation of a stack is that it only allows access to the top element. If you need to access an element further down, you'd have to pop elements off one by one, making such access inefficient.</p>

<details class="recall"><summary><small>Quick check</small>When can a single push take linear time?</summary><p>When a full vector grows, it may need to move every element. Geometric growth keeps the amortized cost constant.</p></details>

Algo Fundamentals — Five shapes of recursion
Recursion
Compare linear, tail, binary, multiple and indirect calls using the work left in each frame.

<p>There are various types of recursion, each type serves a specific computational paradigm. The following is a high-level view of recursion types:</p>

<figure class="note"><img src="/figures/22.webp" alt="Direct recursion can make one, two or many calls. Indirect recursion passes through another function." loading="lazy" decoding="async"><figcaption>Direct recursion can make one, two or many calls. Indirect recursion passes through another function.</figcaption></figure>

## Linear Recursion

<p>Linear recursion refers to when a function makes a single recursive call to itself. It is also known as single recursion. The simplest example of linear recursion can be a function that recursively prints from 1 to n.</p>

~~~cpp
void printNumbers(int n){
    if(n>0){
        printNumbers(n-1);
        cout<<n<<endl;
    }
}
~~~

<p><strong>Here are some problems that can be solved with linear recursion</strong></p>

<ul>
<li><strong>Factorial computation</strong> · Compute the factorial of a number n by multiplying n with the factorial of n-1.</li>
<li><strong>Array summation</strong> · Find the sum of elements in an array by recursively adding the current element with the sum of remaining elements.</li>
<li><strong>String reversal</strong> · Reverse a string by concatenating the last character with the result of reversing the rest of the string.</li>
<li><strong>Linked list traversal</strong> · Traverse a linked list by visiting the current node and recursively visiting the rest of the list.</li>
<li><strong>Checking palindrome</strong> · Check whether a string is a palindrome by comparing the first and last characters and then recursively checking the remaining substring.</li>
<li><strong>Finding maximum in an array</strong> · Find the maximum element in an array by comparing the current element with the maximum of the remaining elements.</li>
</ul>

## Tail Recursion

<p>tail recursion is a subtype of linear recursion where the recursive call is the last operation in the function. In other words, a function with tail recursion has an empty epilogue. An example is shown below:</p>

~~~cpp
void printNumbersTail(int n){
    if(n>0){
        cout<<n<<endl;
        printNumbersTail(n-1);
    }
}
~~~

<p>Here, printNumbersTail is a tail recursive function. After the print operation, it directly calls itself.</p>

A compiler can sometimes reuse the current frame for a tail call. C++ gives no general guarantee. For a depth that could exhaust the stack, write the loop explicitly.

## Binary Recursion

<p>A function exhibits binary recursion when it makes two recursive calls to itself. It is as if the function splits into two at each level, thus the name “binary” recursion.</p>

<p>For example, the following image shows a recursion tree for a binary recursive function assuming that the n is the size for the problem. Additionally, it further assumes that each recursive call divides the n by half.</p>

<figure class="note"><img src="/figures/23.webp" alt="A binary call tree splits a size-n problem into two half-size problems at each level." loading="lazy" decoding="async"><figcaption>A binary call tree splits a size-n problem into two half-size problems at each level.</figcaption></figure>

<p>The above illustration is an ideal case for binary recursion. However, there can be cases where each recursive call, depending on the base case, can reduce/ increase the problem size in any manner. For example, let's have a look at the following fibonacci() recursive function:</p>

~~~cpp
int fibonacci(int n){
    if( n <= 1)
        return n;
    else
        return fibonacci(n-1) + fibonacci(n-2);
}
~~~

Fibonacci makes two calls for every input greater than 1. Unlike the equal split in the sketch, these children have sizes n − 1 and n − 2. Many calls repeat identical work.

<p>Many classical problems naturally map to this type of recursion. Some of the prominent ones are as follows:</p>

<ul>
<li><strong>Merge Sort</strong> · Divide an array into two halves, sort each half independently, and merge them back together.</li>
<li><strong>Quick Sort</strong> · Partition an array around a pivot, then sort both partitions independently.</li>
<li>Binary Tree Traversals (In-Order, Pre-Order, Post-Order): Each node requires visiting the left and right children independently.</li>
<li><strong>Height of Binary Tree</strong> · Determine the height of a binary tree by finding the maximum height of the left and right subtrees.</li>
<li><strong>Maximal Subarray Sum</strong> · Divide the array into two equal halves, and find the maximum sum in each half, then merge the results considering the case when the maximal sum subarray crosses the middle of the array</li>
<li><strong>Karatsuba Algorithm for Fast Multiplication</strong> · Split the digits of the numbers into two halves, and perform multiplications on the halves.</li>
</ul>

## Multiple Recursion

<p>Also known as “multi-way recursion”, it is a technique where a function makes more than two recursive calls. This tactic typically applies to more complex problems that need to be broken down into a larger number of simpler, similar problems.</p>

<p>A classic problem that naturally lends itself to multiple recursion is traversing a ternary (3-child) tree. A ternary tree is a type of multiway tree where each node can have up to three children: left, middle, and right. To traverse this tree (say, in a pre-order fashion), you’d visit the root node first, then recursively traverse the left subtree, the middle subtree, and the right subtree.</p>

<p><strong>Here is the implementation of the approach described above</strong></p>

~~~cpp
struct Node { int val; Node *left, *middle, *right; };
void traverse(Node* node){
    if(node){
        cout<<node->val<<endl; // visit node
        traverse(node->left); // go left
        traverse(node->middle); // go middle
        traverse(node->right); // go right
    }
}
~~~

<p>Here, the recursive traverse() function is called three times, once for each subtree. The recursion occurs multiple times within the same function context, which is why it’s an example of multiple recursion.</p>

<p>Multiple recursion often leads to elegant solutions for complex problems, but it can also result in high computational costs due to overlapping subproblems. This trait motivated the creation of Dynamic Programming, which optimizes recursion by storing and reusing the results of subproblems.</p>

<p>Here are a few examples that naturally require a solution following the multiple recursion type:</p>

<ul>
<li><strong>Fractal Tree</strong> · Drawing a tree with multiple branches leads to multiple recursive calls - one for each branch.</li>
<li><strong>Trémaux's algorithm</strong> · Trémaux's algorithm leverages up to four recursive calls to explore all possible directions (North, South, East, West) from each cell in a maze, marking a successful path, and backtracking when a dead-end is encountered.</li>
<li><strong>Flood Fill algorithm</strong> · Given a screen, a point on the screen and a color, the Flood Fill algorithm colors the selected pixel and all adjacent (vertically and horizontally) pixels of the original color with the new color. It employs up to four recursive calls to fill a pixel and its adjacent pixels on a screen with a new color, replicating the fill tool in graphics editors.</li>
</ul>

## Indirect/Functional/Multi-level Recursion

<p>Indirect recursion, also known as multi-level or functional recursion, occurs when a function is called not directly by itself but by another function that it calls, resulting in a cycle of function calls.</p>

<div class="data-table" tabindex="0"><table><tr><th>Call</th><th>Next frame</th></tr><tr><td>A(3)</td><td>B(2)</td></tr><tr><td>B(2)</td><td>C(1)</td></tr><tr><td>C(1)</td><td>A(0)</td></tr><tr><td>A(0)</td><td>Stop and unwind</td></tr></table></div>

<p>Consider an analogy of two friends, Alice and Bob, playing a game where Alice initiates a game move, then Bob makes his move in response, then Alice responds to that, and so on, until the game ends. The game moves of Alice and Bob can be thought of as functions Alice() and Bob() that indirectly call each other until a termination condition is met.</p>

<p><strong>To summarize all the recursion types refer to the table below</strong></p>

<div class="data-table" tabindex="0"><table><tr><th>Type</th><th>Calls</th><th>Key Feature</th><th>Pros</th><th>Cons</th></tr><tr><td>linear</td><td>single</td><td>one branch</td><td>least computational, low memory usage</td><td>limited to linear problems</td></tr><tr><td>tail</td><td>single</td><td>last action</td><td>can easily be translated to iterative approach</td><td>less intuitive than other forms of recursion</td></tr><tr><td>binary</td><td>two</td><td>split in half</td><td>suits problems that naturally partition into halves</td><td>potential for excessive recursive calls, can be memory intensive</td></tr><tr><td>multiple</td><td>multiple</td><td>complex splits</td><td>can solve complex problems</td><td>high time complexity, hard to manage</td></tr><tr><td>multi-level</td><td>multiple (via different functions)</td><td>cross-function calling</td><td>can solve complex multi-functional problems</td><td>increased complexity, hard to debug</td></tr></table></div>

<details class="recall"><summary><small>Quick check</small>Is every linear recursion tail recursive?</summary><p>No. In n × factorial(n − 1), multiplication still waits for the result.</p></details>

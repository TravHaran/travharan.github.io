Algo Fundamentals — Reading a recursion tree and a call stack
Recursion
Move a print statement across a recursive call and trace the change frame by frame.

<p>A recursion tree is a useful way to visualize the flow of a recursive function. Let’s consider the following function which prints numbers from 0 to n in increasing order.</p>

~~~cpp
void printNumbers(int n){
    if(n < 0) return;
    printNumbers(n-1);
    cout<<n<<endl;
}
~~~

<p>let’s visualize the recursion tree if we call the function printNumbers(3):</p>

<figure class="note"><img src="/figures/18.webp" alt="Each nested frame has an entry, a recursive call and a return." loading="lazy" decoding="async"><figcaption>Each nested frame has an entry, a recursive call and a return.</figcaption></figure>

<p>Note that in the diagram above, the first call to the recursive function is represented as the root. Each node represents a separate instance of the same function, but called with a different argument.</p>

<p>The execution control branches to the bottom of the tree until it encounters a leaf node. After that, a bottom up phase executes epilogues which print the n’s value at the particular call.</p>

<p><strong>Another simple way to represent the same recursive tree is shown below</strong></p>

<figure class="note"><img src="/figures/19.webp" alt="Printing on return produces 1, 2, 3." loading="lazy" decoding="async"><figcaption>Printing on return produces 1, 2, 3.</figcaption></figure>

<p>By looking at the diagram above it is clear that our final console output will be: 0 1 2 3</p>

<p>Now suppose that instead of printing n in the epilogue, we printed it in the prologue by modifying our function as shown below:</p>

~~~cpp
void printNumbers(int n){
    if(n < 0) return;
    cout<<n<<endl;
    printNumbers(n-1);
}
~~~

<p><strong>The recursive tree for this function would look as follows</strong></p>

<figure class="note"><img src="/figures/20.webp" alt="Printing before the recursive call produces 3, 2, 1." loading="lazy" decoding="async"><figcaption>Printing before the recursive call produces 3, 2, 1.</figcaption></figure>

<p>By looking at the diagram above it is clear that our final console output will be: 3 2 1 0</p>

<p>So this function prints numbers from 0 to n in decreasing order.</p>

## Call Stack Representation

<p>The tree representation is easy to understand, but its abstraction is a bit far from what a recursive program does in memory while executing in the computer memory. Call stack representation is one step closer to the actual handling of the recursive calls management done by the program’s call stack.</p>

<p>As we know, a call stack is a stack-based data structure used by each executing program. It stores information to handle the execution flow smoothly. Whenever the program invokes a function or sub-routine, it pushes a new stack frame over the top.</p>

<p>Here, a stack frame contains the execution context (e.g., parameters, arguments, autos, etc.) of the currently executing function/subroutine and the address to return when it terminates. When a function completes its execution, it causes its stack frame to get popped off the stack.</p>

<p>Let’s assume a variation of the recursive function to print numbers from 0 to n.</p>

~~~cpp
void printNumbers(int n){
    if(n > 0) printNumbers(n-1);
    cout<<n<<endl;
}
~~~

<p>To visualize the execution of the printNumbers, imagine a physical stack of books. As we add books (representing function calls), the stack grows. When we remove books )representing completed function calls), the stack shrinks. Here is how the printNumbers(3) call is represented using a call stack:</p>

<ul>
<li>Initially, printNumbers(3) is called. The state of the function, including the value 3, is stored in the first frame, and placed onto the call stack.</li>
<li>The function calls itself with n-1, which results in printNumbers(2). This new state is stored in another frame and placed on top of the previous frame in the stack.</li>
<li>This process continues until we reach printNumbers(0). This state is added to the top of the stack, and because n is no longer greater than 0, we don’t make any further recursive calls.</li>
</ul>

<p><strong>The calls stack now looks like this</strong></p>

<figure class="note"><img src="/figures/21.webp" alt="A stack frame remembers which instruction to execute when the child call finishes." loading="lazy" decoding="async"><figcaption>A stack frame remembers which instruction to execute when the child call finishes.</figcaption></figure>

<p>Once the recursion stops at the base case, the execution control starts executing the epilogue of the recursive function printNumbers(). The above image represents the execution flow with numbered green circles.</p>

<ul>
<li>The top of the stack is a call for the base case printNumbers(0). Thereby, it prints 0 and gets removed from the stack.</li>
<li>We go back to calls for printNumbers(1), execute print(1), and remove it from the stack.</li>
<li>We repeat this process, executing print(2) and print(3) for their respective frames and removing them.</li>
</ul>

Finally our stack gets emptied leaving 0 1 2 3 on the output console. The execution control returns to the main driver code for further progress with the program.

<details class="recall"><summary><small>Quick check</small>Why does a print after the call reverse the order?</summary><p>The deepest frame completes first. Each caller resumes at its own pending print.</p></details>

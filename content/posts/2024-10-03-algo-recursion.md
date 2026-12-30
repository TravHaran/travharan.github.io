Algo Fundamentals — A base case is only the beginning
Recursion
Use factorial to separate a missing stopping condition from excessive recursion depth.

<p>Recursion is a programming technique where a function calls itself in order to solve smaller instances of the same problem. It’s a way of breaking down a complex problem into simpler, more manageable sub-problems, with each recursive call solving a smaller part of the problem.</p>

<p><strong>A recursive function typically has two key components</strong></p>

<ul>
<li><strong>Base Case</strong> · This is the condition that stops the recursion, preventing it from going on infinitely. The base case defines the simplest version of the problem that can be solved directly.</li>
<li><strong>Recursive Case</strong> · This is where the function calls itself with a slightly smaller or simpler version of the problem, gradually moving towards the base case.</li>
<li><strong>Function prologue and epilogue</strong> · the prologue consists of the operations we perform before issuing a new recursive call, and the epilogue includes the operations we perform after the recursive calls</li>
</ul>

## Factorial

<p>Let’s explore the concept of recursion by taking a look at a classic recursive problem:</p>

<p>Given an integer n, compute its factorial denoted as n!, which is the product of all positive integers up to n.</p>

<p>This can be solved recursively by establishing our base case which is that 0! = 1. From there we can apply a recursive formula: n! = n* (n-1)!</p>

<p><strong>Implementing this recursive function can be done as shown below</strong></p>

~~~cpp
int factorial(int n){
    if(n==0) return 1; // base case
    return n*factorial(n-1); // recursive case
}
~~~

## Infinite recursion

This deliberately broken example never reaches the base case on positive input. Trace it on paper.

~~~cpp
// Intentional bug. Trace this on paper only.
void decrementToZero(int n){
    cout<<n<<endl;
    if(n > 0)
        decrementToZero(n);
}
~~~

**Repair it on paper.** For a positive input, which value does the second frame receive?

<p>The above function will infinitely call itself as the recursive case never makes any progress towards the base case. This can be fixed by changing the recursive call to decrementToZero(n-1)</p>

<p>This leads to an exception known as Stack Overflow</p>

## Excessive recursion

<p>In the context of recursion, a call stack is a mechanism that keeps track of function calls in a program. It’s an important part of recursion because it helps keep track of where the program should return after a function call is completed.</p>

<p>When a function calls itself, each call to the function is added to the call stack. This includes the values of any parameters and variables. The program uses the call stack to keep track of these function calls.</p>

<p>Then when a base case is reached (which is the condition that stops the recursion), the program starts to unwind the stack. In other words it starts to take function calls off the stack and finishes them off one by one, using the variables and parameter values that were stored. This process continues until the stack is empty, which means all the function calls have been completed.</p>

<p>Since each function call adds a stack frame over the call stack, naively underestimating the recursion depth can lead to excessive load on the call stack. This can lead to the stack-overflow exception.</p>

<details class="recall"><summary><small>Quick check</small>Can a terminating function still overflow the stack?</summary><p>Yes. A million pending calls may exhaust the stack before reaching the base case.</p></details>

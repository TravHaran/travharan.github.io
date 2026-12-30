Algo Fundamentals — From Fibonacci to dynamic programming
Dynamic programming
Identify repeated calls, cache them and reduce the final table to two numbers.

<p>Dynamic programming (DP) is a technique used to solve complex problems by breaking them down into simpler subproblems and solving each subproblem only once, saving the results for future use. This prevents redundant computations, making it an efficient way to tackle problems that have overlapping subproblems and optimal substructure.</p>

<p><strong>Here are the key concepts</strong></p>

<ul>
<li><strong>Optimal Substructure</strong> · A problem has optimal substructure if its solution can be composed of optimal solutions to its subproblems. For example, in the shortest path problem, the shortest path from A to B must include the shortest path from A to some intermediate point C.</li>
<li><strong>Overlapping Subproblems</strong> · Dynamic programming is effective when the problem can be broken down into subproblems that overlap, meaning the same subproblems are solved multiple times. Instead of solving the same subproblem repeatedly, dynamic programming solves it once and stores the result.</li>
</ul>

<p><strong>Memoization vs. Tabulation</strong></p>

<ul>
<li>Memoization is a top-down approach where you solve the problem recursively and store the results of subproblems to avoid redundant work.</li>
<li>Tabulation is a bottom-up approach where you solve the smallest subproblems first and use their solutions to build up to the larger problem.</li>
</ul>

## 1-D Dynamic Programming

<p>A classic dynamic programming question is the fibonacci sequence problem.</p>

<p><strong>The Fibonacci sequence is defined by the following formula</strong></p>

<p>F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2).</p>

## Brute Force

<p>Suppose we want to find the nth fibonacci number, we’d use recursion to apply the formula above and go down the decision tree. Let's consider the example where we wan’t to find the 5th fibonacci number:</p>

<figure class="note"><img src="/figures/101.webp" alt="Expanding F(5) repeats the same smaller Fibonacci calls." loading="lazy" decoding="async"><figcaption>Expanding F(5) repeats the same smaller Fibonacci calls.</figcaption></figure>

<p><strong>The Brute force implementation for this approach would be as follows</strong></p>

~~~cpp
// Time: O(2^n), Space: O(n)
int bruteForce(int n){
    if(n <= 1) return n;
    return bruteForce(n-1) + bruteForce(n-2);
}
~~~

## Top Down with Memoization

<p>However we can see from the decision tree that there is a lot of repeated work in the decision tree shown above. We can use a technique called memoization to cache subproblems solved by our decision tree so that we don’t have to create a new branch in the decision tree to solve the same subproblem.</p>

<p>Applying memoization to our brute force solution greatly reduces our decision tree as can be seen below:</p>

<figure class="note"><img src="/figures/102.webp" alt="Cache each Fibonacci result so a second request can return immediately." loading="lazy" decoding="async"><figcaption>Cache each Fibonacci result so a second request can return immediately.</figcaption></figure>

<p><strong>This approach would look as follows</strong></p>

~~~cpp
int memoization(int n, unordered_map<int, int>& cache){
    if(n <= 1) return n;
    if(cache.count(n)) return cache[n];
    cache[n] = memoization(n-1, cache) + memoization(n-2, cache);
    return cache[n];
}

// Time: O(n), Space: O(n)
int fibonacci(int n){
    unordered_map<int, int> cache(n);
    return memoization(n, cache);
}
~~~

## Bottom Up with Tabulation

<p>There is also another approach where we don’t use recursion at all and solve it iteratively in a ‘bottom-up’ approach. The idea here is to start at the base case and work our way up to the answer consider our base case as two variable dp[0] and dp[1], we of course start by initializing them to our base case values where dp[0] = 0 &amp; dp[1] = 1. Now to get the next fibonacci number we can add those two values together and set dp[1] to this new value of 1, while setting dp[0] to the old dp[1] value. We can continue this process until we get the nth fibonacci number. This can be visualized as follows:</p>

<figure class="note"><img src="/figures/103.webp" alt="Fill the table from 0 and 1 to reach F(5) = 5." loading="lazy" decoding="async"><figcaption>Fill the table from 0 and 1 to reach F(5) = 5.</figcaption></figure>

Each Fibonacci number depends only on its two predecessors. A rolling pair gives O(n) time and O(1) auxiliary space.

~~~cpp
// Time: O(n), Space: O(1)
int fibonacci(int n){
    if(n < 2) return n;
    vector<int> dp = {0, 1};
    int i = 2;
    while(i <= n){
        int tmp = dp[0];
        dp[0] = dp[1];
        dp[1] = dp[0] + tmp;
        i++;
    }
    return dp[1];
}
~~~

<details class="recall"><summary><small>Quick check</small>Why can I discard the rest of the table?</summary><p>Each new value needs only the two directly before it. Keeping every value is useful only for later queries.</p></details>

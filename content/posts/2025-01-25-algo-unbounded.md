Algo Fundamentals — Unbounded knapsack
Dynamic programming
Change one transition to reuse an item and follow the effect through the table.

<p>The Unbounded Knapsack Problem is a variation of the classic 0/1 Knapsack Problem, where the goal is to maximize the total value of items placed in a knapsack with a fixed capacity. The key difference is that in the unbounded version, you can use an unlimited number of each item, whereas in the 0/1 knapsack, you can either include or exclude each item only once.</p>

## Problem Statement

<p><strong>You are given</strong></p>

<p><strong>A list of items, each with</strong></p>

<ul>
<li>Weight wi</li>
<li>Value vi</li>
<li>A knapsack with a capacity W.</li>
</ul>

<p>Your task is to fill the knapsack with items to maximize the total value while not exceeding the knapsack's weight capacity W. In this case, you can pick any item multiple times.</p>

## Example

<p><strong>Let's say you have the following items</strong></p>

<ul>
<li><strong>Item 1</strong> · Weight = 2, Value = 10</li>
<li><strong>Item 2</strong> · Weight = 3, Value = 20</li>
<li><strong>Item 3</strong> · Weight = 4, Value = 30</li>
</ul>

<p>And the knapsack capacity W=8.</p>

<p>In the 0/1 Knapsack, you can choose each item at most once, but in the Unbounded Knapsack, you can pick any item multiple times. For example, you could pick Item 1 four times, which would give you a total weight of 8 and a value of 40.</p>

## Brute Force

<p>Let's consider an example where we have a capacity of 8, a profit/value array of [4, 4, 7, 1], and a weight array of [5, 2, 3, 1]. Starting from the first item we can create a decision tree based on whether we continue to count it or if we are never going to count it again and skip to the next item, then we continue down the tree trying all possibilities. Afterwards we can find what the optimal path is that leads to the max profit.</p>

<figure class="note"><img src="/figures/108.webp" alt="Reusing an item leaves its index unchanged while the remaining capacity decreases." loading="lazy" decoding="async"><figcaption>Reusing an item leaves its index unchanged while the remaining capacity decreases.</figcaption></figure>

Each skip advances the item index. Each inclusion consumes at least one unit of capacity because all weights are positive. With n items and capacity c, depth is at most n + c and O(2^(n+c)) is a loose upper bound for the uncached search. The drawing uses the earlier four-item example, including a weight of 1.

~~~cpp
int dfsHelper(int i, vector<int>& profit, vector<int>& weight, int capacity){
    int n = profit.size();
    if(i == n) return 0;
    // Skip item i
    int maxProfit = dfsHelper(i+1, profit, weight, capacity);
    // Include item i
    int newCap = capacity - weight[i];
    if(newCap >= 0){
        int p = profit[i] + dfsHelper(i, profit, weight, newCap);
        // Compute max
        maxProfit = max(maxProfit, p);
    }
    return maxProfit;
}

// Time: O(2^(n+c)), Space: O(n+c)
// Where c is the capacity
int dfs(vector<int>& profit, vector<int>& weight, int capacity){
    return dfsHelper(0, profit, weight, capacity);
}
~~~

## Memoization

<p>Just like the 0-1 knapsack problem, we can optimize this approach to be O(n × m) time complexity, where n is the number of items and m is the capacity that we’re given. The time complexity is n*m since we cache based on the number of items and the capacity which gives us a 2D solution space.</p>

~~~cpp
int memoHelper(int i, vector<int>& profit, vector<int>& weight, int capacity, vector<vector<int>>& cache){
    if(i==profit.size()) return 0;
    //Check if result is cached
    if(cache[i][capacity]!=-1) return cache[i][capacity];
    // Skip item i
    cache[i][capacity] = memoHelper(i+1, profit, weight, capacity, cache);
    // Include item i
    int newCap = capacity - weight[i];
    if(newCap >= 0){
        int p = profit[i] + memoHelper(i, profit, weight, newCap, cache);
        // Compute the max
        cache[i][capacity] = max(cache[i][capacity], p);
    }
    return cache[i][capacity];
}

// Time: O(n*m), Space: O(n*m)
// Where n is the number of items & m is the capacity
vector<vector<int>> cache;
int memoization(vector<int>& profit, vector<int>& weight, int capacity){
    // 2D array with N rows and M+1 columns
    int N = profit.size(), M = capacity;
    if (N == 0) return 0;
    cache = vector<vector<int>>(N, vector<int>(M+1, -1));
    return memoHelper(0, profit, weight, capacity, cache);
}
~~~

## Tabulation

For a bottom-up solution, each row represents the items available so far.

<p>Just like in the 0-1 knapsack problem, we iterate through our solution space, which in this case is a 2d array, and fill it up, after which we will be left with the optimal result.</p>

<figure class="note"><img src="/figures/109.webp" alt="Allowing repeated items raises the best profit for these four items to 18." loading="lazy" decoding="async"><figcaption>Allowing repeated items raises the best profit for these four items to 18.</figcaption></figure>

<p>As seen above each location in the solution space stores the max profit for its respective capacity and items included. We initialize the first column with zeros since at zero capacity we can’t include any items. We then initialize the first row depending on whether we can include the first item. After initializing these two things we can go forth and fill up the remainder as follows:</p>

<p>for each position the profit from skipping item i is dp[i-1][c], i.e. the value of the cell above the position.</p>

<p><strong>The profit from including the position is as follows</strong></p>

When c ≥ weight[i], the include choice is profit[i] + dp[i][c − weight[i]]. This cell lies earlier in the same row, so it can already contain copies of item i.

<p><strong>NOTE</strong> · in 0-1 knapsack the profit from including was computed with dp[i-1][c-weight[i]]</p>

Take the larger profit. If the item does not fit, carry forward the previous row.

<p>As seen above our optimal answer is always in the bottom right of our solution space.</p>

~~~cpp
// Time: O(n*m), Space: O(n*m)
// Where n is the number of items and m is the capacity
vector<vector<int>> dp;
int trueDP(vector<int>& profit, vector<int>& weight, int capacity){
    // Create 2D array with N rows and M+1 columns
    int N = profit.size(), M = capacity;
    if (N == 0) return 0;
    dp = vector<vector<int>>(N, vector<int>(M+1, 0));
    // Fill the first column and row to reduce edge cases
    for(int i = 0; i < N; i++) dp[i][0] = 0;
    for(int c = 0; c < M+1; c++){
        // Check if we can insert the first item
        if(c - weight[0] >= 0) dp[0][c] = profit[0] + dp[0][c-weight[0]];
    }
    // Fill remainder
    for(int i = 1; i < N; i++){
        for(int c = 1; c < M+1; c++){
            int skip = dp[i-1][c];
            int include = 0;
            if(c-weight[i] >= 0) include = profit[i] + dp[i][c-weight[i]];
            dp[i][c] = max(skip, include);
        }
    }
    // Optimal result in bottom right
    return dp[N-1][M];
}
~~~

## Space Optimized Tabulation

<p>The idea here is to realize that at any point, you only need the current row and the previous row of the 2D dp table to compute the result. This allows us to reduce the space complexity from O(n×m) to O(m), where n is the number of items and m is the capacity.</p>

<p>Instead of using a full 2D table, we can use a single 1D array of size m+1.</p>

<p>We start off with a single row called dp, which is a 1D array of size m+1, initialized to zeros.</p>

<p>For each item we go row by row just like we did in the 2D table, except this time at each iteration we build the second row, call it curRow, which is another 1D array of size m+1, initialized to zeros.</p>

<p>For our skip item values we reference the dp array and for our include item values we reference the curRow array. This way we go through the entire solution space by keeping track of the current and previous rows.</p>

~~~cpp
// Memory Optimized DP solution
// Time: O(n*m), Space: O(m)
int optimizedDp(vector<int>& profit, vector<int>& weight, int capacity){
    int N = profit.size(), M = capacity;
    if (N == 0) return 0;
    // define previous row
    vector<int> dp(M+1, 0);
    // initialize current row
    vector<int> curRow;
    for(int i = 0; i < N; i++){
        // define current row
        curRow = vector<int>(M+1, 0);
        for(int c = 1; c < M+1; c++){
            // reference previous row for skip
            int skip = dp[c];
            // reference current row for include
            int include = 0;
            if(c - weight[i] >= 0) include=profit[i]+curRow[c - weight[i]];
            curRow[c] = max(skip, include);
        }
        // set previous row to current row
        dp = curRow;
    }
    return dp[M];
}
~~~

<details class="recall"><summary><small>Quick check</small>Which state lets the same item appear again?</summary><p>After taking item i, stay on row i with the remaining capacity. A positive weight guarantees progress.</p></details>

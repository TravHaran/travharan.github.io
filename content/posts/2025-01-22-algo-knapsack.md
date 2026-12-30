Algo Fundamentals — 0/1 knapsack
Dynamic programming
Trace the choice to include or skip each item and compress the table into one row.

<p>The 0/1 Knapsack Problem is a classic example of dynamic programming where you need to determine the maximum value you can carry in a knapsack of limited capacity. The key feature of this problem is that each item can either be included in the knapsack or excluded, which is why it's called "0/1" (you either take an item or leave it).</p>

## Problem Description

<ul>
<li>You are given a set of n items, each with a weight and a value.</li>
<li>You have a knapsack with a maximum weight capacity W.</li>
<li>The goal is to maximize the total value of the items you can carry in the knapsack without exceeding its weight capacity.</li>
</ul>

<p><strong>The problem can be solved using dynamic programming because</strong></p>

<ul>
<li><strong>It has overlapping subproblems</strong> · The same subproblem (e.g., deciding whether to include an item) can appear multiple times.</li>
<li><strong>It exhibits optimal substructure</strong> · The solution to the overall problem can be derived from the optimal solution to its subproblems.</li>
</ul>

## Brute Force

At capacity 8 we can either take the first item or skip it. Repeat that decision for each remaining item and compare profits at the leaves.

<figure class="note"><img src="/figures/106.webp" alt="A capacity of 8 branches into taking or skipping each of four items." loading="lazy" decoding="async"><figcaption>A capacity of 8 branches into taking or skipping each of four items.</figcaption></figure>

In the drawing I use profits [4, 4, 7, 1], weights [5, 2, 3, 1] and capacity 8. The last three items fit together for a profit of 12. Assume positive weights and nonnegative profits throughout.

<p><strong>Let’s take a look at the brute force approach for this</strong></p>

~~~cpp
int dfsHelper(int i, vector<int>& profit, vector<int>& weight, int capacity) {
    if(i==profit.size()) return 0;
    //Skip item i
    int maxProfit = dfsHelper(i+1, profit, weight, capacity);
    //Include item i
    int newCap = capacity - weight[i];
    if(newCap >= 0){
        int p = profit[i] + dfsHelper(i+1, profit, weight, newCap);
        //Compute the max
        maxProfit = max(maxProfit, p);
    }
    return maxProfit;
}

// Time: O(2^n), Space: O(n)
// Where n is the number of items
int dfs(vector<int>& profit, vector<int>& weight, int capacity){
    return dfsHelper(0, profit, weight, capacity);
}
~~~

## Memoization

<p>We can optimize this approach to be O(n × m) time complexity, where n is the number of items and m is the capacity that we’re given.</p>

<p>The idea here is that when we get large decision trees, it’s common that we end up solving the same subproblem multiple times. So to prevent duplicate work we apply memoization, i.e. caching the solution to subproblems. So the memoization solution is as follows:</p>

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
        int p = profit[i] + memoHelper(i+1, profit, weight, newCap, cache);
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

We can fill the same states iteratively, starting with the smallest subproblems. This is tabulation.

<p>The idea here is to iterate through our solution space, which in this case is a 2d array, and fill it up, after which we will be left with the optimal result.</p>

<figure class="note"><img src="/figures/107.webp" alt="The last cell gives a best profit of 12 when every item can be used once." loading="lazy" decoding="async"><figcaption>The last cell gives a best profit of 12 when every item can be used once.</figcaption></figure>

<p>As seen above each location in the solution space stores the max profit for its respective capacity and items included. We initialize the first column with zeros since at zero capacity we can’t include any items. We then initialize the first row depending on whether we can include the first item. After initializing these two things we can go forth and fill up the remainder as follows:</p>

<p>for each position the profit from skipping item i is dp[i-1][c], i.e. the value of the cell above the position.</p>

<p><strong>The profit from including the position is as follows</strong></p>

<p>if the capacity computed as c - weight[i] is greater than or equal to zero, then we need to check diagonally in the solution space using dp[i-1][c-weight[i]] and add the value of that cell to profit[i]</p>

Choose the larger profit. If the item does not fit, only the skip branch is valid.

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
        if(c - weight[0] >= 0) dp[0][c] = profit[0];
    }
    // Fill remainder
    for(int i = 1; i < N; i++){
        for(int c = 1; c < M+1; c++){
            int skip = dp[i-1][c];
            int include = 0;
            if(c-weight[i] >= 0) include=profit[i] + dp[i-1][c-weight[i]];
            dp[i][c] = max(skip, include);
        }
    }
    // Optimal result in bottom right
    return dp[N-1][M];
}
~~~

## Space Optimized Tabulation

<p>To optimize the 0/1 Knapsack solution using a 1D array, the idea is to realize that at any point, you only need the current row and the previous row of the 2D dp table to compute the result. This allows us to reduce the space complexity from O(n×m) to O(m), where n is the number of items and m is the capacity.</p>

<p>Instead of using a full 2D table, we can use a single 1D array of size m+1. The reason this works is that, when updating the DP table for the current item, you can process the knapsack capacities from right to left (from capacity M to 0). This ensures that the values from the previous item (stored in the same array) are not overwritten before they are used.</p>

## Step-by-Step Approach

<ul>
<li>Use a 1D array dp where dp[c] represents the maximum profit for knapsack capacity c.</li>
<li>Process the items one by one, but update the dp array in reverse (from M to 0) to prevent overwriting the results needed for the current item.</li>
</ul>

<p><strong>For each item, either</strong></p>

<ul>
<li>Skip the item (use the previous value).</li>
<li>Include the item (add its profit and reduce the capacity by its weight).</li>
</ul>

~~~cpp
// Time: O(n*m), Space: O(m)
//  Where n is the number of items and m is the capacity
int trueDP(vector<int>& profit, vector<int>& weight, int capacity){
    int N = profit.size(), M = capacity;
    if (N == 0) return 0;
    // Create 1D array
    vector<int> dp(M+1, 0);
    // Initialize dp array for first item
    for(int c = weight[0]; c < M+1; c++){
        dp[c] = profit[0]; // fill up capacities that can hold first item
    }
    // Fill the rest of array for remaining items
    for(int i = 1; i < N; i++) {
        // Traverse the dp array from right to left
        for(int c = M; c >= weight[i]; c--){
            // If the item can fit, either skip it or include it
            dp[c] = max(dp[c], profit[i] + dp[c - weight[i]]);
        }
    }
    // The optimal result is at the end of the array
    return dp[M];
}
~~~

<details class="recall"><summary><small>Quick check</small>Why scan capacities backward?</summary><p>A smaller capacity must still describe the previous row. Otherwise the current item could be used twice.</p></details>

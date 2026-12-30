Algo Fundamentals — Counting paths with two coordinates
Dynamic programming
Work backward through a grid where every move goes right or down.

<p><strong>Consider the following problem statement</strong></p>

<p>You are given a grid of n rows and m columns, count the number of unique paths from the top left to the bottom right. You are only allowed to move down or to the right.</p>

<figure class="note"><img src="/figures/104.webp" alt="Count routes from the top left to the bottom right using only right and down moves." loading="lazy" decoding="async"><figcaption>Count routes from the top left to the bottom right using only right and down moves.</figcaption></figure>

<p>Note that since we can only move down or right, every single path will be of the same length.</p>

## Brute Force

<p>The brute force approach is to think of this as a graph problem and apply dfs to traverse this grid in a recursive fashion as follows:</p>

~~~cpp
// Time: O(2^(n+m)), Space: O(n+m)
int bruteForce(int r, int c, int rows, int cols){
    if(r==rows || c==cols) return 0; // out of bounds
    if(r==rows-1 || c==cols-1) return 1; // reached target
    return (bruteForce(r+1, c, rows, cols) + bruteForce(r, c+1, rows, cols));
}

int countPaths(int rows, int cols){
    return bruteForce(0, 0, rows, cols);
}
~~~

The recursion has at most rows + cols levels. With two branches per call, O(2^(rows + cols)) is a loose bound on time. The stack holds only one path at a time.

## Top Down with Memoization

Different routes arrive at the same coordinates. The number of ways to finish from (r, c) depends only on those coordinates. Cache that count once per cell for O(rows × cols) time.

~~~cpp
// Time & Space: O(n*m)
int memo(int r, int c, int rows, int cols, vector<vector<int>>& cache){
    if(r==rows || c==cols) return 0; // out of bounds
    if(cache[r][c] > 0) return cache[r][c]; // return cached result
    if(r==rows-1 || c==cols-1) return 1; // reached target
    cache[r][c]=(memo(r+1, c, rows, cols, cache) + memo(r, c+1, rows, cols, cache));
    return cache[r][c];
}

int countPaths(int rows, int cols){
    vector<vector<int>> cache(rows, vector<int>(cols, 0));
    return memo(0, 0, rows, cols, cache);
}
~~~

## Bottom Up with Tabulation

<p>let’s take a closer look at what our top down memoization solution is doing:</p>

<figure class="note"><img src="/figures/105.webp" alt="Each cell sums the counts immediately below and to its right." loading="lazy" decoding="async"><figcaption>Each cell sums the counts immediately below and to its right.</figcaption></figure>

<p>We see that in the last columns and last row the number of unique paths can only be 1 since we can either only move down or only move right. Then taking a look at the other cells in the grid we see that the count of the number of unique paths from that cell is equal to the count of the cell below it plus the count of the cell to the right.</p>

Fill the table from the bottom right toward the top left. The answer lives at [0, 0]. The full table takes O(rows × cols) time and space.

<p>However notice that at any cell we only ever need the current row and the row below it. Therefore instead of storing a 2D grid we can solve this problem by only storing the current row for which we are trying to compute the count and the previous row for which we have already computed the count. This ultimately reduces our time complexity to O(m) where m is the size of a row.</p>

~~~cpp
// Time: O(n*m), Space: O(m)
int countPaths(int rows, int cols){
    // initialize the previous row to be of zeros
    vector<int> prev(cols, 0);
    for(int i = rows-1; i >= 0; i--){
        // initialize current row of zeros
        // set last element to 1, since last column always have count of 1
        vector<int> cur(cols, 0);
        cur[cols-1] = 1;
        for(int j = cols-2; j >= 0; j--){
            int down = prev[j];
            int right = cur[j+1];
            cur[j] = right + down;
        }
        // update previous row
        prev = cur;
    }
    // return final count in top left element
    return prev[0];
}
~~~

<details class="recall"><summary><small>Quick check</small>Why does the last row start with all ones?</summary><p>There is exactly one way to finish from any cell there. Only right moves remain.</p></details>

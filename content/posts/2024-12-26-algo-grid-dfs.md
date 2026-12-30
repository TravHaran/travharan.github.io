Algo Fundamentals — Counting paths with grid DFS
Graphs
Mark a cell for the current route, explore every branch and restore it on return.

## Using DFS in a Matrix Graph

<ul>
<li><strong>Starting Point</strong> · Given a starting cell, DFS explores all accessible cells (all 0 cells in this case) by moving in specified directions (usually 4-way or 8-way).</li>
<li><strong>Recursive or Iterative</strong> · DFS can be implemented either recursively or iteratively (using a stack).</li>
<li><strong>Backtracking</strong> · When DFS hits a cell with no further unvisited neighbors, it backtracks to the previous cell, trying another path if available.</li>
<li><strong>Visited Tracking</strong> · To prevent cycles or re-exploration, we track visited cells using a visited matrix or by marking cells directly in the original matrix if modifications are allowed.</li>
</ul>

<p>Suppose we are given the following problem. Given a matrix count the unique paths from the top left to the bottom right. A single path may only move along 0’s and can’t visit the same cell more than once.</p>

<p><strong>For example consider the matrix below</strong></p>

<figure class="note"><img src="/figures/86.webp" alt="Two simple routes cross the grid. Both must be counted." loading="lazy" decoding="async"><figcaption>Two simple routes cross the grid. Both must be counted.</figcaption></figure>

<p>As we can see, by exploring all possible paths starting from the top left, we come to find that there are only two possible paths that actually lead to the bottom right.</p>

<p>The key idea to solve this problem we will need to make use of DFS traversal and backtracking.</p>

<p>We know we start at the top left, and from there we make a decision to move to the next cell based on 4 way connectivity. We also have some additional constraints that limit where we can move, first of all we can’t move out of bounds, next we can’t move to a cell we’ve already visited, and finally we can’t move to a cell if it’s value is 1 indicating that it is blocked.</p>

<p>In order to store our visited nodes we can maintain a visited set, and when need to backtrack and we can simply remove the cell we are currently visiting from from the visited set. If any of our paths reach the target we can simply return 1, and if they don’t we return 0. This way we can increment count based on the recursive result of the entire dfs traversal.</p>

<p>We will use a set to store the coordinates of cells that have been visited.</p>

~~~cpp
int dfs(vector<vector<int>>& matrix, int r, int c, set<pair<int, int>>& visited){
    int R = matrix.size();
    if (R == 0 || matrix[0].empty()) return 0;
    int C = matrix[0].size();
    // can't visit is out of bounds, blocked, or visited before
    if(min(r, c) < 0 || r >= R || c >= C ||
        matrix[r][c] == 1 || visited.count({r, c})){
        return 0;
    } else if (r == R-1 && c == C-1) // reached target
    return 1;
    visited.insert({r, c}); // visit node
    // otherwise we explore neighbors in 4-way manner
    int count = 0;
    count += dfs(matrix, r+1, c, visited); // down
    count += dfs(matrix, r-1, c, visited); // up
    count += dfs(matrix, r, c+1, visited); // right
    count += dfs(matrix, r, c-1, visited); // left
    visited.erase({r, c}); // backtrack
    return count;
};

int countPaths(vector<vector<int>>& matrix){
    set<pair<int, int>> visited;
    return dfs(matrix, 0, 0, visited);
};
~~~

Instead of storing a set, temporarily mark each cell on the active path as blocked. Restore its zero when the recursive call returns. This saves the separate visited structure, though we still pay for stack frames.

~~~cpp
int dfs(vector<vector<int>>& matrix, int r, int c){
    int R = matrix.size();
    if (R == 0 || matrix[0].empty()) return 0;
    int C = matrix[0].size();
    // can't visit is out of bounds, blocked, or visited before
    if(min(r, c) < 0 || r >= R || c >= C ||
        matrix[r][c] == 1){
        return 0;
    } else if (r == R-1 && c == C-1) // reached target
    return 1;
    matrix[r][c] = 1; // visit node
    // otherwise we explore neighbors in 4-way manner
    int count = 0;
    count += dfs(matrix, r+1, c); // down
    count += dfs(matrix, r-1, c); // up
    count += dfs(matrix, r, c+1); // right
    count += dfs(matrix, r, c-1); // left
    matrix[r][c] = 0; // backtrack
    return count;
};

int countPaths(vector<vector<int>>& matrix){
    return dfs(matrix, 0, 0);
};
~~~

## Complexity

A reachability traversal that marks each cell permanently visits O(RC) cells. Here I count every simple route. I have to unmark the current cell on return so other branches can use it.

A path has at most RC cells and each step tries at most four directions. O(4^(RC)) is a loose time bound for the in-place version. An ordered visited set adds O(log(RC)) per lookup. The actual number of branches depends heavily on the walls.

Only the current path is active, so the stack and visited set use O(RC) space. In-place marking saves the set. Letting a route revisit its own cells without a stopping rule could recurse forever.

## Common Applications of DFS in a Matrix

<ul>
<li><strong>Pathfinding</strong> · Explore all reachable cells from a start to a destination cell.</li>
<li><strong>Region Counting</strong> · Count the number of connected regions (e.g., clusters of 0s) in the grid.</li>
<li><strong>Flood Fill</strong> · Fill or transform connected regions, such as changing color in an image region.</li>
</ul>

<details class="recall"><summary><small>Quick check</small>Why undo the visited mark?</summary><p>A different route can legitimately use this cell. A permanent mark would count reachable cells instead of paths.</p></details>

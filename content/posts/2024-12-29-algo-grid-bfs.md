Algo Fundamentals — The shortest path through a grid
Graphs
Follow a queue one layer at a time to find the fewest moves around walls.

<p>BFS (Breadth-First Search) is commonly used to find the shortest path in an unweighted grid because it explores all nodes (cells) layer by layer. This makes BFS ideal for problems where the shortest path is required, as it explores each possible move level by level from the start node, guaranteeing that the first time it reaches the destination, it has taken the shortest path.</p>

<p><strong>Here’s how BFS generally works on a matrix</strong></p>

<p><strong>Initialization</strong></p>

<ul>
<li>Start from a given cell and enqueue it into the BFS queue, marking it as visited.</li>
</ul>

<p><strong>Exploration</strong></p>

<ul>
<li>For each cell, explore its neighbors (typically up, down, left, and right).</li>
<li>If a neighbor is within bounds, not blocked, and not visited, add it to the queue and mark it as visited.</li>
</ul>

<p><strong>Level-by-Level Expansion</strong></p>

<ul>
<li>BFS processes each level of neighbors before moving to the next level, which naturally finds the shortest path in terms of steps from the starting cell.</li>
</ul>

<p>Now, let’s apply this to the problem of finding the shortest path from the top-left to the bottom-right corner in a grid.</p>

## Problem Statement

In an N × M grid, the two cell values have different meanings.

<ul>
<li>0, representing a free cell that can be traversed, or</li>
<li>1, representing a blocked cell that cannot be traversed.</li>
</ul>

<p>You need to find the length of the shortest path from the top-left corner (0, 0) to the bottom-right corner (N-1, M-1). If no path exists, return -1.</p>

<figure class="note"><img src="/figures/87.webp" alt="Breadth-first expansion reaches the destination in the fewest moves." loading="lazy" decoding="async"><figcaption>Breadth-first expansion reaches the destination in the fewest moves.</figcaption></figure>

## Solution Outline

<ul>
<li><strong>Edge Case</strong> · If the starting cell or ending cell is blocked (has a value of 1), there’s no possible path, so return -1.</li>
<li><strong>BFS Setup</strong> · Use a queue to store each cell along with its current path length.</li>
<li><strong>Visited Set</strong> · Use a 2D array or set to keep track of visited cells to avoid revisiting. Or if it’s allowed modify the original array to mark it as visited.</li>
</ul>

<p><strong>Processing Cells</strong></p>

<ul>
<li>For each cell, move in four possible directions.</li>
<li>If we reach the bottom-right corner, return the current path length.</li>
<li><strong>Return Result</strong> · If the queue is empty and we haven’t reached the destination, return -1.</li>
</ul>

<p>Here’s the code implementing the BFS approach.</p>

~~~cpp
int bfs(vector<vector<int>>& matrix){
    int R = matrix.size();
    if (R == 0 || matrix[0].empty()) return -1;
    int C = matrix[0].size();

    // edge case: start point of end is blocked return we can stop here
    if(matrix[0][0]==1 || matrix[R-1][C-1]==1) return -1;

    // initialize bfs queue with starting point
    queue<pair<int, int>> q;
    q.push({0, 0});

    // initialize visit set with starting point
    vector<vector<bool>> visited(R, vector<bool>(C));
    visited[0][0] = true;

    // 4 way directions right, left, down, up
    vector<pair<int, int>> directions = {
        {0, 1}, {0, -1}, {1, 0}, {-1, 0}
    };

    // initialize variable to count steps taken in traversal
    int pathLen = 0;

    // BFS traversal
    while(!q.empty()){
        int qSize = q.size();
        // process all nodes at current level
        for(int i = 0; i < qSize; i++){
            auto [r, c] = q.front();
            q.pop();
            if(r==R-1 && c==C-1) return pathLen;
            // explore neighbors
            for(auto [dr, dc] : directions){
                int nr = r+dr;
                int nc = c+dc;
                // check if the neighbor can be visited
                if(min(nr, nc) >= 0 && nr < R && nc < C &&
                    matrix[nr][nc]==0 && !visited[nr][nc]){
                    visited[nr][nc] = true; // mark as visited
                    q.push({nr, nc}); // enqueue neighbor
                }
            }
        }
        // increment path length after each level
        pathLen++;

    }
    // If we exit the loop without finding a path, return -1
    return -1;
}
~~~

## Explanation

<ul>
<li><strong>Edge Check</strong> · We immediately check if either the start or end cell is blocked (1), which would make a path impossible.</li>
</ul>

<p><strong>BFS Queue</strong></p>

<ul>
<li>We initialize the BFS queue with the starting cell (0, 0) and begin with a path length of 1.</li>
</ul>

<p><strong>Level-by-Level Expansion</strong></p>

<ul>
<li>For each cell in the current level (tracked by pathLength), we explore its neighbors.</li>
<li>If a neighbor cell is within bounds, not blocked (0), and unvisited, it’s enqueued for further exploration, and marked as visited to prevent revisits.</li>
</ul>

<p><strong>Destination Check</strong></p>

<ul>
<li>If we reach the bottom-right cell (N-1, M-1), we return the current path length.</li>
<li>If we exhaust the queue without reaching the destination, we return -1.</li>
</ul>

## Complexity Analysis

<ul>
<li><strong>Time Complexity</strong> · O(N×M), as each cell is visited at most once.</li>
</ul>

The queue and the Boolean visited grid together require O(N × M) space.

<p>This BFS approach ensures we find the shortest path in the grid efficiently by exploring layer by layer, stopping as soon as the destination is reached.</p>

<details class="recall"><summary><small>Quick check</small>Why mark a cell when it enters the queue?</summary><p>Two parents on the same layer could otherwise enqueue it before either copy is processed.</p></details>

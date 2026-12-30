Algo Fundamentals — Three ways to represent a graph
Graphs
Compare adjacency matrices, neighbor lists and grids with implicit edges.

<p>Graphs are fundamental data structures used to represent relationships and connections between pairs of objects. They consist of vertices (or nodes) and edges (connections between the vertices).</p>

## 1. Graph Terminology

<ul>
<li><strong>Vertex (Node)</strong> · A fundamental unit by which graphs are formed. It represents an object.</li>
<li><strong>Edge</strong> · A connection between two vertices in the graph. It may be directed (one-way) or undirected (two-way).</li>
<li><strong>Weighted Graph</strong> · A graph where edges have weights (values) associated with them, representing costs, distances, etc.</li>
</ul>

## 1. Adjacency Matrix

<p>An adjacency matrix is a 2D array used to represent a graph. Here's how it works:</p>

<p><strong>Structure</strong></p>

<ul>
<li>For a graph with n vertices, the adjacency matrix will be an n×n matrix.</li>
<li>If there is an edge from vertex i to vertex j, the matrix entry matrix[i][j] is set to 1 (or the weight of the edge, if weighted); otherwise, it is set to 0</li>
</ul>

<p><strong>Characteristics</strong></p>

<ul>
<li><strong>Space Complexity</strong> · O(n²), where n is the number of vertices. This can be wasteful for sparse graphs (graphs with relatively few edges).</li>
<li><strong>Lookup Time</strong> · Checking if an edge exists between two vertices is O(1).</li>
<li><strong>Iteration Over Edges</strong> · To find all edges, it requires O(n²) time.</li>
</ul>

<p><strong>Example</strong></p>

<p><strong>for a directed graph with vertices 0, 1, 2</strong></p>

<figure class="note"><img src="/figures/83.webp" alt="A directed edge from i to j sets entry (i, j)." loading="lazy" decoding="async"><figcaption>A directed edge from i to j sets entry (i, j).</figcaption></figure>

<p>As we can see in the adjacency matrix there are two edges, where the first one connects node 0 to 1, and the second edge connects node 1 to 2. So the matrix contains a 1 value the corresponding coordinates where there are edges.</p>

## 2. Adjacency List

<p>An adjacency list represents a graph as an array (or list) of lists. Each index in the array corresponds to a vertex, and the list at each index contains the neighbors (adjacent vertices) of that vertex.</p>

<p><strong>Structure</strong></p>

<ul>
<li>For a graph with n vertices, the adjacency list consists of n lists (or arrays). Each list at index i contains all vertices that are directly connected to vertex i.</li>
</ul>

<p><strong>Characteristics</strong></p>

<ul>
<li><strong>Space Complexity</strong> · O(n+e), where e is the number of edges. This is much more efficient for sparse graphs.</li>
<li><strong>Lookup Time</strong> · Checking if an edge exists can take O(k), where k is the average degree of vertices (the number of edges connected to a vertex).</li>
</ul>

Scanning every adjacency list takes O(V + E) time, including visits to isolated vertices.

<p><strong>Example</strong></p>

<p><strong>for a directed graph with vertices 0, 1, 2, 4</strong></p>

<figure class="note"><img src="/figures/84.webp" alt="The same source can have several outgoing neighbors in its list." loading="lazy" decoding="async"><figcaption>The same source can have several outgoing neighbors in its list.</figcaption></figure>

<p>Since this is a directed graph we keep a hash map of the vertices as keys, with each key mapping to a list. for each list we append the corresponding node that the key points to. So as shown above since node 0 points to 1 and 2, its list is [1, 2].</p>

## 3. Matrix as a Graph

<p>We can even treat a matrix as a graph. Suppose we are given a 2D matrix (grid) where each cell can be either 0 (free path) or 1 (blocked path), we can think of it as a graph in which:</p>

<ul>
<li>Each cell in the matrix is a node (or vertex).</li>
<li>Edges exist between nodes if the cells are adjacent and meet specific conditions (usually 0, or free path).</li>
</ul>

<p>This representation is especially useful in problems involving grid-based pathfinding, such as finding paths through mazes, navigating through obstacles, or exploring regions in an image.</p>

## Properties and Constraints

<ul>
<li><strong>Nodes (Vertices)</strong> · Each cell (i, j) in the matrix represents a unique node.</li>
</ul>

<p><strong>Edges</strong> · An edge exists between two cells (i, j) and (i', j') if:</p>

<ul>
<li>The cells are adjacent (either vertically, horizontally, or sometimes diagonally).</li>
<li>Both cells contain 0, meaning they are "free" and can be traversed.</li>
<li><strong>Graph Traversal</strong> · Standard graph traversal algorithms (like BFS or DFS) can be applied to explore connected components or find paths in the grid.</li>
</ul>

Example:

<figure class="note"><img src="/figures/85.webp" alt="A grid path can move between orthogonally adjacent open cells." loading="lazy" decoding="async"><figcaption>A grid path can move between orthogonally adjacent open cells.</figcaption></figure>

The path from the upper left to the lower right follows open cells only. Each step crosses one edge of this implicit graph.

## Connectivity Rules

<p><strong>4-way Connectivity</strong> · Each cell can connect to its immediate neighbors in four directions:</p>

<ul>
<li>Up (i-1, j)</li>
<li>Down (i+1, j)</li>
<li>Left (i, j-1)</li>
<li>Right (i, j+1)</li>
<li>This is common for pathfinding problems where movement is restricted to adjacent cells in the four main directions.</li>
</ul>

<p><strong>8-way Connectivity</strong> · Each cell can connect to all eight surrounding cells:</p>

<ul>
<li>Up, down, left, right (same as 4-way)</li>
<li><strong>Diagonals</strong> · top-left (i-1, j-1), top-right (i-1, j+1), bottom-left (i+1, j-1), bottom-right (i+1, j+1)</li>
<li>This is less common but useful in applications where diagonal movement is allowed.</li>
</ul>

## Building the same graph two ways

With vertices 0, 1 and 2, place edges 0 → 1 and 1 → 2. The matrix answers a direct edge query. The list lets me visit only the neighbors of a given vertex.

~~~cpp
void representations() {
    vector<vector<bool>> matrix(3, vector<bool>(3));
    vector<vector<int>> neighbors(3);
    for (auto [from, to] : vector<pair<int, int>>{{0, 1}, {1, 2}}) {
        matrix[from][to] = true;
        neighbors[from].push_back(to);
    }
    cout << matrix[0][2]; // 0, there is no direct edge
    for (int v : neighbors[1]) cout << v; // 2
}
~~~

<details class="recall"><summary><small>Quick check</small>How many entries does an undirected adjacency list store?</summary><p>Each ordinary edge appears twice, once at each endpoint. There are also V lists.</p></details>

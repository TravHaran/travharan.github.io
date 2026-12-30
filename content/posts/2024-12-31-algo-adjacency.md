Algo Fundamentals — DFS and BFS on adjacency lists
Graphs
Build the graph from edges, then compare counting routes with finding a shortest one.

In an adjacency list I map each vertex to its neighbors. A traversal can then go straight to the outgoing edges instead of scanning a full matrix row.

Set directed to false to store each edge in both directions.

~~~cpp
unordered_map<char, vector<char>> buildGraph(bool directed) {
    vector<char> vertices = {'A', 'B', 'C', 'D', 'E'};
    vector<pair<char, char>> edges = {
        {'A', 'B'}, {'B', 'C'}, {'B', 'E'}, {'C', 'E'}, {'E', 'D'}
    };
    unordered_map<char, vector<char>> adjList;
    for (char v : vertices) adjList[v] = {};
    for (auto [src, dst] : edges) {
        adjList[src].push_back(dst);
        if (!directed) adjList[dst].push_back(src);
    }
    return adjList;
}
~~~

## Counting paths with DFS

<p>In order to see how DFS traversal is done on an adjacency list, let’s consider the following problem.</p>

<p>Given a graph represented as an adjacency list, count all paths from a starting point to a target.</p>

<p><strong>Consider the following example</strong></p>

<figure class="note"><img src="/figures/88.webp" alt="Two distinct routes connect A to D." loading="lazy" decoding="async"><figcaption>Two distinct routes connect A to D.</figcaption></figure>

<p>As we can see if we start from node A there are 2 paths going from node A to target node D.</p>

<p>We can solve this problem with DFS and backtracking to traverse the adjacency list in a constrained manner similar to the matrix DFS approach.</p>

~~~cpp
int dfs(char node, char target,
    unordered_map<char, vector<char>>& adjList,
    unordered_set<char>& visit){

    if(visit.count(node)) return 0;
    if(node==target) return 1;
    int count = 0;
    visit.insert(node);
    for(auto& neighbor : adjList[node]){
        count += dfs(neighbor, target, adjList, visit);
    }
    visit.erase(node);
    return count;
}

int countPaths(unordered_map<char, vector<char>>& adjList, char start, char target){
    unordered_set<char> visit;
    return dfs(start, target, adjList, visit);
}
~~~

<p>This DFS function counts the number of distinct paths from a starting node to a target node in a graph represented by an adjacency list. It uses backtracking to avoid revisiting nodes within the same path by marking each node as visited in a set.</p>

<p>If the target node is reached, it counts this as a valid path; otherwise, it recursively explores each neighbor, accumulating the total path count.</p>

A node can participate in many simple paths. With maximum outdegree d and V vertices, O((d + 1)^V) is a loose time bound. Dense graphs may have factorially many simple paths. Stack depth and active membership need O(V) space.

<ul>
<li>N is the average number of neighbors each node has (branching factor),</li>
</ul>

<p>In this recursive DFS, each node can theoretically branch out to all of its neighbors, creating an exponential number of possible paths due to the recursive exploration of all paths to the target. This complexity arises because every path from the start node to the target node must be explored, leading to an exponential growth of possibilities as the graph grows.</p>

## Shortest paths with BFS

<p>In order to see how BFS traversal is done on an adjacency list, let’s consider the following problem.</p>

<p>Given a graph represented as an adjacency list, return the length of the shortest path from a starting point to a target.</p>

<p><strong>Consider the following example</strong></p>

<figure class="note"><img src="/figures/89.webp" alt="The shortest route goes from A through B and E to D." loading="lazy" decoding="async"><figcaption>The shortest route goes from A through B and E to D.</figcaption></figure>

<p>The image above illustrates the shortest path has a length of 3 (number of edges between start and target node).</p>

<p>We can solve this problem with BFS similar to the matrix shortest path approach.</p>

~~~cpp
int bfs(char start, char target, unordered_map<char, vector<char>>& adjList){
    int length = 0;
    unordered_set<char> visit = {start};
    queue<char> q;
    q.push(start);
    while(!q.empty()){
        int qSize = q.size();
        for(int i = 0; i < qSize; i++){
            char node = q.front();
            q.pop();
            if(node==target) return length;
            for(auto& n : adjList[node]){
                if(!visit.count(n)){
                    q.push(n);
                    visit.insert(n);
                }
            }

        }
        length++;
    }
    return -1;
}

int shortestPath(unordered_map<char, vector<char>>& adjList, char start, char target){
    return bfs(start, target, adjList);
}
~~~

<p>The BFS algorithm finds the shortest path in an unweighted graph by exploring all neighboring nodes level by level.</p>

<p>It uses a queue to manage the current nodes to explore and an unordered set to keep track of visited nodes, preventing cycles. As the algorithm traverses the graph, it counts the number of levels (or edges) traversed until it reaches the target node.</p>

<p>The time complexity is O(V+E), where V is the number of vertices and E is the number of edges, while the space complexity is also O(V) due to the storage requirements for the queue and the visited set.</p>

<details class="recall"><summary><small>Quick check</small>What changes for an undirected edge?</summary><p>Insert each endpoint into the other endpoint’s list.</p></details>

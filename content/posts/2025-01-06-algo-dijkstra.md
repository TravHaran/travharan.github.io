Algo Fundamentals — Dijkstra’s shortest paths
Graphs
Read tentative distances from a min-heap and settle the nearest unvisited node.

A shortest path can use several cheap edges in place of one expensive edge. Dijkstra’s algorithm finds the minimum total cost from a source to every reachable vertex. It assumes nonnegative weights.

## Key Concepts

<ul>
<li><strong>Graph Representation</strong> · The graph is represented using an adjacency list or an adjacency matrix. Each edge has a weight (or cost), which represents the distance or cost to traverse that edge.</li>
<li><strong>Priority Queue</strong> · Dijkstra's algorithm uses a priority queue (often implemented with a min-heap) to efficiently retrieve the node with the smallest tentative distance.</li>
<li><strong>Tentative Distance</strong> · Each node maintains a tentative distance, which is the shortest distance known from the starting node to that node. Initially, the distance to the starting node is set to 0, and the distances to all other nodes are set to infinity.</li>
</ul>

## Steps of Dijkstra's Algorithm

<p><strong>Initialization</strong></p>

<ul>
<li>Set the tentative distance of the starting node to 0 and all other nodes to infinity.</li>
<li>Insert the starting node into the priority queue.</li>
</ul>

<p><strong>Main Loop</strong></p>

<p><strong>While the priority queue is not empty</strong></p>

<ul>
<li>Extract the node with the smallest tentative distance (let's call this node current).</li>
</ul>

<p><strong>For each neighbor of current</strong></p>

<ul>
<li>Calculate the distance to that neighbor through current (tentative distance of current + weight of edge to the neighbor).</li>
<li>If this calculated distance is less than the neighbor's current tentative distance, update the neighbor's tentative distance and update the priority queue accordingly.</li>
<li><strong>Termination</strong> · The algorithm terminates when all nodes have been processed, and the shortest path from the starting node to every other node is established.</li>
</ul>

<p><strong>This idea is illustrated in the example below</strong></p>

<figure class="note"><img src="/figures/90.webp" alt="From A the shortest distances to A, B, C, D and E are 0, 7, 3, 9 and 5." loading="lazy" decoding="async"><figcaption>From A the shortest distances to A, B, C, D and E are 0, 7, 3, 9 and 5.</figcaption></figure>

From A, the direct edge to B costs 10. The route through C costs 3 + 4 = 7. The heap first finalizes C at 3, then E at 5, B at 7 and D at 9. The old entry for B at 10 is stale and gets skipped.

The priority is the total distance from A. A small edge out of a distant vertex can still give a more expensive route than a larger edge close to A.

## Complexity

<ul>
<li><strong>Time Complexity</strong> · The time complexity is O((V+E)log V) when using a priority queue implemented with a binary heap, where V is the number of vertices and E is the number of edges. The logarithmic factor comes from the operations of inserting and extracting nodes from the priority queue. This is also denoted as O(E log V) for simplicity.</li>
</ul>

The queue can contain several entries per vertex, up to O(E) entries. Including the graph, storage is O(V + E). Copy the top pair before popping it.

## Summary

<p>Dijkstra's algorithm is efficient for finding the shortest paths in graphs with non-negative weights, making it widely used in applications like GPS navigation systems and network routing. By continuously expanding the closest unvisited node and updating the tentative distances of its neighbors, the algorithm ensures that the shortest paths are accurately determined.</p>

~~~cpp
unordered_map<int, int> dijkstra(vector<array<int, 3>> edges, int n, int src){
    // build weighted graph as an adjacency list
    unordered_map<int, vector<pair<int, int>>> adjList;
    // Each edge is represented as [src, dst, weight]
    for(auto& [s, d, w] : edges){
        adjList[s].push_back({w, d});
    }
    // Use hashmap To store the shortest path from the source to each node
    unordered_map<int, int> shortest;
    // initialize minHeap to store nodes based on their distances
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;
    pq.push({0, src});

    while(!pq.empty()){
        // Get the node with the smallest distance
        auto [w1, n1] = pq.top();
        pq.pop();
        // If this node has already been processed, skip it
        if(shortest.count(n1)) continue;
        // Record the shortest distance to this node
        shortest[n1] = w1;
        // Explore the neighbors of the current node
        for(auto& [w2, n2] : adjList[n1]){
            if(!shortest.count(n2)) // enqueue neighbor with new distance
                pq.push({w1+w2, n2});
        }
    }
    // Return the map containing the shortest paths from the source to each node
    return shortest;
}
~~~

<details class="recall"><summary><small>Quick check</small>Why can a negative edge break this version?</summary><p>A later path can lower the cost of an already finalized node. The algorithm never revisits that decision.</p></details>

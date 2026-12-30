Algo Fundamentals — Bellman–Ford and negative edges
Graphs
Relax every edge, stop when nothing improves and detect reachable negative cycles.

Suppose A → B costs 4, A → C costs 5 and C → B costs −3. Reaching B directly looks cheaper at first. Going through C brings it down to 2. The usual Dijkstra rule of finalizing B immediately fails here.

## Relaxing an edge

If the source endpoint is reachable, compare its distance plus the edge weight with the current distance to the destination. Keep the smaller value. The edge order can delay an improvement until the next pass.

<div class="data-table" tabindex="0"><table><tr><th>Pass over C → B, A → B, A → C</th><th>A</th><th>B</th><th>C</th></tr><tr><td>Start</td><td>0</td><td>∞</td><td>∞</td></tr><tr><td>First</td><td>0</td><td>4</td><td>5</td></tr><tr><td>Second</td><td>0</td><td>2</td><td>5</td></tr></table></div>

Each pass guarantees all best distances achievable with at most one more edge. Stop early if nothing changes. If another improvement is possible after V − 1 passes, a negative cycle is reachable. I return an empty vector in that case. An unreachable cycle cannot affect the answer from vertex 0.

The worst case takes O(VE) time plus initialization and O(V) distance storage. Each input edge gives source, destination and weight.

~~~cpp
vector<long long> bellmanFord(vector<vector<int>> edges, int n){
    // edge[src, dst, weight]
    if (n <= 0) return {};
    vector<long long> dist(n, LLONG_MAX);
    dist[0] = 0;

    // perform edge relaxation up to V - 1 times
    for(int i = 0; i < n-1; i++){
        bool updated = false; // track if any distance is updated in iteration
        for(auto& edge : edges){
            int src = edge[0];
            int dst = edge[1];
            int weight = edge[2];
            if(dist[src] != LLONG_MAX && dist[src] + weight < dist[dst]){
                dist[dst] = dist[src] + weight;
                updated = true;
            }
        }
        if(!updated) break;
    }

    // check for negative weight cycles
    for(auto& edge : edges){
        int src = edge[0];
        int dst = edge[1];
        int weight = edge[2];
        if(dist[src] != LLONG_MAX && dist[src] + weight < dist[dst])
            return {}; // negative weight cycle detected
    }
    return dist; // no negative weight cycles
}
~~~

<details class="recall"><summary><small>Quick check</small>Why do V − 1 passes suffice without a reachable negative cycle?</summary><p>A shortest path can be chosen without repeated vertices. Such a path has at most V − 1 edges.</p></details>

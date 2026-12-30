Algo Fundamentals — Kruskal’s algorithm and cycle checks
Graphs
Join components in order of edge weight and skip connections that would close a cycle.

<p>This algorithm is another way of finding the minimum spanning tree.</p>

<p>The idea is similar to Prim’s algo where we want to be greedy in selecting edges with the minimum weight. However instead of starting with a single node and adding adjacent nodes to our frontier as we traverse the graph and expand outwards like in Prim’s algo, we just take all possible edges, and take the minimum of that to be added to our minimum spanning tree, and repeat.</p>

<p>However in kruskal’s algo we don’t use a visited hash set to make sure we don’t enter a cycle, instead we make use of the DSU (Union Find) data structure. So as we add edges we actually union them together, so that we don’t add redundant edges.</p>

<p><strong>Let’s consider an example</strong></p>

<figure class="note"><img src="/figures/93.webp" alt="Join D and E with the edge of weight 2." loading="lazy" decoding="async"><figcaption>Join D and E with the edge of weight 2.</figcaption></figure>

<p>Applying kruskal’s algo to the graph above we can simply throw all of our edges into a minHeap, and keep grabbing the minimum edge. We see that the first minimum weight is edge [E, D] with a weight of 2. After selecting we see that from the illustration on the right that we union them together to form a set. So as of now nodes E and D form a connected component.</p>

<figure class="note"><img src="/figures/94.webp" alt="The next accepted edge joins B and D." loading="lazy" decoding="async"><figcaption>The next accepted edge joins B and D.</figcaption></figure>

<p>The next minimum edge has a value of 4, since there are multiple, suppose we chose edge [B, D]. Unionizing those two nodes adds all three nodes E, D and B into the same connected component.</p>

<figure class="note"><img src="/figures/95.webp" alt="C joins the component through E." loading="lazy" decoding="async"><figcaption>C joins the component through E.</figcaption></figure>

Of the remaining edges of weight 4, the drawing chooses C–E. That puts E, D, B and C in one connected component.

<figure class="note"><img src="/figures/96.webp" alt="Skip the cycle-forming edges and connect A to finish the spanning tree." loading="lazy" decoding="async"><figcaption>Skip the cycle-forming edges and connect A to finish the spanning tree.</figcaption></figure>

Now C–D and C–B would each close a cycle. Skip both and take A–C for 8. We have four edges on five vertices, with total weight 2 + 4 + 4 + 8 = 18.

I use the DSU class from the union-find chapter, with vertices numbered from 1 through n. The code assumes a connected graph. For disconnected input the returned edges form a minimum spanning forest. [Union-find implementation](/blog/algo-dsu/)

<p><strong>int find(node)</strong></p>

<p>returns the representative of the set</p>

bool unite(node1, node2)

<p>returns whether we are able to union the two nodes, we only return false if the nodes were already unionized.</p>

~~~cpp
// given a list of edges of a connected undirected graph,
// with nodes numbered from 1 to n
// return a list of edges making up the minimum spanning tree
vector<vector<int>> kruskal(vector<array<int, 3>>& edges, int n){
    priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> pq;
    for(auto& [n1, n2, weight] : edges){
        pq.push({weight, n1, n2});
    }
    DSU unionFind = DSU(n);
    vector<vector<int>> mst;
    while(!pq.empty() && mst.size() < n-1){
        auto [weight, n1, n2] = pq.top();
        pq.pop();
        if(!unionFind.unite(n1, n2)) continue;
        mst.push_back({n1, n2});
    }
    return mst;
}
~~~

## Complexity analysis

Time Complexity

<ul>
<li><strong>Sorting Edges</strong> · Sorting all edges takes O(E log E), where E is the number of edges.</li>
<li><strong>Union-Find Operations</strong> · Using path compression and union by rank, each Union-Find operation (union or find) takes nearly constant time, specifically O(α(V)), where α is the inverse Ackermann function, a very slowly growing function. Since we perform union/find operations at most E times, this part takes O(Eα(V)).</li>
</ul>

Ordering the edges dominates. The total is O(E log E + Eα(V)), or O(E log E) for a connected graph. For a simple graph E is at most V², so O(E log V) is also a valid bound.

<p><strong>Space Complexity</strong></p>

<p><strong>The space complexity is O(V+E)</strong></p>

<ul>
<li>O(E) to store the edges.</li>
<li>O(V) for the Union-Find data structure.</li>
<li>This simplifies to O(E) since that is equal to V2 which is the dominating factor.</li>
</ul>

## Summary

<p>Kruskal’s Algorithm efficiently finds the MST by sorting edges and adding the smallest available edge that doesn’t create a cycle, using Union-Find to manage subsets. The overall time complexity is O(E log V), which is efficient for sparse graphs where E is relatively close to V. The space complexity is O(E), mainly for storing edges and subsets in the Union-Find structure.</p>

<details class="recall"><summary><small>Quick check</small>How many accepted edges finish a connected graph?</summary><p>V − 1. Each accepted edge reduces the number of components by one.</p></details>

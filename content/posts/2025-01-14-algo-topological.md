Algo Fundamentals — Topological order by DFS and Kahn’s algorithm
Graphs
Schedule dependencies, handle disconnected components and detect cycles two ways.

<p>Topological Sorting is a way of ordering the vertices in a Directed Acyclic Graph (DAG) such that for every directed edge u→v, vertex u appears before v in the ordering. This ordering is only possible for a DAG because if the graph contains cycles, there’s no way to impose such an ordering.</p>

## Applications

<p><strong>Topological sorting is useful in various applications such as</strong></p>

<ul>
<li>Task scheduling where some tasks depend on the completion of others.</li>
<li>Determining the order in which to compile files with dependencies.</li>
</ul>

## Key Concepts of Topological Sort

<ul>
<li><strong>Directed Acyclic Graph (DAG)</strong> · Topological sorting is defined for directed graphs and can only be applied to acyclic graphs (graphs with no cycles).</li>
<li><strong>Order by Dependency</strong> · Vertices are ordered so that each vertex comes after all vertices that it depends on.</li>
</ul>

## Example of Kahn’s Algorithm

<p>Consider the following directed graph.</p>

<figure class="note"><img src="/figures/97.webp" alt="A valid ordering places every prerequisite before its dependents." loading="lazy" decoding="async"><figcaption>A valid ordering places every prerequisite before its dependents.</figcaption></figure>

<p>In order to make sure that [A, B, C, D, E, F] is a valid topological order let's check each edge and make sure that for a directed edge [U, V] that U comes before V in the topological ordering.</p>

<ul>
<li><strong>Edge [A, C]</strong> · this edge is respected since A comes before C</li>
<li><strong>Edge [A, B]</strong> · this edge is respected since A comes before B</li>
<li><strong>Edge [C, E]</strong> · this edge is respected since C comes before E</li>
<li><strong>Edge [B, D]</strong> · this edge is respected since B comes before D</li>
<li><strong>Edge [D, F]</strong> · this edge is respected since D comes before F</li>
<li><strong>Edge [E, F]</strong> · this edge is respected since E comes before F</li>
</ul>

<p>Therefore that is indeed a valid topological ordering.</p>

<p>Of course if this graph had a cycle, coming up with a topological sort would be impossible.</p>

<p>Another thing to mention is that if a graph contains multiple connected components, then it doesn’t matter with connected component we start off with, as long as for each one the topological order is valid. For instance consider the graph below:</p>

<figure class="note"><img src="/figures/98.webp" alt="An independent component G → H can be interleaved with the other vertices." loading="lazy" decoding="async"><figcaption>An independent component G → H can be interleaved with the other vertices.</figcaption></figure>

<p>There are two connected components here, the components starting with node A and the component starting with node B. So a valid topological ordering is [A, B, C, D, E, F, G, H] or we can have the node G component start at the beginning of our order as follows: [G, H, A, B, C, D, E, F]. Either way is fine.</p>

## Algorithms for Topological Sorting

<p><strong>There are two main methods to perform a topological sort DFS and BFS</strong></p>

## 1. Depth-First Search (DFS)-Based Approach

<p><strong>This approach uses DFS to perform a topological sort. It works as follows</strong></p>

<p><strong>Visit All Nodes</strong></p>

<ul>
<li>For each vertex, perform a DFS if it has not been visited.</li>
</ul>

<p><strong>Recursive Processing</strong></p>

<ul>
<li>In the DFS for a vertex v, recursively visit all unvisited adjacent vertices.</li>
<li>After all adjacent vertices of v have been visited, add v to a stack or result list (because v can only come after all vertices it points to).</li>
</ul>

<p><strong>Generate Order</strong></p>

<ul>
<li>Once all vertices have been processed, the stack (or list) will contain the vertices in reverse topological order. Pop elements from the stack to get the topological order.</li>
</ul>

<p><strong>Let’s illustrate this with an example</strong></p>

<figure class="note"><img src="/figures/99.webp" alt="Finishing F, D and B builds the beginning of the reverse order." loading="lazy" decoding="async"><figcaption>Finishing F, D and B builds the beginning of the reverse order.</figcaption></figure>

DFS follows A → B → D → F. Mark each vertex on entry and append it to the output only after exploring its descendants. I finish F, then D, then B. Back at A, the branch through C is still waiting.

<figure class="note"><img src="/figures/100.webp" alt="Finish E, C and A and then reverse the list." loading="lazy" decoding="async"><figcaption>Finish E, C and A and then reverse the list.</figcaption></figure>

<p>So we recursively traverse until there are no more neighbors which brings us to node F again, however since we have already marked it as visited in our hash set, we backtrack to node E. Since this node is not visited and has no more descendants we add it to our result and mark it as visited. This process is repeated for node C, and ultimately until we’re back at node A at which point we have explored all it’s descendants and can add it to our result array.</p>

<p>As seen from above this postorder dfs traversal gives as a result of [F, D, B, E, C, A]. This is definitely not a topological ordering. Since each node is added after all its descendants in the DFS traversal, we effectively get nodes from "end" to "start" in terms of dependencies. For example, if A depends on B, then B is added before A in our stack or list. Thus, if we reverse the order in which nodes are added (or if we pop nodes off a stack in LIFO order), we get a valid topological order.</p>

<p>So by reversing our result we get a valid topological ordering of [A, C, E, B, D, F].</p>

<p>In the illustration above it is shown that we start off very conveniently at node A, however many times we are not given the starting point of a node. However lucky for us we don’t need a starting point for topological sort to get us the correct result. In fact as long as we have a list of all the nodes in the graph we can run dfs on every single node and we will end up with a valid topological ordering.</p>

<p>This is because we’re interested in ordering nodes in such a way that each node appears before its dependent nodes, regardless of where the traversal begins. By running a DFS on every unvisited node in the graph, we ensure that every connected component and every dependency is explored, so we capture the correct order for all nodes without relying on a specific starting point.</p>

<p><strong>Regardless of the order in which we start DFS for each node</strong></p>

<ul>
<li>Dependencies dictate order, not the starting node: Since nodes are added to the order only after their dependencies are fully processed, dependencies are inherently respected.</li>
<li><strong>Global reverse order is consistent</strong> · Reversing the final result after all DFS calls gives the correct topological order because each dependency is respected across components.</li>
</ul>

~~~cpp
void dfs(int node, unordered_set<int>& visit, vector<int>& res,
    unordered_map<int, vector<int>>& adjList){
    // base case
    if(visit.count(node)) return;
    visit.insert(node); // mark as visited
    // post order traversal
    for(auto& n : adjList[node]){
        dfs(n, visit, res, adjList);
    }
    // all descendants explored
    res.push_back(node);
}

// Given a directed acyclic graph, return a valid
// topological ordering of the graph
vector<int> topologicalSortDFS(vector<array<int, 2>> edges, int n){
    unordered_map<int, vector<int>> adjList;
    for(auto& [n1, n2] : edges){
        adjList[n1].push_back(n2);
    }
    vector<int> res;
    unordered_set<int> visit;
    for(int i = 0; i < n; i++){
        dfs(i, visit, res, adjList);
    }
    reverse(res.begin(), res.end());
    return res;
}
~~~

The examples use vertices numbered from zero to n − 1. The first algorithm assumes a DAG.

<p>The implementation above assumes that our graph is acyclic, but what if we weren’t guaranteed that our graph doesn’t contain a cycle, how can we modify our code to check if we detect a cycle. One way to do that is to actually maintain a second hash set to keep track of our path. This would be passed into our dfs function, and right where we insert the current node into our visit hash set, we’d also insert into our path. However before doing this at the top of the dfs function we have a second base case to ensure we don’t run into a cycle which is to check if the current node is in our path, if it is we can return false to indicate that a cycle was found. In order for this to work we need to also backtrack our path at the end of our dfs function by removing the current node from the path.</p>

~~~cpp
bool dfs(int node, unordered_set<int>& visit, unordered_set<int>& path,
    vector<int>& res, unordered_map<int, vector<int>>& adjList){
    // base case
    if(path.count(node)) return false; // cycle exists
    // if already visited, skip
    if(visit.count(node)) return true;

    visit.insert(node); // mark as visited
    path.insert(node); // add to path

    // explore neighbors
    for(auto& n : adjList[node]){
        if(!dfs(n, visit, path, res, adjList))
            return false; // cycle detected
    }

    // all descendants explored
    res.push_back(node);
    // backtrack path
    path.erase(node);

    return true;
}

// Given a directed graph, return a valid
// topological ordering of the graph,
// if it is impossible to do so (cycle found) return empty array
vector<int> topologicalSortDFS(vector<array<int, 2>> edges, int n){
    unordered_map<int, vector<int>> adjList;
    for(auto& [n1, n2] : edges){
        adjList[n1].push_back(n2);
    }
    vector<int> res;
    unordered_set<int> visit;
    unordered_set<int> path; // for cycle detection

    // perform dfs on each node
    for(int i = 0; i < n; i++){
        if(!dfs(i, visit, path, res, adjList))
            return {}; // cycle detected
    }
    // Reverse the result to get the topological order
    reverse(res.begin(), res.end());
    return res;
}
~~~

## 2. Kahn’s Algorithm (BFS-Based Approach)

<p>Kahn’s Algorithm uses a Breadth-First Search (BFS) approach and an in-degree array to perform the topological sort. It is efficient and works as follows:</p>

<p><strong>Compute In-Degree</strong></p>

<ul>
<li>Calculate the in-degree (number of incoming edges) for each vertex. Vertices with an in-degree of 0 have no dependencies.</li>
</ul>

<p><strong>Initialize Queue</strong></p>

<ul>
<li>Add all vertices with an in-degree of 0 to a queue (these vertices can be processed first).</li>
</ul>

<p><strong>Process the Queue</strong></p>

<p><strong>While the queue is not empty</strong></p>

<ul>
<li>Remove a vertex v from the queue and add it to the topological order.</li>
<li>For each adjacent vertex u of v, reduce its in-degree by 1 (removing the “dependency” from v to u).</li>
<li>If u's in-degree becomes 0, add u to the queue.</li>
<li>Repeat until the queue is empty.</li>
</ul>

<p><strong>Check for Cycles</strong></p>

<ul>
<li>If the topological order contains fewer vertices than the graph, a cycle exists (the graph is not a DAG, so a topological sort isn’t possible).</li>
</ul>

~~~cpp
// Given a directed graph, return a valid
// topological ordering of the graph,
// if it is impossible to do so (cycle found) return empty array
vector<int> kahnTopologicalSort(vector<array<int, 2>> edges, int n) {
    vector<int> inDegree(n, 0);
    vector<int> res;
    // build adjacency list
    unordered_map<int, vector<int>> adjList;
    for(auto& [n1, n2] : edges){
        adjList[n1].push_back(n2);
    }
    // calculate indegree for each vertex
    for(int i = 0; i < n; i++){
        for(auto& nei : adjList[i])
            inDegree[nei]++;
    }
    // enqueue all vertices with 0-indegree
    queue<int> q;
    for(int i = 0; i < n; i++){
        if(inDegree[i]==0) q.push(i);
    }
    // run bfs
    while(!q.empty()){
        int node = q.front();
        q.pop();
        res.push_back(node);
        // decrease indegree of neighbors
        for(auto& nei : adjList[node]){
            inDegree[nei]--;
            if(inDegree[nei]==0) q.push(nei);
        }
    }
    // check for cycle
    if(res.size() != n)
        return {};
    return res;
}
~~~

<p>Both BFS and DFS algorithms have a time complexity of O(V+E), where V is the number of vertices and E is the number of edges, because each node and edge is processed once.</p>

<details class="recall"><summary><small>Quick check</small>What if the queue empties with vertices still unprocessed?</summary><p>The remaining graph contains a directed cycle. Every remaining vertex has an unmet prerequisite.</p></details>

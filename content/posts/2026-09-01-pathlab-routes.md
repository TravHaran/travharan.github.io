PathLab — Which route is shorter?
PathLab · Part 5
One triangular obstacle gives BFS and Dijkstra different answers to the same question.

Suppose the robot starts at (0, 0) and the goal is at (10, 0). Put a triangular obstacle between them. The top corner is at (5, 5) and the two lower corners are at (3, −1) and (7, −1).

Which way would you go?

![The orange route goes over the top in two edges. The teal route goes underneath in three.](/art/routes.svg)

## Counting edges

Breadth-first search (BFS) explores the visibility graph one layer at a time. From the start, I can reach the top corner or the lower-left corner in one step. From the top corner, I can already see the goal.

So BFS reaches the goal in **two edges**. The lower route needs three. If I’m counting straight moves, BFS has found the best possible answer.

## Measuring distance

Let’s calculate how far the robot travels. The two upper segments each move 5 units horizontally and 5 vertically. Each has length √50. On the lower route the two sloping segments each have length √10, and the horizontal segment has length 4.

| Route | Edges | Total length |
|---|---|---|
| Upper | 2 | 2√50 ≈ 14.14 |
| Lower | 3 | 2√10 + 4 ≈ 10.32 |

The route with an extra edge saves about 3.82 units of travel. PathLab reports the geometric length even when BFS chooses the route, so I can see the cost of optimizing for hop count.

## What Dijkstra does differently

Dijkstra’s algorithm keeps the best distance it has discovered to each node. When it considers an edge, it checks whether going through the current node would improve the distance to the neighbour. This update is called **relaxation**.

After visiting the lower-left corner, the best known cost to the lower-right corner is √10 + 4 ≈ 7.16. The top corner costs √50 ≈ 7.07, so Dijkstra visits the top corner first and finds a route to the goal costing 14.14.

It’s tempting to stop here. But the goal has only been discovered. When the lower-right corner is expanded, it improves the goal’s cost to 10.32. That’s why I wait until the goal is selected as the unvisited node with the smallest tentative distance.

## What A* knows about the goal

A* adds an estimate of the remaining distance to the cost so far. In PathLab, the estimate is the straight-line distance to the goal. Going around an obstacle can only make that distance longer.

For the top corner the priority is 7.07 + 7.07 ≈ 14.14. For the lower-left corner it’s √10 + √50 ≈ 10.23. A* explores the lower route first and reaches the goal before expanding the top corner.

## Why the estimate works

The straight-line estimate h is **admissible** because it never exceeds the length of the best feasible route. It’s also **consistent**. For any edge from u to v, the triangle inequality gives h(u) ≤ length(u, v) + h(v). Going to v and then straight to the goal can’t beat going straight there from u.

That lets A* finalize a node when it selects it. If I set h to zero everywhere, its priorities reduce to Dijkstra’s.

## What PathLab records

Each undirected edge appears in both nodes’ neighbour lists. BFS uses a first-in, first-out queue and marks nodes when they enter it, so each node enters at most once. With V vertices and E edges, that takes O(V + E) time. PathLab’s Dijkstra and A* implementations scan the remaining nodes for the smallest priority, giving a worst-case search cost of O(V² + E).

All three planners remember a parent for each reached node. BFS keeps the first parent. The weighted searches replace it when a cheaper route turns up. I recover the path by following those links from the goal back to the start and reversing the list. An unreachable goal gives an empty path and infinite cost.

The playback records a node when the planner examines its neighbours. The goal ends the search before that step, so it doesn’t count as an expansion. I also separate graph construction time from search time. Otherwise, testing all the lines of sight can hide a difference in search effort.

That’s the comparison I like to make in PathLab. First look at which route each search returns. Then replay the searches and see which corners they had to visit to find it.

[PathLab theory notes · BFS, Dijkstra and A*](https://github.com/TravHaran/pathlab/tree/main/theory/sections)

---

Previous · [How do you fill a concave polygon?](/blog/pathlab-triangulation/)

Next · [Will the robot fit through the gap?](/blog/pathlab-clearance/)

[All six PathLab articles →](/projects/pathlab/#theory)

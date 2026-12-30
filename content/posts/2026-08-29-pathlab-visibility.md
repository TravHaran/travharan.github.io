PathLab — Can a path touch an obstacle?
PathLab · Part 3
Why a collision test and a visibility test can disagree about the same line.

Draw a square. Pick two adjacent corners and connect them. Now connect two opposite corners.

Neither segment crosses through the middle of a square edge. But one lies along the boundary and the other cuts straight through the obstacle.

![A segment along the top edge stays on the boundary. A diagonal through opposite corners enters the square.](/art/visibility.svg)

This is the example I’d use to explain why PathLab has two different rules for contact.

## The collision rule

In the first phase of PathLab, I treated touching the boundary as a collision. An ordinary segment intersection test catches that contact. There’s still one case it misses. A short segment can sit entirely inside a polygon and never touch an edge.

That’s where the point-in-polygon test comes in. I check the boundary separately, then use the **winding number**. Imagine tracing the polygon once while watching how it wraps around the test point. For a simple polygon, a point strictly inside gets one full turn in either direction. A point outside gets zero.

## The visibility rule

For a visibility graph, I’m modelling the robot as a point. I want to use the corners of obstacles as places where the route can change direction. If touching a corner were always forbidden, I couldn’t connect the graph to any of those corners.

Instead I ask whether any part of the open segment enters the **strict interior** of an obstacle. Under that rule the top edge of the square is valid. The diagonal is still blocked.

## Looking just past a corner

Let the square run from (0, 0) to (2, 2). Starting at (0, 0), we can describe both candidate moves with a parameter t that runs from 0 to 1.

| Move | Position at t | At t = 0.01 |
|---|---|---|
| Along an edge | (2t, 0) | (0.02, 0) |
| Diagonally | (2t, 2t) | (0.02, 0.02) |

The first point is still on the boundary. The second is already inside.

PathLab first rejects proper crossings. When a candidate passes through a vertex, it also samples just before and after that vertex along the segment. At an endpoint, only one side is available. The value 0.01 here is for illustration. The sample spacing matters because a large step can skip a very thin region.

## Building the graph

I add the start, goal and obstacle corners as nodes. With V nodes, there are V(V − 1)/2 unordered pairs. I test each pair once and add an undirected edge for each visible pair. The edge weight is its Euclidean length.

For a segment from A to B, I write P(t) = A + t(B − A). If a vertex lies on the segment, I recover its t using whichever coordinate changes more. That avoids dividing by zero on vertical or horizontal moves. A whole path is valid only if every consecutive pair passes the chosen segment test.

At this stage, a route along an edge has zero clearance. A physical robot has a footprint, so I’d need to account for its size before treating that route as safe to execute.

[PathLab theory notes · Visibility graphs](https://github.com/TravHaran/pathlab/blob/main/theory/sections/visibility_graphs.tex)

---

Previous · [Is the robot inside the polygon?](/blog/pathlab-winding/)

Next · [How do you fill a concave polygon?](/blog/pathlab-triangulation/)

[All six PathLab articles →](/projects/pathlab/#theory)

PathLab — How do you fill a concave polygon?
PathLab · Part 4
Cut an L-shaped obstacle into triangles without accidentally filling the empty corner.

Drawing the outline of an obstacle is straightforward. Join each vertex to the next and close the loop. Filling it is a different problem. If I connect every vertex to the same corner, some of the triangles can spill outside a concave polygon.

![The dashed line from C to E crosses empty space. Cutting off triangle ABC stays inside the L.](/art/ears.svg)

Take this L-shaped obstacle. A is (0, 0), B is (4, 0), C is (4, 1), D is (1, 1), E is (1, 4) and F is (0, 4).

Connecting C to E would fill the missing corner. Connecting A to C gives me a triangle I can safely draw. How do I decide between them?

## Which way am I walking?

The cross product from Part 1 tells me whether a turn is left or right. I also need to know which way the vertices go around the polygon. I get that from the signed area using the shoelace formula.

For each consecutive pair of vertices, I add xᵢyᵢ₊₁ − xᵢ₊₁yᵢ, including the closing edge. Half the sum is the signed area. In coordinates with y pointing up, our L gives +7. Walking in reverse gives −7.

For the counterclockwise order, a left turn is convex. At D the turn is clockwise, so D is a reflex corner. Its interior angle exceeds 180 degrees. That rules out clipping CDE.

## Finding an ear

I look at three consecutive vertices and ask two questions.

1. Is the middle vertex convex for this winding direction?
2. Does the triangle contain any other remaining vertex, including on its boundary?

If the first answer is yes and the second is no, I can clip the ear. For the second test I take the orientation of the query point against each of the triangle’s three directed edges. A mixture of positive and negative signs means the point is outside.

ABC passes both tests. I save the triangle and remove B from the working list. A and C are now neighbours, so I can repeat the process on a smaller polygon.

## A quick check

A simple polygon with six vertices should yield four triangles. Each clip removes one vertex, and the last three vertices form the final triangle. In general that gives **n − 2 triangles**.

For this example one valid set is ABC, ACD, ADF and DEF. Their areas are 2, 1.5, 2 and 1.5. They add up to 7, the area we computed before cutting anything.

PathLab uses these triangles to fill the obstacle on screen. The planner still uses the original boundary. Otherwise a diagonal introduced just for drawing could turn into a wall.

[Read the ear-clipping code](https://github.com/TravHaran/pathlab/blob/main/src/geometry/Triangulation.cpp)

---

Previous · [Can a path touch an obstacle?](/blog/pathlab-visibility/)

Next · [Which route is shorter?](/blog/pathlab-routes/)

[All six PathLab articles →](/projects/pathlab/#theory)

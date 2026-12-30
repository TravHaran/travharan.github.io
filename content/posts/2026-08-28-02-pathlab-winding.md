PathLab — Is the robot inside the polygon?
PathLab · Part 2
Count directed crossings to distinguish the inside of an obstacle from a gap in its outline.

Suppose the robot is at (4, 3). The obstacle extends from x = 0 to 6 and from y = 0 to 5. Is the robot inside?

That depends on the shape. Cut a notch into the top of the rectangle, from x = 3 to 5, down to y = 2. The point is still inside the bounding box, but now it sits in free space.

![The ray from P crosses three edges. The ray from Q in the notch crosses two.](/art/winding.svg)

## Trace the boundary

I start at the bottom-left corner and walk counterclockwise around the polygon. Imagine a horizontal ray pointing right from the query point. Every time an edge crosses the ray going up, I add one. Going down, I subtract one.

For **P = (1, 3)**, the right wall adds one, the right side of the notch subtracts one, and the left side of the notch adds one. The winding number is 1.

For **Q = (4, 3)**, only the first two crossings are to its right. They cancel. The winding number is 0.

Reversing the order of the vertices flips the signs. That’s why I check whether the winding number is nonzero. Either direction around a simple polygon works.

## What if the ray hits a vertex?

Counting both edges that meet at a vertex can count a single crossing twice. PathLab includes the lower endpoint of each edge in the test and excludes the upper one. Horizontal edges never pass this test.

For an edge from A to B and a query point q, I use the orientation test from Part 1 to decide whether the crossing lies to the right.

- If A.y ≤ q.y < B.y and orient(A, B, q) > 0, add one.
- If B.y ≤ q.y < A.y and orient(A, B, q) < 0, subtract one.

The signs reverse because I’m facing the opposite way on a downward edge. There’s no need to calculate the actual intersection coordinates.

## What if the robot is on the wall?

Try (3, 3). It lies on the left edge of the notch. I check whether the point lies on a boundary segment separately, so the caller can distinguish boundary contact from strict containment.

One pass over n edges takes O(n) time and a constant amount of extra space. This also catches a collision that edge crossings alone miss. Put both ends of a short move inside the filled region and it can collide without ever crossing the boundary.

[See the winding-number implementation](https://github.com/TravHaran/pathlab/blob/main/src/geometry/Geometry.cpp)

---

Previous · [Do these two segments cross?](/blog/pathlab-crossings/)

Next · [Can a path touch an obstacle?](/blog/pathlab-visibility/)

[All six PathLab articles →](/projects/pathlab/#theory)

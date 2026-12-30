PathLab — Will the robot fit through the gap?
PathLab · Part 6
What changes when the robot has a radius, and why two safe waypoints can still make an unsafe move.

Draw two walls ten units apart. A point can travel down the middle. What about a circular robot with radius five?

Its centre is five units from either wall. Both sides touch. In PathLab’s positive-radius planner, touching counts as a collision, so that route fails. At radius four the same centreline leaves one unit of space on each side.

![A radius-four disk fits between walls ten units apart. A radius-five disk touches both walls.](/art/clearance.svg)

## Move the problem to the obstacles

If I mark every possible centre position within distance r of a filled obstacle, I get the obstacle expanded by a disk of radius r. This is a **Minkowski sum**. I can now think about moving a point around this larger forbidden region.

PathLab uses this idea without having to construct the entire expanded outline. It proposes waypoints near that outline and checks the distance of each move against the original polygons.

## How close does a move come to a wall?

Let the movement run from A = (0, 0) to B = (6, 0), with an obstacle corner P = (3, 2). Both endpoints are √13 units from P, but halfway through the move the distance drops to 2. For radius 3, testing only the endpoints would miss the collision.

To find the closest point, project P onto the line in the direction d = B − A.

    t = ((P − A) · d) / (d · d)
    t = clamp(t, 0, 1)
    closest = A + t d

Here t = 18/36 = 0.5. Clamping handles projections that fall beyond either endpoint. When A and B coincide, I just measure the distance to A.

For two segments, the distance is zero if they intersect. Otherwise I take the smallest of the four endpoint-to-opposite-segment distances. For a filled polygon I also check containment, then take the minimum over its edges. A move passes only if its distance from **every** obstacle is strictly greater than r. That takes linear time in the total number of obstacle edges per move.

## Why a rounded corner needs extra room

Imagine placing two points on a circular arc and connecting them with a straight segment. The chord cuts inside the circle. Even samples slightly outside the circle can leave too little room halfway between them.

For two samples at distance R from a corner and angular separation θ, the chord midpoint is R cos(θ/2) from the corner. Solving for R gives the placement rule I use in PathLab.

**R = (r + ε) / cos(θ/2)**

The implementation limits each angular step to 15 degrees and adds a small positive margin ε. At an inward corner it intersects the two outward-shifted edge lines instead. The polygon’s winding tells me which way the outward normals point.

## What the result guarantees

I discard unsafe start or goal positions, check every proposed waypoint against all the obstacles, and test every candidate edge over its entire length. That last step matters when the expanded regions of two obstacles overlap.

The search algorithms can now run on the resulting weighted graph. Dijkstra and A* find a shortest route **on that graph**. Sampling only finitely many points around the obstacles means a better continuous path could exist, or the graph might miss a passage entirely.

At radius zero, PathLab switches back to the original visibility graph from Part 3, where boundary travel is allowed. Increasing the radius changes which routes are possible even if the clearance overlay is hidden.

[Distance calculations](https://github.com/TravHaran/pathlab/blob/main/src/geometry/Clearance.cpp) · [Offset samples](https://github.com/TravHaran/pathlab/blob/main/src/geometry/OffsetWaypoints.cpp) · [Graph construction](https://github.com/TravHaran/pathlab/blob/main/src/graph/ClearanceVisibilityGraph.cpp)

---

Previous · [Which route is shorter?](/blog/pathlab-routes/)

[All six PathLab articles →](/projects/pathlab/#theory)

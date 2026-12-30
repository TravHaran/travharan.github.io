PathLab
Motion planning
C++ · SFML
pathlab
art/pathlab.svg
Compare how three search algorithms navigate the same field of polygonal obstacles.

I built PathLab to see where a planner spends its time. Two searches can return the same path and still explore very different parts of a map.

![PathLab running a search in the interactive planner](https://raw.githubusercontent.com/TravHaran/pathlab/91882dc11d766a63e404f2f5f312b6a8aa290d79/assets/media/pathlab-demo.gif)

## Turning geometry into a graph

Start with a robot represented by a point. Add the start, goal and obstacle corners as vertices. Connect two vertices if the segment between them is clear. That last test is where geometry matters. A path may touch a corner, but it can't cut through an obstacle's interior.

## What to try

Run BFS, Dijkstra and A* without moving the endpoints. Compare the path lengths, then replay the expansions. BFS minimizes the number of edges. Dijkstra accounts for their lengths. A* also uses the straight-line distance remaining to the goal to prioritize its search.

## Planning with clearance

Increase the robot radius and compare the same routes. PathLab samples waypoints around obstacle corners and checks the full length of each proposed edge against every obstacle. A gap that worked for a point can disappear for a disk.

## Next experiment

I want to add a rapidly exploring random tree (RRT). The interesting interface question is how to show the tree growing toward samples alongside the existing playback of searches on a fixed graph.

[Read the design note →](/blog/replaying-rrt/)

## From the theory notebook {#theory}

1. [Do these two segments cross?](/blog/pathlab-crossings/)
2. [Is the robot inside the polygon?](/blog/pathlab-winding/)
3. [Can a path touch an obstacle?](/blog/pathlab-visibility/)
4. [How do you fill a concave polygon?](/blog/pathlab-triangulation/)
5. [Which route is shorter?](/blog/pathlab-routes/)
6. [Will the robot fit through the gap?](/blog/pathlab-clearance/)

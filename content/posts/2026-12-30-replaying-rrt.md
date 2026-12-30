PathLab — How should we replay a growing tree?
Motion planning
A design note on adding RRT to a visualizer built around graph search.

When I pause A* in PathLab, I can point to a node on the screen and ask why the algorithm expanded it. I want to be able to ask the same question about a branch in a rapidly exploring random tree.

## What changes with RRT?

In the visibility graph demos, the graph exists before the search begins. I can draw every edge in grey and highlight the ones the planner explores.

With RRT, the planner constructs the tree as it runs. Imagine a sample on the far side of a wall. The planner finds the nearest tree node and takes a limited step toward the sample. If that short segment crosses the wall, it rejects the step. In a replay that only draws accepted edges, the entire attempt disappears.

## The frame I want to see

I'd show the sample as a small cross, highlight its nearest node, and draw the proposed step as a dashed segment. On rejection, the segment would flash at the obstacle before fading. On acceptance, it would become a permanent edge.

That gives me a concrete design for the event log. Each attempt needs the sample, the parent node, the proposed endpoint and the collision result. I can then scrub through recorded events without asking the planner to sample again.

## A first test

I'll put two rooms on the map with a narrow doorway between them. If the tree stalls, I want the replay to tell me whether samples rarely land near the opening or whether promising attempts keep colliding with the frame. Those observations would lead me to different experiments.

[Explore PathLab →](/projects/pathlab/)

PathLab — Do these two segments cross?
PathLab · Part 1
A left turn, a right turn and the four tests behind segment intersection.

Suppose I draw a line from the robot to its goal. There’s a wall somewhere in between. How do I tell whether the line actually crosses the wall?

In PathLab, the proposed move and the wall are both line segments. I’ll call them AB and CD. Let’s start with a simpler question. If I stand at A facing B, which side of me is C on?

![C and D lie on opposite sides of the horizontal segment AB. Only the first wall crosses the proposed move.](/art/crossings.svg)

## Left, right or straight ahead?

Take A = (0, 0) and B = (4, 0). If C = (2, 2), it’s on my left. If D = (2, −2), it’s on my right. This is easy to see when I’m facing along the positive x-axis. What happens when AB is tilted?

I use the signed 2D cross product of the vectors AB and AC.

    orient(A, B, C) =
        (Bx − Ax)(Cy − Ay) − (By − Ay)(Cx − Ax)

With y increasing upward, a positive result means left, a negative result means right, and zero means the points are collinear. For our two points, the results are 4 × 2 = **8** and 4 × (−2) = **−8**.

There’s a nice geometric interpretation here. The magnitude is the area of the parallelogram spanned by AB and AC. Half of it gives the area of triangle ABC. In our example, that’s 4 square units.

## Why do the test twice?

Move the wall from x = 2 to x = 6. Its endpoints are still on opposite sides of the line through AB. Yet the robot stops at x = 4, two units short of the wall.

The first test only tells me that CD crosses the infinite line through AB. So I turn around and ask the same question from the wall’s perspective.

1. Are C and D on strictly opposite sides of the line through AB?
2. Are A and B on strictly opposite sides of the line through CD?

If both answers are yes, the two segments cross through their interiors. That’s a **proper intersection**, and it takes four orientation tests regardless of how long the segments are.

## What happens when the answer is zero?

A point can lie on the line through AB and still be beyond B. For a collinear point, I also check that both coordinates lie within the segment’s bounds. This lets me detect an endpoint touching the segment or two collinear segments overlapping.

PathLab uses a small tolerance in some collinearity checks because the coordinates are floating-point values. That helps in interactive scenes, though a fixed tolerance won’t work equally well at every scale.

Now suppose the robot’s path touches the very tip of a wall. Should the planner reject it? The answer depends on what I’m building with this test.

[PathLab theory notes · Orientation and segment intersection](https://github.com/TravHaran/pathlab/tree/main/theory/sections)

---

Next · [Is the robot inside the polygon?](/blog/pathlab-winding/)

[All six PathLab articles →](/projects/pathlab/#theory)

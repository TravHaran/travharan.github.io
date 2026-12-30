Robot Arm Simulator
Robotics
C++ · OpenGL · Eigen
RoboArmSimulator
art/arm.svg
Explore forward and inverse kinematics by moving the joints of a simulated robot arm.

While working on robotic motion planning at the University of Windsor, I built a six-degree-of-freedom arm simulator. I wanted to see how a change in one joint affects the position of the tool.

## From joints to the tool

The simulator describes each link with Denavit–Hartenberg parameters. Multiplying the transformations along the chain gives the pose of the tool in world coordinates. The ImGui controls let me change the geometry or joint angles while watching the OpenGL model update.

## Going the other way

Right-clicking sets a target for the numerical inverse kinematics solver. One useful test is to choose a point near the edge of the workspace. As the arm straightens, some directions of motion become harder to produce. The Jacobian relates joint rates to the tool's linear and angular velocity, which makes it a useful way to study that behaviour.

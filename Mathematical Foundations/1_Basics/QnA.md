# Conceptual Q&A: Mathematics in Robotics and AI

**Questions**

1. [How are functions used in robot kinematics?](#q1-how-are-functions-used-in-robot-kinematics)
2. [How does a neural network represent a mathematical function?](#q2-how-does-a-neural-network-represent-a-mathematical-function)
3. [Why do optimization algorithms require objective functions?](#q3-why-do-optimization-algorithms-require-objective-functions)
4. [Why are multivariable functions important in robotics?](#q4-why-are-multivariable-functions-important-in-robotics)
5. [Why is domain restriction important in engineering?](#q5-why-is-domain-restriction-important-in-engineering)
6. [What is the difference between a 2D and a 3D coordinate system?](#q6-what-is-the-difference-between-a-2d-and-a-3d-coordinate-system)
7. [What does the slope of a position-time graph represent?](#q7-what-does-the-slope-of-a-position-time-graph-represent)
8. [What does a negative slope indicate?](#q8-what-does-a-negative-slope-indicate)
9. [What is the difference between a local minimum and a global minimum?](#q9-what-is-the-difference-between-a-local-minimum-and-a-global-minimum)
10. [Why are contour plots useful in optimization?](#q10-why-are-contour-plots-useful-in-optimization)
11. [Which graph would you use to study sensor noise distribution?](#q11-which-graph-would-you-use-to-study-sensor-noise-distribution)
12. [What is the difference between a world frame and a robot base frame?](#q12-what-is-the-difference-between-a-world-frame-and-a-robot-base-frame)

Math is written with `$ ... $` and `$$ ... $$`, so view this file in a Markdown viewer with LaTeX support (GitHub, VS Code, Obsidian, Typora).

---

## Q1. How are functions used in robot kinematics?

Functions describe the relationship between the movement of a robot's joints and the position and orientation of its end-effector (such as a robotic hand or gripper).

- **Forward kinematics:** calculates the end-effector position from given joint angles. For the two-link arm, $(\theta_1,\theta_2)\mapsto(x,y)$ is a function built from sines and cosines (`Codes_and_problems.md`, section 2.5).
- **Inverse kinematics:** calculates the joint angles required to reach a desired position. This is the inverse relationship, and it may have several solutions (such as elbow-up and elbow-down) or none if the target is out of reach.
- **Motion control:** uses mathematical functions of time, such as $\theta(t)$, to plan and control robot movements. Their derivatives give joint velocities and accelerations.

## Q2. How does a neural network represent a mathematical function?

A neural network represents a mathematical function by learning the relationship between inputs and outputs using interconnected artificial neurons.

1. Inputs are received by the **input layer**.
2. **Weights and biases** process the input values: each neuron computes $z=\mathbf{w}\cdot\mathbf{x}+b$.
3. **Activation functions** (ReLU, sigmoid, tanh) introduce non-linearity.
4. The **output layer** produces the final result.

Overall, the network is a composite function, $f(\mathbf{x})=f_3(f_2(f_1(\mathbf{x})))$ (compare composite functions in Problem 4 of `Codes_and_problems.md`). Training adjusts the weights and biases so that this function matches the data. Without the non-linear activations, the whole stack would collapse into a single linear function.

## Q3. Why do optimization algorithms require objective functions?

Optimization algorithms require objective functions because they provide a **mathematical measure of how good or bad a solution is**. The objective function helps an algorithm find the best possible solution by minimizing or maximizing a particular quantity.

Without it the algorithm has no way to compare two candidate solutions or to know which direction to move. In Case Study 1 (`Case_Study.md`), $J(x)=x^2-8x+20$ is the objective, and the algorithm's job is to find the $x$ that makes it smallest. In machine learning the objective is the loss; in robotics it may be energy, time or tracking error.

## Q4. Why are multivariable functions important in robotics?

Multivariable functions are important in robotics because robot movements and operations depend on **several variables simultaneously**. These variables may include:

- joint angles,
- position and orientation,
- velocity and acceleration,
- force and torque,
- time.

For example, the kinetic energy $E(m,v)=\tfrac12mv^2$ (Problem 7 in `Codes_and_problems.md`) depends on both mass and velocity, and the end-effector position depends on every joint angle at once.

## Q5. Why is domain restriction important in engineering?

Domain restriction is important in engineering because mathematical functions may produce results that are **not physically possible or meaningful** in real-world systems. Restricting the domain ensures that calculations remain within **safe and practical operating limits**.

Examples: time cannot be negative; a joint angle is limited to its mechanical range (say $0^\circ$ to $180^\circ$); a motor current must stay below its rated value; $\sqrt{x}$ and $1/x$ are undefined for some $x$. In Case Study 1 (`Case_Study.md`), the mathematical minimum $x=4$ is only usable if 4 lies within the actuator's allowed range.

## Q6. What is the difference between a 2D and a 3D coordinate system?

A **2D** system locates a point with two numbers $(x,y)$ on a plane; a **3D** system adds a third axis and uses $(x,y,z)$ in space.

| | 2D | 3D |
|---|---|---|
| Axes | $x,\,y$ | $x,\,y,\,z$ |
| Position | $(x,y)$ | $(x,y,z)$ |
| Orientation | one angle $\theta$ | three angles (roll, pitch, yaw), a rotation matrix or a quaternion |
| Distance | $\sqrt{\Delta x^2+\Delta y^2}$ | $\sqrt{\Delta x^2+\Delta y^2+\Delta z^2}$ |
| Typical robot | Wheeled robot on a floor, planar two-link arm | Drone, humanoid, industrial arm, underwater vehicle |

3D systems are usually right-handed ($x\times y=z$). Moving from 2D to 3D makes orientation much more complex, since rotations in 3D do not commute.

## Q7. What does the slope of a position-time graph represent?

The slope represents **velocity**:

$$
\text{slope}=\frac{\Delta s}{\Delta t}=v
$$

A steeper line means a faster robot; a horizontal line means the robot is stationary. A straight line means constant velocity (Robot A in Case Study 2, `Case_Study.md`); a curve means the velocity is changing, and the slope of the tangent at a point is the instantaneous velocity, $v=ds/dt$. In Problem 9 of `Codes_and_problems.md` the slope is $(50-10)/5=8$ m/s. By the same logic, the slope of a velocity-time graph is acceleration.

## Q8. What does a negative slope indicate?

On a **position-time graph**, a negative slope means the position is **decreasing**: the robot is moving in the negative direction (for example backward, or back toward the origin). A robot going from 10 m to 4 m in 3 s has a slope of $-2$ m/s.

On a **velocity-time graph**, a negative slope means negative acceleration: the robot is slowing down (if it is moving forward) or speeding up in the negative direction. More generally, a negative slope means the quantity on the vertical axis decreases as the horizontal quantity increases. In optimization, a negative slope of the cost means the cost is still falling, so moving further in that direction keeps improving the solution.

## Q9. What is the difference between a local minimum and a global minimum?

- A **local minimum** is a point whose function value is lowest *in its immediate neighbourhood*, but there may be lower values elsewhere.
- A **global minimum** is the lowest value of the function over its *entire domain*.

Example: $f(x)=x^4-3x^2+x$ has two valleys. The deeper one at $x\approx-1.30$ has $f\approx-3.51$ (the global minimum); the shallower one at $x\approx1.13$ has $f\approx-1.07$ (only a local minimum). An algorithm that starts near $x=1$ and moves downhill gets stuck in the local minimum.

For a simple convex function such as $J(x)=x^2-8x+20$, there is only one minimum, so local and global coincide. Robotics and deep learning often have non-convex costs (a path planner trapped behind an obstacle, inverse kinematics with several solutions, neural-network loss surfaces). Common remedies are multiple random restarts, momentum, noisy updates (SGD) and global methods such as simulated annealing.

## Q10. Why are contour plots useful in optimization?

A contour plot shows the cost function of **two variables** as a 2D map of level curves: every point on a curve has the same cost. This makes a 3D surface easy to read on paper.

- **Locating minima:** the minimum sits at the centre of the closed contours.
- **Steepness:** closely spaced contours mean a steep slope; widely spaced contours mean a flat region.
- **Shape of the problem:** circular contours are easy to optimize; long narrow ellipses indicate a poorly conditioned problem where gradient descent zig-zags.
- **Gradient direction:** the gradient is perpendicular to the contour lines, pointing uphill. Moving opposite to it is steepest descent.
- **Spotting trouble:** multiple minima, ridges and saddle points are visible at a glance.
- **Tracking the optimizer:** the path of an algorithm can be drawn on top of the contours.

> **🤖 Example:** the cost of a two-joint arm as a function of $(\theta_1,\theta_2)$, as in the contour plot of $J(a,b)=a^2+2b^2$ in section 2.4 of `Codes_and_problems.md`.

## Q11. Which graph would you use to study sensor noise distribution?

A **histogram**, ideally with a fitted normal (Gaussian) curve or a kernel density estimate overlaid. It shows how often each noise value occurs, revealing the mean (bias), the spread (standard deviation), the shape (symmetric, skewed, heavy-tailed) and outliers.

Useful companions:

- a **Q-Q plot** to check how closely the noise follows a Gaussian,
- a **box plot** to highlight outliers,
- a **time-series plot** of the error to check for drift or a changing noise level over time.

## Q12. What is the difference between a world frame and a robot base frame?

- The **world frame** (global or map frame) is a fixed reference attached to the environment. It does not move, and all robots, objects and maps can be located in it.
- The **robot base frame** is attached to the robot itself (for an arm, its mounting point; for a mobile robot, its body centre). It **moves and rotates with the robot**, and sensor measurements are typically expressed in it ("the obstacle is 1 m ahead").

The pose of the robot (its position and orientation) is exactly the transformation between the two frames. To convert a point from the base frame to the world frame, rotate and translate:

$$
\mathbf{p}_{world}=R\,\mathbf{p}_{base}+\mathbf{t}
$$

**Example.** A robot at world position $(2,3)$ facing $90^\circ$ (along world $+y$) sees an obstacle $1$ m ahead, so $\mathbf{p}_{base}=(1,0)$. The rotation by $90^\circ$ turns $(1,0)$ into $(0,1)$, and adding the robot's position gives

$$
\mathbf{p}_{world}=(0,1)+(2,3)=(2,4)
$$

Planning is usually done in the world frame, while sensing and joint control are done in the base (or sensor) frame, so robots constantly convert between frames.
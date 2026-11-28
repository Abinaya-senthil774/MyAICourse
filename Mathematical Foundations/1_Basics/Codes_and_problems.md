## Solve these manually.

### Problem 1 – Function evaluation

Given:
\[
f(x)=3x^2-4x+2
\]

Calculate:
- \(f(0)\)
- \(f(1)\)
- \(f(2)\)
- \(f(-2)\)

### Problem 2 – Domain and range

Find the domain and range of:
\[
f(x)=x^2+4
\]

### Problem 3 – Inverse function

Find the inverse of:
\[
f(x)=5x-10
\]

Verify your answer.

### Problem 4 – Composite functions

Given:
\[
f(x)=2x+3
\]

\[
g(x)=x^2
\]

Calculate:
- \(f(g(x))\)
- \(g(f(x))\)
- Both expressions when \(x=2\).
### Problem 5 – Quadratic optimization

Find the minimum value of:
\[
J(x)=3x^2-12x+18
\]

### Problem 6 – Trigonometric application

A robotic arm has a link length of 3 metres and an angle of 60° relative to the horizontal.

Calculate its horizontal and vertical coordinates.

### Problem 7 – Multivariable function

Given:
\[
E(m,v)=\frac12mv^2
\]

Calculate energy when:
\[
m=15kg,\quad v=4m/s
\]

What happens if velocity increases to 8 m/s while mass stays constant?

### Problem 8: Coordinate geometry

A robot moves from:
\[
P=(2,3)
\]

to:
\[
Q=(8,11)
\]

Calculate:
- Change in X.
- Change in Y.
- Straight-line displacement.

### Problem 9: Slope

A robot travels from 10 metres to 50 metres in 5 seconds.

Calculate its average velocity.

Problem 3: Intercepts

Find the X and Y intercepts of:
\[
y=3x-12
\]

### Problem 10: Optimization

Find the minimum value of:
\[
J(x)=x^2+6x+9
\]

Hint: Factorize the equation.

### Problem 11: Robotics trajectory

A robot follows:
\[
x(t)=2t
\]

\[
y(t)=t^2
\]

Calculate its coordinates at \(t=3\) seconds.

### Problem 12: Angle conversion

Convert 135° into radians.

### Problem 13: Trigonometry

A right-angled triangle has:
- Opposite side = 6 cm.
- Adjacent side = 8 cm.
Calculate:
- Hypotenuse.
- Sine.
- Cosine.
- Tangent.

### Problem 14: Single-link robot

A robotic arm has a link length of 10 cm and rotates at 60°.

Calculate the X and Y coordinates of its end-effector.

Problem 7: Two-link robot

Given:
\[
L_1=5,\quad L_2=4
\]

\[
\theta_1=0^\circ,\quad \theta_2=90^\circ
\]

Calculate the end-effector position.

## Code
### Function calculator
Create function_calculator.py.

Your program should:
- Accept an input from the user.
- Evaluate a linear function.
- Evaluate a quadratic function.
- Evaluate an exponential function.
- Evaluate a trigonometric function.
- Display the results.

### Function visualizer
Create function_visualizer.py.

Plot these four functions:
\[
f(x)=2x+3
\]

\[
g(x)=x^2-4x+3
\]

\[
h(x)=2^x
\]

\[
p(x)=\sin(x)
\]

Your graphs must have:
- Appropriate titles.
- X-axis and Y-axis labels.
- Legends.
- Grid lines.
- Clearly visible axes.
Plot them in separate graphs or subplots rather than forcing all four onto one scale.

### Robotics application
Create robot_motion_model.py.

Use:
\[
s(t)=2t^2+3t
\]

Your program should:
1. Generate time values from 0 to 10 seconds.
2. Calculate the robot's position.
3. Calculate its analytical velocity using the derived formula.
4. Plot position against time.
5. Plot velocity against time.
6. Print the position and velocity at 5 seconds.

### Using python 
Calculate distance between two points.
1. Understand coordinate frames in robotics.
2. Calculate and interpret slope.
3. Identify intercepts and asymptotes.
4. Recognize increasing, decreasing and constant functions.
5. Identify maximum and minimum points.
6. Select appropriate graph types.
7. Interpret 3D surfaces and contour plots.
8. Use NumPy and Matplotlib to visualize robot movement.

### Using python 
Calculate a single-link robot's end-effector position.
1.  Implement forward kinematics for a two-link robotic arm.
2. Visualize the robotic arm at five different joint configurations.

## Case study – Solving a system of motor inputs
Imagine a robot that needs to achieve two independent motion requirements.

The relationship between two control inputs \(u_1,u_2\) and the required outputs is:
\[
2u_1+u_2=10
\]

\[
u_1+3u_2=15
\]

This can represent a simplified linear model of a system where the control inputs contribute to two measured outputs.

We represent it as:
\[
AX=B
\]

The solution is:
\[
u_1=3,\quad u_2=4
\]

This tells us which control-input combination satisfies both equations.

However, an important engineering distinction:

Real differential-drive robots usually have specific relationships between wheel speeds and linear/angular velocity. We will derive those equations in the robotics kinematics module. Today's example is a general linear system, not a complete physical motor model.
What if the system becomes singular?
Suppose the two equations become:
\[
2u_1+4u_2=10
\]

\[
u_1+2u_2=5
\]

The second equation is simply half of the first.

There are infinitely many solutions.

The system cannot uniquely determine both inputs.

This is the practical meaning of a rank-deficient system.
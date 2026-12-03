# Foundation Bridge Lesson
## Learning path

1. Mathematics as a language for describing real systems
2. Numbers, variables, constants, and algebraic expressions
3. Operations, equations, and rearranging unknowns
4. Inequalities, uncertainty, constraints, and units
5. Linear and quadratic equations
6. Simultaneous equations and systems of equations
7. Mathematical modelling: from a physical system to equations
8. Functions, input-output relationships, and function families
9. Graphs, coordinate systems, and reference frames
10. From plotted data to vectors and matrices
11. The boundary between Linear Algebra, Calculus, and Optimization
12. Readiness check: the first Linear Algebra question


## 1. What is mathematics?

Mathematics is a language for describing quantities, relationships, patterns, and changes in the real world. It represents these ideas using numbers, symbols, variables, equations, functions, and graphs.

For example, the position of a robot, the temperature of a furnace, the force applied to a component, and the speed of a motor are different physical quantities. Mathematics gives us a compact way to represent each quantity and describe how one quantity depends on another.

A mathematical model is useful because it allows us to:
- represent a physical system in a precise form;
- identify relationships between quantities;
- calculate unknown values;
- predict how a system may behave under different conditions; and
- compare a prediction with real measurements.

Mathematics does not replace physical understanding. A model is only useful when its assumptions, variables, units, and results make sense for the physical system.

### A running example: a robot moving along a straight line

Suppose a robot moves along a straight track. We may need to describe:
- its position \(x\);
- the time \(t\);
- its velocity \(v\); and
- its acceleration \(a\).

Instead of describing the motion only in words, we can define variables and construct equations that relate these quantities.

**Connecting question:** Before writing an equation for the robot, what information must we identify? We first need to decide what quantities exist, which are known, which are unknown, and how they are measured.

---

## 2. Numbers, variables, and constants

### 2.1 Numbers

Numbers represent quantities. Depending on the problem, we may use different number systems:

- **Real numbers:** quantities such as length, time, mass, and temperature (within the chosen measurement model).
- **Imaginary numbers:** numbers involving the imaginary unit \(i\), where \(i^2=-1\).
- **Complex numbers:** numbers of the form \(a+bi\), combining real and imaginary parts.

Real-world engineering measurements are often represented by real numbers. Complex numbers are also useful in engineering, for example when analysing alternating-current circuits, vibration, and frequency response.

### 2.2 Variables and constants

A **variable** is a symbol representing a quantity that may change or whose value is not yet known.

A **constant** is a quantity treated as fixed within a particular model or calculation.

For the robot example:
- \(t\) may represent changing time;
- \(x\) may represent the robot's position;
- \(v\) may be an unknown or a fixed velocity, depending on the model;
- \(g\) may be treated as a constant gravitational acceleration in a particular calculation.

Whether a symbol is a variable or constant depends on the model and the question being asked.

### 2.3 Why this matters

A mathematical expression is built by combining numbers, variables, and constants. If we do not define what each symbol means, an equation has no clear physical interpretation.

**Connecting question:** Once quantities are represented by symbols, how do we express a relationship between them? We combine them using mathematical operations.

---

## 3. Algebraic expressions and operations

Algebra represents unknown or changing quantities using variables. An **algebraic expression** combines variables, constants, and mathematical operations.

For example,

\[
3x+5
\]

contains:
- terms: \(3x\) and \(5\);
- variable: \(x\);
- coefficient of \(x\): \(3\); and
- constant term: \(5\).

A term is a part of an expression separated by addition or subtraction. A coefficient is the numerical factor multiplying a variable.

### 3.1 Operations and algebraic laws

Expressions are manipulated using arithmetic operations and algebraic laws.

- **Commutative law:** the order can be changed for addition and multiplication, such as \(a+b=b+a\).
- **Associative law:** grouping can be changed for addition and multiplication, such as \((a+b)+c=a+(b+c)\).
- **Distributive law:** multiplication can be distributed over addition, such as \(a(b+c)=ab+ac\).

Like terms have the same variable part and can be combined. For example,

\[
3x+2x=5x.
\]

Unlike terms cannot generally be combined by simply adding their coefficients. For example, \(3x+2y\) remains \(3x+2y\).

Factorization rewrites an expression as a product. For example,

\[
x^2-5x+6=(x-2)(x-3).
\]

When a factored expression is set equal to zero, its factors can help us find the roots or solutions.

**Clarification:** Roots are values of a variable that make an equation or function equal to zero. They are not generally called “polar values”; polar coordinates are a separate way of representing points using radius and angle.

### 3.2 Why algebra is important for engineering

Algebra lets us rearrange a relationship to isolate an unknown. If

\[
d=vt,
\]

then, provided \(v\ne0\),

\[
v=\frac{d}{t}, \qquad t=\frac{d}{v}.
\]

The physical relationship has not changed; we have simply rearranged it to calculate a different quantity.

**Connecting question:** If two expressions are stated to have the same value, what mathematical object do we obtain? An equation.

---

## 4. Equations and solving for unknowns

An **equation** states that two expressions are equal. For example,

\[
2x+4=10.
\]

Solving the equation means finding the value or values of \(x\) that make the equality true. Here, \(x=3\).

Equations can be rearranged to isolate an unknown and interpret the relationship between quantities. Depending on their form, equations may be linear, quadratic, polynomial, rational, logarithmic, trigonometric, exponential, or nonlinear in other ways.

### 4.1 Why rearrangement matters

In engineering, a formula is rarely used in only one arrangement. A motion equation may be rearranged to calculate time, distance, or velocity, depending on which quantities are known.

The rearrangement must preserve equality. Whatever operation is applied to one side of an equation must also be applied to the other side.

**Connecting question:** Real systems do not always operate at one exact value. How can mathematics represent a permitted range rather than a single value? This leads to inequalities and constraints.

---

## 5. Inequalities, uncertainty, constraints, and units

### 5.1 Inequalities

An equation describes equality. An inequality describes a relationship such as:

\[
x<5,\qquad x\geq0,\qquad 2\leq t\leq8.
\]

In a real system, a quantity may be restricted to a range. For example, a robot joint may be allowed to rotate only within a specified angular range.

### 5.2 Constraints

A **constraint** is a mathematical condition that a solution must satisfy. Constraints can represent:
- physical limits, such as maximum joint angle;
- operating limits, such as maximum motor speed;
- geometric conditions, such as a robot end-effector remaining inside a workspace; and
- resource limits, such as available energy or time.

Uncertainty means that a measured or modelled quantity may not be known exactly. A measurement may be represented by an estimated value and an uncertainty range. Constraints help describe which values are permitted, but constraints alone do not automatically produce an optimum.

### 5.3 Connection to optimization

An optimization problem combines:
1. an **objective** to minimize or maximize; and
2. constraints that define the feasible solutions.

For example, a robot trajectory may be designed to minimize travel time or energy while respecting joint limits and obstacle constraints. Optimization is the mathematical area that studies how to select the best feasible solution.

### 5.4 Dimensional consistency and SI units

Equations must be dimensionally consistent. Quantities being added or equated must have compatible dimensions.

For example, in

\[
d=vt,
\]

velocity has units of metres per second and time has units of seconds, so \(vt\) has units of metres, matching distance.

The International System of Units (SI) provides standard units such as metre (m), second (s), kilogram (kg), and kelvin (K). Units are not decorative labels: they are essential for interpreting and checking engineering equations.

**Connecting question:** If an unknown appears only to the first power in an equation, what special class of equation do we have? A linear equation.

---

## 6. Linear and quadratic equations

### 6.1 Linear equations

A linear equation has variables only to the first power and no products of variables. In two variables, a typical form is

\[
ax+by=c.
\]

Its graph is a straight line, provided the equation represents a non-degenerate line.

A simple example is

\[
2x+3y=12.
\]

There are many pairs \((x,y)\) that satisfy this one equation. A second independent equation may be needed to determine one specific pair.

This is an important first step toward Linear Algebra: one equation can describe a relationship, while several equations together can describe a system.

### 6.2 Quadratic equations

A quadratic equation in one variable has the form

\[
ax^2+bx+c=0,\qquad a\ne0.
\]

Its graph is a parabola. Depending on the sign of \(a\), it opens upward or downward:
- if \(a>0\), the parabola opens upward and has a minimum;
- if \(a<0\), it opens downward and has a maximum.

The discriminant,

\[
\Delta=b^2-4ac,
\]

helps determine the nature of the real roots:
- \(\Delta>0\): two distinct real roots;
- \(\Delta=0\): one repeated real root;
- \(\Delta<0\): no real roots (the roots are complex).

### 6.3 Why compare linear and quadratic equations?

Linear equations are central to Linear Algebra because many engineering models can be expressed as systems of linear relationships. Quadratic equations remain important in areas such as energy, geometry, trajectory analysis, and optimization.

Not every physical system is linear. Often, a nonlinear system is approximated by a linear model near a chosen operating point. That is one reason linear methods are so widely used.

**Connecting question:** If one equation is not enough to determine all unknowns, how do we solve several equations together? We form a system of simultaneous equations.

---

## 7. Simultaneous equations and systems of equations

A system of equations is a collection of equations that must all be satisfied by the same set of unknowns.

Consider:

\[
\begin{aligned}
x+y&=5,\\
x-y&=1.
\end{aligned}
\]

The solution is \(x=3,\ y=2\), because the pair satisfies both equations.

A system may have:
- **one unique solution**;
- **infinitely many solutions**; or
- **no solution**.

For two linear equations in two unknowns, these cases can be understood geometrically:
- two lines intersect at one point: one solution;
- two lines coincide: infinitely many solutions;
- two distinct parallel lines: no solution.

### 7.1 From equations to a matrix

The same system can be written by collecting its coefficients:

\[
\begin{bmatrix}
1&1\\
1&-1
\end{bmatrix}
\begin{bmatrix}
x\\y
\end{bmatrix}
=
\begin{bmatrix}
5\\1
\end{bmatrix}.
\]

This is the form

\[
A\mathbf{x}=\mathbf{b}.
\]

Here:
- \(A\) is the **coefficient matrix**;
- \(\mathbf{x}\) is the **unknown vector**; and
- \(\mathbf{b}\) is the **right-hand-side vector**.

This is the first direct bridge to Linear Algebra. A matrix is not just a rectangular arrangement of numbers: it compactly represents how several unknowns are connected by several equations.

**Connecting question:** Before solving a system, where do its equations come from? In applications, they are constructed from observations and physical principles. This is mathematical modelling.

---

## 8. Mathematical modelling: from a physical system to equations

A useful model-building process has five main steps:

1. **Observe the physical system.** Understand what the system does and what behaviour matters.
2. **Identify the variables.** Decide which quantities are known, unknown, fixed, or changing.
3. **Construct equations.** Use physical laws, geometry, measurements, and assumptions to express relationships.
4. **Solve the set of equations.** Use an appropriate mathematical method.
5. **Interpret the solutions.** Check whether the answers make physical sense, satisfy constraints, and use correct units.

### Example: estimating a robot's position

Suppose a robot moves at a constant velocity along a straight line. If its initial position is \(x_0\), then

\[
x(t)=x_0+vt.
\]

To estimate its position at a particular time, we need values for \(x_0\), \(v\), and \(t\). If measurements are available at several time instants, we can construct a set of equations and estimate the unknown parameters.

When several variables and observations are involved, the equations can be organised into vectors and matrices. Linear Algebra provides tools to solve and analyse these systems, including cases with more measurements than unknowns.

A model should always be checked against the real system. A mathematically valid solution may still be physically impossible if it violates a joint limit, uses inconsistent units, or depends on an unrealistic assumption.

**Connecting question:** Equations describe relationships, but how do we describe a rule that takes an input and returns an output? We use functions.

---

## 9. Functions: input-output relationships

A **function** assigns exactly one output to each permitted input. It can be written as

\[
y=f(x).
\]

Here, \(x\) is the input and \(y\) is the output.

Three terms describe the input and output sets:

- **Domain:** the set of permitted inputs.
- **Codomain:** the set in which the function's outputs are specified to lie.
- **Range:** the set of output values the function actually produces.

For example, if \(f(x)=x^2\) with domain all real numbers and codomain all real numbers, its range is the set of non-negative real numbers.

### 9.1 Common types of functions

Functions may be classified in several ways:

- **Linear functions:** describe linear input-output relationships, such as \(f(x)=mx+c\).
- **Quadratic functions:** have a squared term, such as \(f(x)=ax^2+bx+c\).
- **Polynomial functions:** sums of non-negative integer powers of the variable.
- **Rational functions:** ratios of polynomials, where the denominator is non-zero.
- **Exponential functions:** contain the variable in the exponent.
- **Logarithmic functions:** inverse relationships to exponential functions.
- **Trigonometric functions:** describe periodic relationships involving angles.
- **Composite functions:** the output of one function becomes the input of another, such as \(f(g(x))\).
- **Inverse functions:** reverse a one-to-one input-output mapping on the relevant domain and range.
- **Piecewise functions:** use different rules over different parts of the domain.
- **Multivariable functions:** depend on more than one input, such as \(z=f(x,y)\).

Composite functions are used whenever processing happens in stages. In machine learning, for example, a model may apply a sequence of transformations to input data. Transfer learning is a broader machine-learning strategy; function composition is one mathematical idea that can describe the sequence of transformations within a model.

### 9.2 Transformations of functions

A graph can be transformed by:
- vertical translation;
- horizontal translation;
- vertical scaling;
- horizontal scaling; and
- reflection.

These transformations change the graph's position, size, or orientation. They are useful for interpreting how a model changes when parameters or inputs are modified.

### 9.3 Multivariable functions: the bridge to vectors

A robot's end-effector position may depend on several joint variables:

\[
\begin{aligned}
x&=f_1(q_1,q_2,\ldots,q_n),\\
y&=f_2(q_1,q_2,\ldots,q_n),\\
z&=f_3(q_1,q_2,\ldots,q_n).
\end{aligned}
\]

The input is no longer a single number. It is a collection of joint variables. We can group these inputs into a vector and group the outputs into another vector. This is where the language of Linear Algebra becomes especially useful.

**Connecting question:** How can we see the behaviour of a function rather than only read its formula? We plot it on a graph.

---

## 10. Graphs, coordinates, and reference frames

Graphs are visual tools for understanding mathematical relationships and data.

In a basic two-dimensional coordinate system:
- the horizontal \(x\)-axis often represents an independent variable;
- the vertical \(y\)-axis often represents a dependent variable; and
- a point \((x,y)\) identifies a location in the coordinate plane.

The independent/dependent interpretation depends on the problem. For example, in a position-versus-time graph, time is usually on the horizontal axis and position on the vertical axis.

### 10.1 Common graph types

- **Line graph:** useful for showing continuous change, often over time.
- **Scatter plot:** shows the relationship between two measured variables.
- **Bar graph:** compares categories or quantities.
- **Histogram:** shows the distribution of numerical data grouped into intervals.

The choice of graph depends on the question being asked. A graph should communicate the structure of the data, not merely display it.

### 10.2 Coordinate systems in robotics

Robotics uses coordinate frames to describe positions and directions consistently. Common frames include:
- world frame;
- robot base frame;
- joint frames; and
- tool or end-effector frame.

A point has different coordinate values when described relative to different frames. The physical point has not moved; the reference frame used to describe it has changed.

For example, a tool position expressed relative to the robot base may differ numerically from the same position expressed relative to the world frame. Transformations between frames are represented using vectors and matrices, which are core Linear Algebra concepts.

### 10.3 From graph points to data structures

A plotted point in two dimensions can be represented as a vector:

\[
\mathbf{p}=
\begin{bmatrix}
x\\y
\end{bmatrix}.
\]

A collection of points can be arranged as a matrix:

\[
P=
\begin{bmatrix}
x_1&y_1\\
x_2&y_2\\
\vdots&\vdots\\
x_n&y_n
\end{bmatrix}.
\]

This lets us store and process many positions or measurements together. In robotics and data analysis, vectors and matrices are used to represent positions, directions, joint values, sensor readings, and transformations.

**Connecting question:** If a graph contains many points, and each point can be represented by a vector, how do we organise and operate on all those vectors together? That is one of the central purposes of Linear Algebra.

---

## 11. How Basic Mathematics connects to the Linear Algebra module

Linear Algebra takes the objects introduced in this module and studies them systematically.

| Basic Mathematics concept | What it prepares you to study in Linear Algebra |
|---|---|
| Numbers and variables | Scalars and vector components |
| Algebraic expressions | Algebraic operations on vectors and matrices |
| Linear equations | Linear systems |
| Simultaneous equations | Matrix equation \(A\mathbf{x}=\mathbf{b}\) |
| Coordinates and plotted points | Vectors and coordinate representations |
| Collections of data points | Data matrices |
| Functions of several variables | Vector-valued functions and transformations |
| Robotics reference frames | Coordinate transformations and rotation matrices |
| Constraints and permitted ranges | Feasible solution spaces and constrained problems |
| Measurement data and uncertainty | Least squares, residuals, and estimation |
| Graphical relationships | Geometric interpretation of vectors, subspaces, and linear maps |

### 11.1 The key transition: from one equation to many

In elementary algebra, we often solve for one unknown in one equation:

\[
2x=8 \quad\Rightarrow\quad x=4.
\]

In an engineering system, we may have many unknowns and many relationships:

\[
A\mathbf{x}=\mathbf{b}.
\]

Linear Algebra studies the structure of this system:
- Does a solution exist?
- Is the solution unique?
- Are there infinitely many solutions?
- How do the equations relate to one another?
- What happens when measurements are noisy or incomplete?

These questions lead naturally to matrices, determinants, rank, null spaces, vector spaces, and least-squares methods in the Linear Algebra module.

### 11.2 A robotics example that joins the modules

Suppose a robot has several joints. Its joint configuration can be represented by

\[
\mathbf{q}=
\begin{bmatrix}
q_1\\q_2\\\vdots\\q_n
\end{bmatrix}.
\]

The robot's end-effector position can be represented by

\[
\mathbf{p}=
\begin{bmatrix}
x\\y\\z
\end{bmatrix}.
\]

The relationship between \(\mathbf{q}\) and \(\mathbf{p}\) is generally a function. In many robotics tasks, we study how small changes in joint values affect the end-effector position. Linear Algebra provides vector and matrix representations; Calculus provides derivatives that describe rates of change. Together, they support robot kinematics and control.

---

## 12. Where Linear Algebra ends and Calculus begins

These subjects are connected, but they answer different questions.

### Linear Algebra asks:
- How can multiple quantities be represented as vectors?
- How can relationships between quantities be represented by matrices?
- How do coordinate transformations work?
- Can a system of linear equations be solved?
- What are the directions and modes of a system?

### Calculus asks:
- How quickly does a quantity change?
- What is the velocity associated with a changing position?
- What is the acceleration associated with changing velocity?
- How does a multivariable output change when one input changes?
- How can accumulated change be calculated?

For robot motion:
- position describes where the robot is;
- velocity describes how quickly its position changes;
- acceleration describes how quickly its velocity changes.

The relationship between position, velocity, and acceleration is studied using differentiation in Calculus. In multivariable robotics, the Jacobian matrix connects joint velocities to end-effector velocities. This is a direct meeting point between Linear Algebra and Calculus.

### Optimization follows naturally

Once a system can be represented mathematically, we may want to select the best solution. For example, a robot may need to reach a target while minimizing time, energy, or joint movement. Optimization studies how to choose a solution that best satisfies an objective while respecting constraints.

A useful conceptual sequence is:

\[
\text{Basic Mathematics}
\rightarrow
\text{Linear Algebra}
\rightarrow
\text{Calculus}
\rightarrow
\text{Optimization}
\]

This is a learning sequence, not a strict separation: the subjects repeatedly support one another in real engineering applications.

---

## 13. Readiness check: can you build the first Linear Algebra model?

Consider a simple positioning problem. A robot's motion is described by two linear relationships:

\[
\begin{aligned}
2x+y&=7,\\
x-y&=2.
\end{aligned}
\]

Before solving it, identify:
1. What are the unknown variables?
2. How many equations are available?
3. What does it mean for a pair \((x,y)\) to satisfy the system?
4. Can the equations be represented as one matrix equation?
5. Does the solution have a physical interpretation in the chosen coordinate system?

The system can be written as

\[
\begin{bmatrix}
2&1\\
1&-1
\end{bmatrix}
\begin{bmatrix}
x\\y
\end{bmatrix}
=
\begin{bmatrix}
7\\2
\end{bmatrix}.
\]

You are now using the language of Linear Algebra: a matrix, an unknown vector, and a right-hand-side vector.

### Final transition question

**If a robot's position is represented by a vector, and several measurements or equations are arranged into matrices, how can we use vector and matrix operations to determine the robot's unknown state—even when the measurements are noisy or the system has more equations than unknowns?**

That is the starting point for the Linear Algebra module, beginning with vectors and their geometric meaning.

---

## Summary

Basic Mathematics provides the language and reasoning needed to build mathematical models. Numbers, variables, expressions, equations, inequalities, functions, and graphs help us describe real systems. When several quantities and relationships must be handled together, vectors and matrices provide a structured representation.

The next module, **Linear Algebra**, develops that representation in detail. It begins with vectors, progresses through matrices and systems of equations, and builds toward topics such as vector spaces, least squares, eigenvalues, singular value decomposition, and applications in robotics and AI.

Calculus then adds the language of continuous change, while optimization helps select solutions that satisfy a chosen objective and constraints.

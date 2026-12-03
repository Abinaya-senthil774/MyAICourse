# Linear Algebra
## Table of Contents

### Core progression
1. Why Linear Algebra Matters
2. Scalars and Vectors
3. Vector Operations: Dot and Cross Product
4. Unit Vectors, Basis Vectors and Projections
5. Linear Independence
6. Matrices
7. Determinants and Singularity
8. Solving Linear Systems
9. Vector Spaces, Rank and Null Space
10. Orthogonality and Gram-Schmidt
11. QR Decomposition and Least Squares
12. Eigenvalues and Eigenvectors
13. Diagonalization
14. Singular Value Decomposition (SVD)
15. Principal Component Analysis (PCA)
16. Quadratic Forms and Positive Definite Matrices
17. Matrix Decompositions: LU, Cholesky and Eigen
18. The Pseudoinverse
19. Choosing a Least-Squares Method in Practice
20. Integration Checkpoint: Summary and Quick Reference
21. Vector norms and matrix norms
22. Conditioning, sensitivity and near-singular systems
23. Robot inverse-kinematics conditioning and damped least squares
24. Engineering case studies: vibration, stability and sensor uncertainty
25. Extended SVD: numerical rank, pseudoinverse and conditioning
26. Extended PCA: derivation, variance, reconstruction and feature scaling
27. Vector and matrix differentiation: foundations, derivations and robotics applications

### Roadmap: how the topics build on each other

```text
Vectors ─► Dot / Cross ─► Unit vectors & Projection ─► Linear independence
   │
   ▼
Matrices ─► Determinant ─► Linear systems (inverse, Gaussian elimination)
   │
   ▼
Vector spaces (rank, null space) ─► Orthogonality ─► Gram-Schmidt ─► QR ─► Least squares
   │
   ▼
Eigenvalues ─► Diagonalization ─► SVD ─► PCA
   │
   ▼
Quadratic forms (positive definite) ─► LU / Cholesky ─► Pseudoinverse ─► Numerical practice
```

---

## 1. Why Linear Algebra Matters

Linear algebra is the language in which robots and AI models are written. It is used in:

| Area | Role of linear algebra |
|---|---|
| Robot kinematics and dynamics | Joint angles, frames, transformations, Jacobians |
| Computer vision and 3D reconstruction | Camera matrices, point clouds, pose estimation |
| Neural networks and deep learning | Weight matrices, layers, embeddings, backpropagation |
| Machine-learning features | Feature vectors, data matrices, dimensionality reduction |
| Reinforcement learning | State/action vectors, linear value approximation |
| Autonomous navigation | Position/velocity vectors, state estimation, SLAM |
| Optimization | Gradients, Hessians, least squares, quadratic costs |
| Simulation and physics engines | Rigid-body transforms, constraint solving |

### A motivating problem

Consider a six-joint robot arm. **Each joint has an angle, and the robot must calculate the position of its end-effector (the gripper) from those six angles.**

This immediately raises questions that the rest of this guide answers:

1. **How can we represent all six joint angles together?** → *Vectors* (Sections 2-4).
2. **How can we calculate the resulting position?** → *Matrices and transformations* (Section 6).
3. **How can we transform coordinates from one reference frame to another?** → *Matrix multiplication, rotation matrices, orthogonality* (Sections 6, 10, 11).
4. **When does the arm lose the ability to move in some direction?** → *Determinants, rank, singularities* (Sections 7, 9).
5. **How do we find joint motions for a desired hand motion?** → *Linear systems, least squares, pseudoinverse* (Sections 8, 11, 18).

**Key takeaway:** Robotics and AI both reduce to the same operations: store quantities as vectors, transform them with matrices, and solve for unknowns.

**Bridge to the next question:** The robot's controller receives several numerical quantities at once. Which of them describe only an amount, and which must also describe a direction? We begin by distinguishing scalars from vectors.

---

## 2. Scalars and Vectors

Linear algebra starts with **vectors**. A vector is a quantity that has both **magnitude** (size) and **direction**.

### Scalars versus vectors

| Scalar quantities (magnitude only) | Vector quantities (magnitude and direction) |
|---|---|
| Mass | Displacement |
| Temperature | Velocity |
| Time | Acceleration |
| Energy | Force |
| Distance | Torque |
| Speed | |

One cannot say that the mass of an object is "pointing to the left of the graph", so mass is a scalar. A force, however, needs both a size and a direction to be meaningful, so it is a vector.

### Representing a vector

A vector is split into components along the $x$, $y$ and $z$ axes:

$$
\mathbf{v}=\begin{bmatrix}v_x\\ v_y\\ v_z\end{bmatrix}
$$

- **Magnitude** (length) comes from the usual distance formula:

$$
\lVert\mathbf{v}\rVert=\sqrt{v_x^2+v_y^2+v_z^2}
$$

- **Direction** (in 2D) comes from the `atan2` function:

$$
\theta=\mathrm{atan2}(v_y,\,v_x)
$$

`atan2` is preferred over $\tan^{-1}(v_y/v_x)$ because it uses the signs of both components to give the correct quadrant and avoids division by zero.

**Example.** A robot moves with velocity $\mathbf{v}=\begin{bmatrix}3\\4\end{bmatrix}$ m/s.

$$
\lVert\mathbf{v}\rVert=\sqrt{3^2+4^2}=5\ \text{m/s},\qquad
\theta=\mathrm{atan2}(4,3)\approx 53.13^\circ
$$

The robot's speed (a scalar) is 5 m/s; its velocity (a vector) also tells us it is heading $53.13^\circ$ from the $x$-axis.

**Robotics example: the state vector.** A mobile robot's pose can be stored as $\mathbf{x}=[x,\;y,\;\theta]^T$ and a six-joint arm's configuration as $\mathbf{q}=[q_1,\dots,q_6]^T\in\mathbb{R}^6$. Position, velocity, force and torque are all vectors expressed through components along coordinate axes.

**AI example: the feature vector.** A data sample is a vector. A house described by (area, rooms, age) is $[120,\;3,\;15]^T$. A word embedding is a vector in $\mathbb{R}^{768}$. The "length" and "direction" ideas above are exactly what is used to compare embeddings.

**Key takeaway:** Vectors store related numbers together. Magnitude answers "how much?"; direction answers "which way?".

**Bridge to the next question:** Once the robot's velocity and force are vectors, how can it determine whether two directions are aligned, how much work a force performs, or what torque a force creates? We need vector products.

---

## 3. Vector Operations: Dot and Cross Product

Once quantities are vectors, we need ways to combine them. Two products are fundamental.

### 3.1 Dot product (scalar product)

The **dot product** takes two vectors and produces a **scalar**:

$$
\mathbf{a}\cdot\mathbf{b}=\sum_i a_i b_i=\lVert\mathbf{a}\rVert\,\lVert\mathbf{b}\rVert\cos\theta
$$

where $\theta$ is the angle between the vectors. It is used in robotics and AI for:

1. **Projection** of one vector onto another (Section 4).
2. **Measuring alignment** between directions ($\cos\theta=1$ same direction, $0$ perpendicular, $-1$ opposite).
3. **Calculating mechanical work**, $W=\mathbf{F}\cdot\mathbf{d}$.
4. **Robot orientation calculations**, e.g. how closely a tool axis points at a target.
5. **Similarity measurements in machine learning** (cosine similarity).

**Worked examples**

*Work done by a force.* A robot pushes a crate with force $\mathbf{F}=[10,\,0]^T$ N while the crate moves by $\mathbf{d}=[3,\,4]^T$ m:

$$
W=\mathbf{F}\cdot\mathbf{d}=(10)(3)+(0)(4)=30\ \text{J}
$$

Only the component of the displacement along the force contributes.

*Similarity.* Two embeddings $\mathbf{a}=[1,2]^T$ and $\mathbf{b}=[2,1]^T$:

$$
\cos\theta=\frac{\mathbf{a}\cdot\mathbf{b}}{\lVert\mathbf{a}\rVert\lVert\mathbf{b}\rVert}
=\frac{4}{\sqrt5\,\sqrt5}=0.8
$$

**AI example.** Every neuron computes a dot product, $z=\mathbf{w}\cdot\mathbf{x}+b$. Transformer attention scores are dot products between query and key vectors. Search engines and recommenders rank items by cosine similarity.

### 3.2 Cross product (vector product)

The **cross product** of two 3D vectors produces a **vector** perpendicular to both:

$$
\mathbf{a}\times\mathbf{b}=
\begin{bmatrix}
a_yb_z-a_zb_y\\
a_zb_x-a_xb_z\\
a_xb_y-a_yb_x
\end{bmatrix},
\qquad
\lVert\mathbf{a}\times\mathbf{b}\rVert=\lVert\mathbf{a}\rVert\lVert\mathbf{b}\rVert\sin\theta
$$

Its direction follows the right-hand rule. The cross product is defined for 3D vectors and is **not commutative**: $\mathbf{a}\times\mathbf{b}=-\,\mathbf{b}\times\mathbf{a}$.

**Torque** is the classic use: it is the cross product of the position vector $\mathbf{r}$ (from the rotation axis to the point where the force is applied) and the applied force $\mathbf{F}$:

$$
\boldsymbol{\tau}=\mathbf{r}\times\mathbf{F}
$$

**Example.** A motor arm of length 0.5 m along $x$ is pushed by a 10 N force along $y$:

$$
\mathbf{r}=\begin{bmatrix}0.5\\0\\0\end{bmatrix},\;
\mathbf{F}=\begin{bmatrix}0\\10\\0\end{bmatrix}
\;\Rightarrow\;
\boldsymbol{\tau}=\begin{bmatrix}0\\0\\5\end{bmatrix}\ \text{N·m}
$$

The torque is 5 N·m about the $z$-axis: exactly what a joint motor must resist or supply.

```python
import numpy as np

F = np.array([10, 0]);  d = np.array([3, 4])
print(F @ d)                                   # work = 30

a, b = np.array([1, 2]), np.array([2, 1])
print(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))   # cosine = 0.8

r, F3 = np.array([0.5, 0, 0]), np.array([0, 10, 0])
print(np.cross(r, F3))                         # torque = [0, 0, 5]
```

**Key takeaway:** Dot product → scalar (alignment, work, similarity). Cross product → vector (torque, rotation axis, surface normals).

**Bridge to the next question:** A controller often needs only a direction, not the original distance or magnitude. How can a vector be converted into a pure direction, expressed in a coordinate basis, or reduced to its component along a target direction?

---

## 4. Unit Vectors, Basis Vectors and Projections

With the two products defined, we can build the tools used for direction control, coordinate systems and dimensionality reduction.

### 4.1 Unit vectors

A **unit vector** is a vector whose magnitude is exactly 1. Any nonzero vector is **normalized** by dividing by its length:

$$
\hat{\mathbf{a}}=\frac{\mathbf{a}}{\lVert\mathbf{a}\rVert}
$$

**Mobile robot moving to a target.** The target direction is a vector. Normalizing it gives the direction *independently of the distance to the target*. Multiplying by a desired speed $s$ produces a velocity command:

$$
\mathbf{v}=s\,\hat{\mathbf{a}}
$$

For $s=5$ this is a velocity vector with magnitude 5 in the target direction.

**Example.** The robot is at $(1,1)$ and the target is at $(4,5)$. The displacement is $[3,4]^T$, its length is 5, so $\hat{\mathbf{a}}=[0.6,\,0.8]^T$. At speed 2 m/s:

$$
\mathbf{v}=2\begin{bmatrix}0.6\\0.8\end{bmatrix}=\begin{bmatrix}1.2\\1.6\end{bmatrix}\ \text{m/s}
$$

**AI example.** Embeddings are often L2-normalized so that the dot product *is* the cosine similarity. Batch/layer normalization also rescales vectors to keep training stable.

### 4.2 Basis vectors

In a Cartesian coordinate system there are three basic unit vectors:

- $\hat{\mathbf{i}}$: the $x$ direction
- $\hat{\mathbf{j}}$: the $y$ direction
- $\hat{\mathbf{k}}$: the $z$ direction

Any 3D vector is a combination of them:

$$
\mathbf{A}=\begin{bmatrix}3\\4\\5\end{bmatrix}
\quad\Longleftrightarrow\quad
\boxed{\mathbf{A}=3\hat{\mathbf{i}}+4\hat{\mathbf{j}}+5\hat{\mathbf{k}}}
$$

This is called a **basis representation**. A robot's position, velocity and force can all be written as components along coordinate axes. Changing the basis (for example from the robot's base frame to its camera frame) changes the numbers but not the physical vector.

### 4.3 Projections

A **projection** tells us how much of one vector lies in the direction of another. Projections are widely used in dimensionality reduction, signal processing, geometric calculations and computer vision.

**Scalar projection** of $\mathbf{A}$ onto $\mathbf{B}$:

$$
\boxed{\mathrm{comp}_{\mathbf{B}}(\mathbf{A})=\frac{\mathbf{A}\cdot\mathbf{B}}{\lVert\mathbf{B}\rVert}}
$$

**Vector projection**:

$$
\boxed{\mathrm{proj}_{\mathbf{B}}(\mathbf{A})=\frac{\mathbf{A}\cdot\mathbf{B}}{\lVert\mathbf{B}\rVert^2}\,\mathbf{B}}
$$

**Worked example.** Let $\mathbf{A}=\begin{bmatrix}4\\3\end{bmatrix}$ and $\mathbf{B}=\begin{bmatrix}1\\0\end{bmatrix}$.

$$
\mathbf{A}\cdot\mathbf{B}=(4)(1)+(3)(0)=4,\qquad \lVert\mathbf{B}\rVert^2=1
$$

$$
\mathrm{proj}_{\mathbf{B}}(\mathbf{A})=4\begin{bmatrix}1\\0\end{bmatrix}=\boxed{\begin{bmatrix}4\\0\end{bmatrix}}
$$

The component of $\mathbf{A}$ along the $X$ direction is 4.

**Robotics example.** A drone's velocity is $[4,3]^T$. Projecting onto the corridor direction $[1,0]^T$ gives its forward progress (4 m/s); the remainder (3 m/s) is sideways drift that a controller should cancel. Collision avoidance similarly removes the component of velocity that points into a wall.

**AI example.** PCA projects data onto a few important directions (Section 15). Gram-Schmidt (Section 10) is built entirely from repeated projections.

**Key takeaway:** Normalize to get direction, use a basis to get coordinates, project to get "how much along that direction".

**Bridge to the next question:** If a robot has several sensors or candidate motion directions, do all of them contribute genuinely new information? Or are some measurements duplicates that can be built from the others? This leads to linear independence.

---

## 5. Linear Independence

Imagine a robot with several sensors that all measure *exactly the same information*. The duplicates do not improve its understanding of the environment. Likewise, in machine learning, highly redundant features can cause problems in some models (for instance unstable weights in linear regression).

**Linear independence** formalizes "does this vector add something new?". It tells us:

- whether vectors provide unique directions,
- whether a set **spans** a space (every vector in the space can be built from them),
- whether a system of equations has a unique solution,
- whether a matrix is invertible,
- whether a model has redundant features.

### Definition

A set of vectors is **linearly independent** if none of them can be written as a linear combination of the others. For $\mathbf{v}_1,\dots,\mathbf{v}_n$ consider:

$$
c_1\mathbf{v}_1+c_2\mathbf{v}_2+\cdots+c_n\mathbf{v}_n=\mathbf{0}
$$

The vectors are linearly independent **if and only if** the only solution is

$$
c_1=c_2=\cdots=c_n=0
$$

If a nonzero solution exists, the vectors are **linearly dependent**.

### Examples

- $\mathbf{v}_1=[1,0]^T,\;\mathbf{v}_2=[0,1]^T$ are independent. They span the whole plane.
- $\mathbf{v}_1=[1,2]^T,\;\mathbf{v}_2=[2,4]^T$ are dependent because $2\mathbf{v}_1-\mathbf{v}_2=\mathbf{0}$. Both lie on the same line, so together they span only a line.

In $\mathbb{R}^n$ you can never have more than $n$ independent vectors.

**Robotics example.** Two range sensors mounted side by side report nearly the same distance. As columns of a measurement matrix they are almost dependent, so the estimator cannot tell their contributions apart. Adding a sensor along a genuinely different direction (e.g., an IMU in addition to wheel odometry) adds independent information.

**AI example.** If one feature is "temperature in °C" and another is "temperature in °F", the columns of the data matrix are dependent (multicollinearity). Linear regression then has no unique solution, and the matrix $X^TX$ becomes singular (Sections 7 and 11).

**Key takeaway:** Independent vectors each contribute a new direction; dependent vectors are redundant.

**Bridge to the next question:** We now have collections of vectors. How can we organise many vectors and equations into one object that maps an input state to an output state? This is the role of matrices.

---
## 6. Matrices

Vectors stacked side by side (or on top of each other) form a **matrix**. A matrix can store a data set (rows = samples, columns = features), a set of robot-sensor equations, or, most importantly, a **linear transformation** that turns one vector into another:

$$
\mathbf{y}=A\mathbf{x}
$$

### 6.1 Types of matrices

1. **Row matrix** — one row. Used for a single data sample or a weight vector $\mathbf{w}^T$.

   $$
   \begin{bmatrix}1&2&3\end{bmatrix}
   $$

2. **Column matrix** — one column. Used for a state or position vector.

   $$
   \begin{bmatrix}1\\2\\3\end{bmatrix}
   $$

3. **Square matrix** — equal numbers of rows and columns. Used for rotations, covariance matrices and dynamics.

   $$
   \begin{bmatrix}1&2\\3&4\end{bmatrix}
   $$

4. **Zero matrix** — every element is zero. Used for initialising unused terms.

   $$
   \begin{bmatrix}0&0\\0&0\end{bmatrix}
   $$

5. **Identity matrix** — ones on the main diagonal; leaves any vector unchanged. Used as a "do nothing" transform; regularisation is represented by $\lambda I$.

   $$
   \begin{bmatrix}1&0\\0&1\end{bmatrix}
   $$

6. **Diagonal matrix** — nonzero values only on the main diagonal. Used for independent scaling of each axis and per-feature scaling.

   $$
   \begin{bmatrix}2&0\\0&5\end{bmatrix}
   $$

### 6.2 Matrix multiplication: composing transformations

For $A\in\mathbb{R}^{m\times n}$ and $B\in\mathbb{R}^{n\times p}$, the product $AB\in\mathbb{R}^{m\times p}$ has entries $(AB)_{ij}=\sum_k A_{ik}B_{kj}$. Matrix multiplication applies one transformation after another, and it is generally **not commutative** ($AB\neq BA$).

**Robotics example: rotation matrices and frame changes.** In 2D, rotating a vector by angle $\theta$ is multiplication by

$$
R(\theta)=\begin{bmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{bmatrix}
$$

Rotating $[1,0]^T$ by $90^\circ$ gives $[0,1]^T$. To express a point $\mathbf{p}_{\text{body}}$ measured by a robot's sensor in the world frame, apply a rotation and a translation:
$\mathbf{p}_{\text{world}}=R\,\mathbf{p}_{\text{body}}+\mathbf{t}$.
For a six-joint arm, the hand pose is the product of one transformation matrix per joint, $T_{0}^{6}=T_0^1T_1^2\cdots T_5^6$. This is how the end-effector position is computed from the six joint angles posed in Section 1.

**AI example: a neural-network layer.** A fully connected layer computes $\mathbf{y}=W\mathbf{x}+\mathbf{b}$. Stacking layers is multiplying by $W_2W_1\cdots$ (with nonlinearities in between). A batch of data $X\in\mathbb{R}^{n\times d}$ passes through a layer as the single matrix product $XW^T$, which is why GPUs, built for fast matrix multiplication, drive deep learning.

### 6.3 Transpose

The **transpose** $A^T$ is obtained by exchanging rows and columns: $(A^T)_{ij}=A_{ji}$.

$$
A=\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix}\;\Rightarrow\;
A^T=\begin{bmatrix}1&4\\2&5\\3&6\end{bmatrix}
$$

Useful rules: $(A^T)^T=A$ and $(AB)^T=B^TA^T$.

A square matrix with $A^T=A$ is **symmetric**. Symmetric matrices (covariance matrices, Hessians, stiffness matrices) have especially nice properties, used heavily in Sections 12-17.

The transpose appears in the common **least-squares expression**

$$
X^TX
$$

which is symmetric and shows up in linear regression, sensor calibration and PCA (Sections 11 and 15).

**Key takeaway:** A matrix is a transformation. Multiplying matrices chains transformations; the transpose flips rows and columns and produces the symmetric matrix $X^TX$.

**Bridge to the next question:** A matrix can stretch, rotate, reflect or collapse space. How can we tell whether a transformation preserves all dimensions or has destroyed information? The determinant provides the first test.

---

## 7. Determinants and Singularity

A matrix transformation may squash space. Does a given transformation lose information? The **determinant** answers this.

### 7.1 What is a determinant?

A determinant is a **single number** computed from a **square** matrix, written $\det(A)$ or $\lvert A\rvert$.

For a $2\times2$ matrix:

$$
\det\begin{bmatrix}a&b\\c&d\end{bmatrix}=ad-bc
$$

For a $3\times3$ matrix, expand along the first row:

$$
\det\begin{bmatrix}1&2&3\\0&1&4\\5&6&0\end{bmatrix}
=1(0-24)-2(0-20)+3(0-5)=1
$$

### 7.2 Why do we need determinants?

They help us understand:

- whether a matrix has an inverse,
- whether a system of linear equations has a unique solution,
- whether a transformation collapses space into a lower dimension,
- how area and volume change under a transformation.

### 7.3 Geometric meaning: scaling of area and volume

Take a square of area 1 and transform it by $A$:

| $\det(A)$ | Effect |
|---|---|
| $2$ | Area is multiplied by 2 |
| $5$ | Area is multiplied by 5 |
| $-2$ | Area is multiplied by 2, **but orientation is reversed** (a reflection or flip) |
| $0$ | The area collapses into a lower-dimensional shape (a line or a point) |

Example: $\begin{bmatrix}2&0\\0&1\end{bmatrix}$ stretches $x$ by 2, so $\det=2$. The reflection $\begin{bmatrix}1&0\\0&-1\end{bmatrix}$ has $\det=-1$.

**Robotics example.** A proper rotation matrix has $\det(R)=+1$ (it preserves size *and* handedness). If a computed "rotation" has $\det=-1$, a coordinate frame has been mirrored, a classic bug when mixing left-handed and right-handed sensor conventions.

**AI example.** Normalizing-flow generative models track how a transformation stretches probability volume through $\log\lvert\det J\rvert$. The log-determinant also appears in the Gaussian log-likelihood.

### 7.4 Robotic singularities

Imagine a manipulator reaching a configuration where its movement becomes constrained. The relationship between joint velocities $\dot{\mathbf{q}}$ and end-effector velocity $\dot{\mathbf{x}}$ is the **Jacobian matrix** $J(\mathbf{q})$:

$$
\dot{\mathbf{x}}=J(\mathbf{q})\,\dot{\mathbf{q}}
$$

At certain configurations the Jacobian **loses rank**. These configurations are called **singularities**. At a singularity the robot may lose the ability to move instantaneously in certain directions, or may require very large joint velocities to achieve a desired end-effector velocity.

**Worked example: a planar two-link arm** with link lengths $l_1,l_2$ and joint angles $q_1,q_2$. The hand position is

$$
x=l_1\cos q_1+l_2\cos(q_1+q_2),\qquad y=l_1\sin q_1+l_2\sin(q_1+q_2)
$$

Differentiating gives the Jacobian

$$
J=\begin{bmatrix}
-l_1\sin q_1-l_2\sin(q_1+q_2) & -l_2\sin(q_1+q_2)\\
\;\;\,l_1\cos q_1+l_2\cos(q_1+q_2) & \;\;\,l_2\cos(q_1+q_2)
\end{bmatrix},
\qquad
\det J=l_1l_2\sin q_2
$$

So $\det J=0$ when $q_2=0$ or $q_2=\pi$, i.e. when the arm is **fully stretched or folded back**. At full stretch the hand cannot move radially (along the arm) at all, no matter how the joints move.

### 7.5 Non-singular matrices

A square matrix is **non-singular** if

$$
\boxed{\det(A)\neq0}
$$

Properties:

- It has an inverse.
- Its rows and columns are linearly independent.
- Its rank is full.
- A corresponding square system has a unique solution for every right-hand-side vector.

**Example:**

$$
A=\begin{bmatrix}2&3\\1&4\end{bmatrix},\qquad \det(A)=2(4)-3(1)=5\neq0
$$

Since the determinant is not zero, $A$ is non-singular.

### 7.6 Singular matrices

A matrix is **singular** if

$$
\boxed{\det(A)=0}
$$

Properties:

- It does not have an ordinary inverse.
- Its rows or columns are linearly dependent.
- Its rank is less than its number of rows and columns.
- A corresponding linear system may have no solution or infinitely many solutions.

**Example:**

$$
B=\begin{bmatrix}2&4\\1&2\end{bmatrix},\qquad \det(B)=2(2)-4(1)=0
$$

The second column is twice the first column, so $B$ is singular.

| | Non-singular | Singular |
|---|---|---|
| Determinant | $\neq0$ | $=0$ |
| Inverse | exists | does not exist |
| Columns | independent | dependent |
| Rank | full | deficient |
| $A\mathbf{x}=\mathbf{b}$ | unique solution | none or infinitely many |
| Robot meaning | all directions reachable | some direction lost |

**Practical note.** In real software a determinant that is merely *very small* is also dangerous (the matrix is nearly singular and noise gets hugely amplified). Engineers therefore use the **condition number** or singular values (Section 14) rather than $\det$ alone.

**Key takeaway:** $\det(A)=0$ means information is lost: no inverse, dependent columns, and, for a robot Jacobian, a singular pose.

**Bridge to the next question:** If the transformation has not collapsed a dimension, can we recover the unknown input from a measured output? We now solve the system $A\mathbf{x}=\mathbf{b}$.

---

## 8. Solving Linear Systems

Many problems in robotics and AI are of the form

$$
A\mathbf{x}=\mathbf{b}
$$

Given the matrix $A$ and the measurement or target $\mathbf{b}$, find the unknown $\mathbf{x}$.

### 8.1 The inverse matrix

For a square non-singular matrix, the **inverse** $A^{-1}$ satisfies

$$
AA^{-1}=A^{-1}A=I
$$

so the solution is $\mathbf{x}=A^{-1}\mathbf{b}$. For $2\times2$:

$$
\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1}=\frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}
$$

**Example.** Using the non-singular matrix from Section 7:

$$
A=\begin{bmatrix}2&3\\1&4\end{bmatrix},\quad
A^{-1}=\frac15\begin{bmatrix}4&-3\\-1&2\end{bmatrix},\quad
\mathbf{b}=\begin{bmatrix}8\\9\end{bmatrix}
\;\Rightarrow\;
\mathbf{x}=A^{-1}\mathbf{b}=\begin{bmatrix}1\\2\end{bmatrix}
$$

Check: $A\mathbf{x}=[2(1)+3(2),\;1(1)+4(2)]^T=[8,9]^T$ .

The determinant appears in the denominator, which is exactly why a singular matrix ($\det=0$) has no inverse.

Inverse matrices help us *understand* linear systems, but numerical algorithms generally avoid forming $A^{-1}$ explicitly and use more efficient and accurate methods.

### 8.2 Gaussian elimination

**Gaussian elimination** transforms a system into a simpler (triangular) form using **elementary row operations**:

1. Exchange two rows.
2. Multiply a row by a nonzero constant.
3. Add a multiple of one row to another row.

It is useful for solving systems of equations, engineering simulations, structural analysis, circuit analysis, numerical optimization and robotics calculations.

**Worked example.** A robot with two thrusters must satisfy

$$
2x+y=5,\qquad 4x+3y=11
$$

Write the augmented matrix and eliminate below the first pivot ($R_2\leftarrow R_2-2R_1$):

$$
\left[\begin{array}{cc|c}2&1&5\\4&3&11\end{array}\right]
\;\longrightarrow\;
\left[\begin{array}{cc|c}2&1&5\\0&1&1\end{array}\right]
$$

Back-substitution: $y=1$, then $2x+1=5\Rightarrow x=2$. Check: $4(2)+3(1)=11$ .

Notice the multiplier 2 used in the elimination. It is stored in the matrix $L$ of the **LU decomposition** (Section 17), which packages Gaussian elimination so it can be reused.

**Robotics example.** Solving the static equilibrium of a structure, the node voltages of a sensor circuit, or the linearized dynamics of a robot at each control step all reduce to $A\mathbf{x}=\mathbf{b}$.

**AI example.** Training a linear model in closed form requires solving $X^TX\mathbf{w}=X^T\mathbf{y}$ (Section 11), and Gaussian processes require solving a system with the kernel matrix.

### 8.3 What if the matrix is not square or not invertible?

If there are more equations than unknowns, or the matrix is singular, the ordinary inverse does not exist. Handling these cases requires vector spaces, rank and the pseudoinverse, which are the subjects of Sections 9, 11 and 18.

**Key takeaway:** For square non-singular systems, the inverse gives $\mathbf{x}=A^{-1}\mathbf{b}$, but in practice Gaussian elimination (LU) is what computers use.

**Bridge to the next question:** Real robots are not always square, fully actuated systems. A robot may have more joint variables than task coordinates, or measurements may be redundant. How do we describe the set of reachable outputs and the motions that produce no output change?

---

## 9. Vector Spaces, Rank and Null Space

### 9.1 Motivation: a redundant robot arm

Imagine a robotic arm with **three joints** that only needs to position its end effector in a **two-dimensional plane**. There are three joint variables

$$
\mathbf{q}=\begin{bmatrix}q_1\\q_2\\q_3\end{bmatrix}
$$

but only two task-space coordinates

$$
\mathbf{p}=\begin{bmatrix}x\\y\end{bmatrix}
$$

The robot has more freedom than the task requires. This raises several questions:

- Can every desired movement be produced?
- Can different joint movements produce the same end-effector movement?
- Which joint movements have no first-order effect on the end-effector position?
- How can we use the extra freedom to avoid obstacles or joint limits?

**Vector spaces, rank, null spaces and linear independence** provide the tools to answer these questions.

### 9.2 What is a vector space?

A **vector space** is a collection of vectors in which we can perform vector addition and scalar multiplication while satisfying certain rules. For vectors $A,B,C$ and scalars $a,b$:

| Property | Meaning |
|---|---|
| Closure under addition | $A+B$ remains in the space |
| Closure under scalar multiplication | $aA$ remains in the space |
| Commutativity | $A+B=B+A$ |
| Associativity | $(A+B)+C=A+(B+C)$ |
| Zero vector | $A+0=A$ |
| Additive inverse | $A+(-A)=0$ |
| Distributivity | $a(A+B)=aA+aB$ |

Related ideas used below:

- **Span**: the set of all linear combinations of some vectors.
- **Basis**: a set of linearly independent vectors that spans the space.
- **Dimension**: the number of vectors in a basis.

**Example.** A robot's position in a 3D environment

$$
P=\begin{bmatrix}x\\y\\z\end{bmatrix}\in\mathbb{R}^3
$$

and its velocity $V=[v_x,v_y,v_z]^T$ both belong to a three-dimensional vector space.

**Not everything in robotics is a vector space.** A robot configuration may have joint-angle limits, and 3D orientations form the rotation group $SO(3)$. Adding two rotation matrices does not give a rotation matrix, so such configurations belong to a *constrained space* rather than the whole $\mathbb{R}^n$. Linear algebra is applied locally (e.g., to small motions or velocities), where it works well.

### 9.3 Column space, null space and rank

These concepts are especially important in inverse kinematics, redundant robots and numerical optimization. Consider

$$
A=\begin{bmatrix}1&2&3\\2&4&6\end{bmatrix}
$$

It maps a vector in $\mathbb{R}^3$ into $\mathbb{R}^2$: $\mathbf{y}=A\mathbf{x}$.

#### Column space

The columns of $A$ are

$$
\mathbf{a}_1=\begin{bmatrix}1\\2\end{bmatrix},\quad
\mathbf{a}_2=\begin{bmatrix}2\\4\end{bmatrix},\quad
\mathbf{a}_3=\begin{bmatrix}3\\6\end{bmatrix}
$$

All three are multiples of $\mathbf{a}_1$, so the **column space** (the set of all reachable outputs) is

$$
\mathrm{Col}(A)=\mathrm{span}\left\{\begin{bmatrix}1\\2\end{bmatrix}\right\}
$$

The matrix can produce outputs only along this line in $\mathbb{R}^2$, not arbitrary two-dimensional outputs.

#### Rank

The **rank** is the dimension of the column space, i.e. the number of linearly independent columns. Here $\mathrm{rank}(A)=1$.

#### Null space

The **null space** contains every input $\mathbf{x}$ with $A\mathbf{x}=\mathbf{0}$. With $\mathbf{x}=[x_1,x_2,x_3]^T$:

$$
x_1+2x_2+3x_3=0
$$

(the second equation is just twice the first). Solving for $x_1=-2x_2-3x_3$ and choosing free variables $x_2=s$, $x_3=t$:

$$
\mathbf{x}=s\begin{bmatrix}-2\\1\\0\end{bmatrix}+t\begin{bmatrix}-3\\0\\1\end{bmatrix}
$$

A basis for the null space is therefore

$$
\left\{\begin{bmatrix}-2\\1\\0\end{bmatrix},\begin{bmatrix}-3\\0\\1\end{bmatrix}\right\}
$$

and the null space has dimension two.

#### Rank-nullity theorem

For a matrix with $n$ columns:

$$
\boxed{\mathrm{rank}(A)+\mathrm{nullity}(A)=n}
$$

For our example: $1+2=3$. This is a fundamental relationship: inputs are either "seen" by the output (rank) or lost to the null space (nullity).

**Robotics example: reading the Jacobian.** Treat $A$ above as a Jacobian mapping three joint velocities to a 2D hand velocity.

- **Column space** = the set of hand velocities the arm can currently produce. Here only a single line, so the arm is at a (degenerate) singular pose.
- **Null space** = joint motions that produce *no* hand motion, called **self-motion** or **null-space motion**. A healthy 3-joint planar arm (rank 2) has a 1-dimensional null space (3 − 2 = 1), which the controller can use to dodge obstacles or stay away from joint limits while the hand stays still.
- **Rank** tells how many independent task directions are controllable.

**AI example.** The rank of a weight matrix tells how many independent directions it really uses. Techniques such as LoRA fine-tune large models by adding **low-rank** updates, which exploits exactly this idea. A data matrix whose rank is lower than its number of columns has redundant features.

**Key takeaway:** Column space = what you can reach; null space = what you can change without changing the output; rank + nullity = number of inputs.

**Bridge to the next question:** We know which directions are reachable, but the coordinate directions may not be perpendicular. Can we construct a clean orthogonal coordinate system so that components are easy to measure and computations are stable?

---
## 10. Orthogonality and Gram-Schmidt

Coordinates are easiest to work with when the axes are perpendicular. Robots and AI models rely on this constantly: a camera frame, a rotation matrix and a PCA basis all use perpendicular unit axes.

### 10.1 Orthogonal vectors

Two vectors are **orthogonal** (perpendicular) if their dot product is zero:

$$
\boxed{\mathbf{A}\cdot\mathbf{B}=0}
$$

**Example.**

$$
\mathbf{A}=\begin{bmatrix}1\\0\end{bmatrix},\quad
\mathbf{B}=\begin{bmatrix}0\\1\end{bmatrix},\qquad
\mathbf{A}\cdot\mathbf{B}=(1)(0)+(0)(1)=0
$$

Therefore they are orthogonal.

### 10.2 Orthonormal vectors

Two or more vectors are **orthonormal** when:

1. they are mutually orthogonal, and
2. each vector has magnitude 1.

For example $\mathbf{e}_1=[1,0]^T$ and $\mathbf{e}_2=[0,1]^T$ are orthogonal and each has magnitude 1, so they are orthonormal.

### 10.3 Why is orthonormality useful?

Orthonormal bases simplify many operations:

- **Coordinates are just dot products.** For an orthonormal basis $\{\mathbf{q}_i\}$, the coordinate of $\mathbf{v}$ along $\mathbf{q}_i$ is $\mathbf{q}_i\cdot\mathbf{v}$. No equation needs to be solved.
- **The inverse is the transpose.** If $Q$ has orthonormal columns, $Q^TQ=I$ (and for a square $Q$, $Q^{-1}=Q^T$).
- **Lengths and angles are preserved**, so rotations do not distort anything.
- **Numerical stability.** Orthogonal operations do not amplify rounding errors.

**Robotics example.** The columns of a rotation matrix are the axes of the new frame expressed in the old frame, and they are orthonormal. To reverse a rotation, a robot just transposes the matrix instead of inverting it, which is cheap and exact.

**AI example.** Orthogonal weight initialization keeps signals from exploding or vanishing in deep networks, and PCA components form an orthonormal basis for the data.

### 10.4 Gram-Schmidt orthogonalization

Suppose you have linearly independent vectors that are **not** perpendicular. Can you convert them into an orthonormal set spanning the same subspace? Yes, using the **Gram-Schmidt process**, which is nothing but repeated projection (Section 4.3) and normalization.

For two independent vectors $\mathbf{a}_1,\mathbf{a}_2$:

**Step 1: normalize the first vector**

$$
\mathbf{q}_1=\frac{\mathbf{a}_1}{\lVert\mathbf{a}_1\rVert}
$$

**Step 2: remove the component of the second vector along the first**

$$
\mathbf{u}_2=\mathbf{a}_2-(\mathbf{q}_1^T\mathbf{a}_2)\,\mathbf{q}_1
$$

This leaves a vector perpendicular to $\mathbf{q}_1$.

**Step 3: normalize the second vector**

$$
\mathbf{q}_2=\frac{\mathbf{u}_2}{\lVert\mathbf{u}_2\rVert}
$$

Now $\mathbf{q}_1$ and $\mathbf{q}_2$ are orthonormal.

For three or more vectors, repeat the projection-removal against **every** previously constructed vector:

$$
\mathbf{u}_k=\mathbf{a}_k-\sum_{j=1}^{k-1}(\mathbf{q}_j^T\mathbf{a}_k)\,\mathbf{q}_j,
\qquad
\mathbf{q}_k=\frac{\mathbf{u}_k}{\lVert\mathbf{u}_k\rVert}
$$

This is the **classical Gram-Schmidt** algorithm.

#### Worked example

Start with $\mathbf{a}_1=\begin{bmatrix}1\\1\end{bmatrix}$ and $\mathbf{a}_2=\begin{bmatrix}1\\0\end{bmatrix}$ (not perpendicular, since $\mathbf{a}_1\cdot\mathbf{a}_2=1$).

$$
\mathbf{q}_1=\frac{1}{\sqrt2}\begin{bmatrix}1\\1\end{bmatrix}
$$

$$
\mathbf{u}_2=\begin{bmatrix}1\\0\end{bmatrix}-\Big(\tfrac{1}{\sqrt2}\Big)\tfrac{1}{\sqrt2}\begin{bmatrix}1\\1\end{bmatrix}
=\begin{bmatrix}1/2\\-1/2\end{bmatrix},
\qquad
\mathbf{q}_2=\frac{1}{\sqrt2}\begin{bmatrix}1\\-1\end{bmatrix}
$$

Check: $\mathbf{q}_1\cdot\mathbf{q}_2=\tfrac12(1-1)=0$  and both have length 1 .

#### Classical versus modified Gram-Schmidt

There is an important numerical issue. In exact arithmetic, classical Gram-Schmidt produces an orthonormal basis. In floating-point arithmetic, rounding errors can make the computed vectors lose orthogonality, especially when the original vectors are nearly linearly dependent.

- **Modified Gram-Schmidt** changes the order of projection and subtraction to improve numerical behaviour.
- For large numerical problems, **Householder QR** is often preferred because it generally provides the strongest numerical stability.

**Applications:** coordinate transformations, rotation matrices, PCA, signal processing, computer vision, numerical optimization.

**Key takeaway:** Gram-Schmidt turns any independent set into a clean, perpendicular, unit-length coordinate system.

**Bridge to the next question:** Once the columns are orthonormal, can we store the orthogonal directions and the coefficients needed to reconstruct the original matrix? This produces QR decomposition and a practical route to least squares.

---

## 11. QR Decomposition and Least Squares

Gram-Schmidt does more than produce vectors; recording what it does gives a matrix factorization.

### 11.1 QR decomposition

$$
\boxed{A=QR}
$$

where

- $Q$ has **orthonormal columns**,
- $R$ is **upper triangular**.

For an $m\times n$ matrix with $m\ge n$ and full column rank, the *reduced* QR has $Q\in\mathbb{R}^{m\times n}$, $R\in\mathbb{R}^{n\times n}$, and $Q^TQ=I$.

#### Why does QR work?

Orthogonalizing the columns of $A$ with Gram-Schmidt gives the columns of $Q$. The coefficients used to express the original columns in terms of those orthonormal vectors become the entries of $R$. In fact

$$
R=Q^TA
$$

This is why QR is directly connected to Gram-Schmidt.

**Worked example.** Use the columns from Section 10.4, $A=\begin{bmatrix}1&1\\1&0\end{bmatrix}$:

$$
Q=\frac{1}{\sqrt2}\begin{bmatrix}1&1\\1&-1\end{bmatrix},\qquad
R=Q^TA=\begin{bmatrix}\sqrt2&\tfrac{1}{\sqrt2}\\[2pt]0&\tfrac{1}{\sqrt2}\end{bmatrix}
$$

Multiplying $QR$ returns $A$ .

#### Rotation matrices are orthogonal matrices

A rotation matrix has orthonormal columns and satisfies

$$
\boxed{R^TR=I}
$$

and for a proper 2D or 3D rotation $\det(R)=1$. This explains why rotation matrices **preserve vector lengths and angles**: $\lVert R\mathbf{x}\rVert^2=\mathbf{x}^TR^TR\mathbf{x}=\lVert\mathbf{x}\rVert^2$.

**Robotics example.** Over many updates, an estimated orientation matrix drifts slightly away from being a true rotation because of rounding errors. Running Gram-Schmidt or QR on its columns *re-orthonormalizes* it, restoring $R^TR=I$.

### 11.2 Least squares

Suppose we need to solve $A\mathbf{x}=\mathbf{b}$ but the system is **overdetermined**: more equations than unknowns. This is the normal situation with real, noisy measurements. An exact solution may not exist, so instead we seek the best fit:

$$
\min_{\mathbf{x}}\lVert A\mathbf{x}-\mathbf{b}\rVert_2^2
$$

Setting the gradient to zero gives the **normal equations**

$$
A^TA\,\mathbf{x}=A^T\mathbf{b}
$$

**Solving via QR.** Substitute $A=QR$:

$$
\lVert A\mathbf{x}-\mathbf{b}\rVert_2^2=\lVert QR\mathbf{x}-\mathbf{b}\rVert_2^2
$$

Because $Q$ has orthonormal columns, the least-squares solution satisfies

$$
\boxed{R\mathbf{x}=Q^T\mathbf{b}}
$$

This is an upper-triangular system, solved quickly by back-substitution. It is generally preferable to forming the normal equations explicitly, because forming $A^TA$ can worsen numerical conditioning (Section 19).

**Important:** this reduced-QR derivation assumes **full column rank**. Rank-deficient problems require additional care, such as pivoted QR or SVD.

#### Worked example: calibrating a distance sensor

A range sensor is tested at three known distances $t=0,1,2$ m and gives readings $1,3,4$. Fit a line $y=c_0+c_1t$:

$$
A=\begin{bmatrix}1&0\\1&1\\1&2\end{bmatrix},\qquad
\mathbf{b}=\begin{bmatrix}1\\3\\4\end{bmatrix}
$$

$$
A^TA=\begin{bmatrix}3&3\\3&5\end{bmatrix},\quad
A^T\mathbf{b}=\begin{bmatrix}8\\11\end{bmatrix}
\;\Rightarrow\;
\begin{bmatrix}c_0\\c_1\end{bmatrix}=\frac16\begin{bmatrix}5&-3\\-3&3\end{bmatrix}\begin{bmatrix}8\\11\end{bmatrix}=\begin{bmatrix}7/6\\3/2\end{bmatrix}
$$

The best-fit line is $y\approx1.167+1.5\,t$. No line passes through all three points, but this one minimizes the total squared error.

```python
import numpy as np

A = np.array([[1, 0], [1, 1], [1, 2]], dtype=float)
b = np.array([1, 3, 4], dtype=float)

x, residuals, rank, sing_vals = np.linalg.lstsq(A, b, rcond=None)
print(x)        # [1.1667 1.5]

Q, R = np.linalg.qr(A)               # reduced QR
print(np.linalg.solve(R, Q.T @ b))   # same answer via R x = Q^T b
```

**AI example.** Linear regression *is* least squares: $A$ is the data matrix $X$, $\mathbf{x}$ the weights, $\mathbf{b}$ the targets. Robotics uses it for sensor calibration, trajectory fitting and estimating a pose from many noisy point correspondences.

**Key takeaway:** QR gives a stable way to solve overdetermined (noisy) systems by solving a triangular system $R\mathbf{x}=Q^T\mathbf{b}$.

**Bridge to the next question:** Least squares finds a best fit, but it does not yet explain the dominant directions of a transformation or a system's natural modes. Are there special directions that a matrix only stretches or shrinks?

---

## 12. Eigenvalues and Eigenvectors

So far we have asked what a matrix does to *every* vector. Now ask a sharper question.

Imagine a robot moving in a 2D environment. Its position is represented by a vector, and a mathematical transformation changes that vector. Usually the transformation changes both its **magnitude and direction**. But are there special directions in which a vector does **not change direction**, even after the transformation?

Yes. These special directions are **eigenvectors**. Along them the matrix acts as a simple stretch, shrink or flip. The scale factor is the **eigenvalue**.

### 12.1 Definition

For a square matrix $A$:

$$
\boxed{A\mathbf{v}=\lambda\mathbf{v}}
$$

where

- $A$ = transformation matrix,
- $\mathbf{v}\neq\mathbf{0}$ = eigenvector,
- $\lambda$ = eigenvalue.

Multiplying $A$ by an eigenvector is equivalent to multiplying that vector by the scalar $\lambda$.

### 12.2 How to find them

Rewrite as $(A-\lambda I)\mathbf{v}=\mathbf{0}$. A nonzero solution exists only if $A-\lambda I$ is singular, so

$$
\det(A-\lambda I)=0\qquad(\text{the characteristic equation})
$$

**Running example** used throughout Sections 12-13:

$$
A=\begin{bmatrix}4&1\\2&3\end{bmatrix}
$$

$$
\det\begin{bmatrix}4-\lambda&1\\2&3-\lambda\end{bmatrix}=(4-\lambda)(3-\lambda)-2=\lambda^2-7\lambda+10=(\lambda-5)(\lambda-2)
$$

So $\lambda_1=5$ and $\lambda_2=2$. The eigenvectors come from $(A-\lambda I)\mathbf{v}=\mathbf{0}$:

- $\lambda=5$: $\begin{bmatrix}-1&1\\2&-2\end{bmatrix}\mathbf{v}=\mathbf{0}\Rightarrow\mathbf{v}_1=\begin{bmatrix}1\\1\end{bmatrix}$
- $\lambda=2$: $\begin{bmatrix}2&1\\2&1\end{bmatrix}\mathbf{v}=\mathbf{0}\Rightarrow\mathbf{v}_2=\begin{bmatrix}1\\-2\end{bmatrix}$

Check: $A\mathbf{v}_1=[5,5]^T=5\mathbf{v}_1$  and $A\mathbf{v}_2=[2,-4]^T=2\mathbf{v}_2$ .

### 12.3 Important properties

**Property 1: sum of eigenvalues = trace.** The trace is the sum of the main-diagonal elements.

$$
\boxed{\sum\lambda_i=\mathrm{tr}(A)}
$$

For our example: $5+2=7=4+3$ .

**Property 2: product of eigenvalues = determinant.**

$$
\boxed{\prod\lambda_i=\det(A)}
$$

For our example: $5\times2=10$ and $\det(A)=4(3)-1(2)=10$ .

**Property 3: triangular matrices.** The eigenvalues of an upper or lower triangular matrix are its diagonal entries. For $\begin{bmatrix}2&3\\0&5\end{bmatrix}$ the eigenvalues are $2$ and $5$.

**Property 4: zero eigenvalue.** If a matrix has an eigenvalue of zero, its determinant is zero, so it is **singular** (this links back to Section 7).

**Property 5: symmetric matrices.** A real symmetric matrix has **real** eigenvalues and can be diagonalized using an **orthonormal** basis of eigenvectors. This is particularly important for PCA (Section 15).

### 12.4 Where eigenvalues appear

**Robotics example: stability.** A linearized discrete-time system $\mathbf{x}_{k+1}=A\mathbf{x}_k$ is stable if and only if every eigenvalue satisfies $\lvert\lambda\rvert<1$. Our example matrix has eigenvalues 5 and 2, so any component along those eigenvectors grows each step: unstable. A controller's job is to choose gains that move the eigenvalues of the closed-loop matrix inside the stable region. Eigenvalues also give the natural vibration frequencies of a robot arm's structure (vibration modes), which matter for fast, smooth motion.

**AI example.** The eigenvectors of a data covariance matrix are the principal components (Section 15). The eigenvalues of a loss function's Hessian describe how steep or flat the training landscape is in each direction, and Google's PageRank is an eigenvector computation.

**Key takeaway:** Eigenvectors are the directions a matrix only stretches; eigenvalues are the stretch factors. Their sum is the trace and their product is the determinant.

**Bridge to the next question:** If we use eigenvectors as a new coordinate basis, can the transformation become a set of independent scalar operations? That is the motivation for diagonalization.

---

## 13. Diagonalization

If a matrix is simple along its eigenvector directions, why not use those directions as the coordinate system? That is **diagonalization**: representing a matrix in a simpler diagonal form via a change of basis.

If a square matrix has enough linearly independent eigenvectors, we can write

$$
\boxed{A=PDP^{-1}}
$$

where

- $A$ = original matrix,
- $P$ = matrix whose columns are the eigenvectors,
- $D$ = diagonal matrix of the corresponding eigenvalues,
- $P^{-1}$ = inverse of $P$.

### Worked example

Using $A=\begin{bmatrix}4&1\\2&3\end{bmatrix}$ with $\mathbf{v}_1=[1,1]^T$ and $\mathbf{v}_2=[1,-2]^T$:

$$
P=\begin{bmatrix}1&1\\1&-2\end{bmatrix},\qquad
D=\begin{bmatrix}5&0\\0&2\end{bmatrix},\qquad
P^{-1}=\begin{bmatrix}2/3&1/3\\1/3&-1/3\end{bmatrix}
$$

Then $A=PDP^{-1}$.

### Why is this useful? Matrix powers

Powers of a matrix become easy:

$$
A^n=PD^nP^{-1},\qquad
D^n=\begin{bmatrix}5^n&0\\0&2^n\end{bmatrix}
$$

**Check for $n=2$:** directly, $A^2=\begin{bmatrix}18&7\\14&11\end{bmatrix}$. Via diagonalization, $PD^2P^{-1}$ with $D^2=\mathrm{diag}(25,4)$ gives the same matrix .

**Robotics example.** To predict a robot's state $k$ steps ahead under $\mathbf{x}_{k+1}=A\mathbf{x}_k$, we need $A^k\mathbf{x}_0$. Instead of $k$ multiplications, diagonalize once: each eigen-direction just scales by $\lambda_i^k$, and one can read off immediately which modes grow, decay or oscillate.

**AI example.** The behaviour of repeated multiplication explains **vanishing and exploding gradients** in recurrent networks: if the recurrent weight matrix has eigenvalues with $\lvert\lambda\rvert>1$, signals explode over many time steps; if $\lvert\lambda\rvert<1$, they vanish.

### Caveats

- Not every matrix is diagonalizable. For example $\begin{bmatrix}1&1\\0&1\end{bmatrix}$ has only one independent eigenvector direction.
- For a **real symmetric** matrix, the eigenvectors can be chosen orthonormal, giving the cleaner **orthogonal diagonalization** $A=Q\Lambda Q^T$ (revisited in Section 17.3).
- For general rectangular matrices, eigenvalues are not defined at all. That is the problem the next topic, SVD, solves.

**Key takeaway:** In the eigenvector basis, a complicated matrix becomes independent scalings, which makes powers, dynamics and stability easy to analyse.

**Bridge to the next question:** Eigen-decomposition requires a square matrix and enough independent eigenvectors. What if our robot's data matrix is rectangular, or the matrix cannot be diagonalized? We need a more general factorization.

---
## 14. Singular Value Decomposition (SVD)

Eigen-decomposition has two limits: it needs a **square** matrix, and not every square matrix can be diagonalized. Real data matrices and robot Jacobians are usually rectangular. The **Singular Value Decomposition** works for *every* real matrix.

Imagine a data set with thousands of features, where many features carry similar information. SVD can identify the directions that capture the most important structure in the data.

### 14.1 Definition

SVD stands for Singular Value Decomposition. It factorizes any real matrix into three matrices:

$$
\boxed{A=U\Sigma V^T}
$$

where

- $U$ = left singular vectors (orthogonal),
- $\Sigma$ = diagonal matrix of **singular values** $\sigma_1\ge\sigma_2\ge\dots\ge0$,
- $V^T$ = transpose of the right singular-vector matrix ($V$ is orthogonal).

For an $m\times n$ matrix in the full SVD: $U$ is $m\times m$, $\Sigma$ is $m\times n$, and $V$ is $n\times n$. The singular values are **non-negative**.

### 14.2 Geometric meaning

Think of a matrix transformation as three operations:

1. **Rotate** (or change the coordinate basis): $V^T$.
2. **Stretch or compress** along coordinate axes: $\Sigma$.
3. **Rotate** (or change the basis) again: $U$.

SVD separates these effects mathematically. It maps the unit circle to an ellipse whose axes are the singular values.

### 14.3 Connection to eigenvalues

Substituting $A=U\Sigma V^T$ and using $U^TU=I$:

$$
A^TA=V\,(\Sigma^T\Sigma)\,V^T,\qquad AA^T=U\,(\Sigma\Sigma^T)\,U^T
$$

These are eigen-decompositions of symmetric matrices, so $V$ holds the eigenvectors of $A^TA$ and $U$ holds the eigenvectors of $AA^T$.

So the singular values are the **square roots of the eigenvalues of $A^TA$**: $\sigma_i=\sqrt{\lambda_i(A^TA)}$.

### 14.4 Worked example

$$
A=\begin{bmatrix}3&0\\4&5\end{bmatrix}
\;\Rightarrow\;
A^TA=\begin{bmatrix}25&20\\20&25\end{bmatrix}
$$

The eigenvalues of $A^TA$ are $45$ and $5$ (trace 50, determinant 225), so

$$
\sigma_1=\sqrt{45}\approx6.708,\qquad\sigma_2=\sqrt5\approx2.236
$$

The right singular vectors are the eigenvectors of $A^TA$: $\mathbf{v}_1=\tfrac1{\sqrt2}[1,1]^T$ and $\mathbf{v}_2=\tfrac1{\sqrt2}[1,-1]^T$. The left singular vectors follow from $\mathbf{u}_i=A\mathbf{v}_i/\sigma_i$:

$$
\mathbf{u}_1=\tfrac1{\sqrt{10}}\begin{bmatrix}1\\3\end{bmatrix},\qquad
\mathbf{u}_2=\tfrac1{\sqrt{10}}\begin{bmatrix}3\\-1\end{bmatrix}
$$

Check: the product of singular values $6.708\times2.236=15=\lvert\det A\rvert$ .

**Low-rank approximation.** Keeping only the largest singular value gives the best rank-1 approximation:

$$
A_1=\sigma_1\mathbf{u}_1\mathbf{v}_1^T=\begin{bmatrix}1.5&1.5\\4.5&4.5\end{bmatrix}
$$

and the approximation error (in the 2-norm) is exactly the discarded singular value, $\sigma_2\approx2.236$. This is the **Eckart-Young theorem**: truncating the SVD gives the best possible low-rank approximation.

### 14.5 What SVD reveals

| Quantity | Meaning |
|---|---|
| Number of nonzero $\sigma_i$ | **Rank** of $A$ |
| $\sigma_{\max}/\sigma_{\min}$ | **Condition number** (how sensitive solving $A\mathbf{x}=\mathbf{b}$ is) |
| Very small $\sigma_i$ | The matrix is nearly singular in that direction |
| Right singular vectors for $\sigma_i=0$ | Basis of the **null space** |
| Left singular vectors for $\sigma_i>0$ | Basis of the **column space** |

### 14.6 Applications

**General:**

- Dimensionality reduction and PCA
- Image compression
- Noise reduction
- Recommendation systems
- Latent semantic analysis
- Numerical solutions of least-squares problems

**Robotics:**

- Robot calibration
- Solving inverse kinematics using pseudoinverses (Section 18)
- Estimating geometric transformations, such as the best rotation aligning two point clouds (the Kabsch/Procrustes method)
- Analysing ill-conditioned systems
- Identifying poorly observable directions in estimation problems

**Robotics example.** For a manipulator Jacobian $J$, the smallest singular value $\sigma_{\min}(J)$ measures how close the arm is to a singularity. As $\sigma_{\min}\to0$ the arm loses mobility in one direction; the singular vectors say *which* direction. The singular values and vectors define the manipulability ellipsoid.

**AI example.** Compressing an image or a neural-network weight matrix by keeping only the top $k$ singular values stores far fewer numbers while keeping most of the information.

```python
import numpy as np

A = np.array([[3., 0.], [4., 5.]])
U, S, Vt = np.linalg.svd(A)
print(S)                      # [6.708 2.236]
A1 = S[0] * np.outer(U[:, 0], Vt[0])   # best rank-1 approximation
print(np.linalg.cond(A))      # 3.0  (= 6.708 / 2.236)
```

**Key takeaway:** SVD = rotate, stretch, rotate. It works for any matrix and exposes rank, conditioning, null space and the best low-rank approximation.

**Bridge to the next question:** SVD describes how a matrix transforms directions. For a robot's collected dataset, can we use those directions to retain the most informative variation while reducing the number of features? This is the goal of PCA.

---

## 15. Principal Component Analysis (PCA)

SVD and eigenvalues now combine into one of the most widely used tools in AI.

Suppose we have a data set containing two features:

- robot motor current,
- robot motor temperature.

These features may be **correlated**. If both carry similar information, we may be able to represent the data with fewer dimensions.

**PCA** is a dimensionality-reduction technique that finds the **directions of maximum variance** in the data.

### 15.1 Basic PCA procedure

1. Collect the data set.
2. **Center** each feature by subtracting its mean.
3. Calculate the **covariance matrix**.
4. Calculate the **eigenvalues and eigenvectors** of the covariance matrix.
5. **Sort** eigenvectors by descending eigenvalue.
6. **Select** the most important principal components.
7. **Project** the data onto the selected components.

The largest eigenvalue corresponds to the direction with the greatest variance, and the corresponding eigenvector is that direction.

This works smoothly because a covariance matrix is **real symmetric** (Section 12.3, Property 5): its eigenvalues are real and its eigenvectors are orthonormal.

### 15.2 Worked example

Suppose that, after centering and scaling, the covariance of (motor current, motor temperature) is

$$
C=\begin{bmatrix}4&3\\3&4\end{bmatrix}
$$

The characteristic equation is $\lambda^2-8\lambda+7=0$, so $\lambda_1=7$ and $\lambda_2=1$. The eigenvectors are

$$
\mathbf{w}_1=\tfrac1{\sqrt2}\begin{bmatrix}1\\1\end{bmatrix}\ (\lambda_1=7),\qquad
\mathbf{w}_2=\tfrac1{\sqrt2}\begin{bmatrix}1\\-1\end{bmatrix}\ (\lambda_2=1)
$$

The first principal component, "current and temperature rise together", explains

$$
\frac{7}{7+1}=87.5\%
$$

of the total variance. We can compress the two features into one number $z=\mathbf{w}_1^T\mathbf{x}$ and lose only 12.5% of the variance.

### 15.3 PCA through SVD

If $X_c$ is the centered $n\times d$ data matrix with SVD $X_c=U\Sigma V^T$, then

- the columns of $V$ are the principal directions,
- the variances are $\sigma_i^2/(n-1)$,
- the projected data are $X_cV_k$ (first $k$ columns).

This is how libraries compute PCA, because SVD is more numerically reliable than forming the covariance matrix.

```python
import numpy as np

def pca(X, k):
    Xc = X - X.mean(axis=0)                      # step 2: center
    U, S, Vt = np.linalg.svd(Xc, full_matrices=False)
    explained = S**2 / (len(X) - 1)              # eigenvalues of covariance
    Z = Xc @ Vt[:k].T                            # project onto top-k directions
    return Z, explained
```

**AI example.** PCA is used to visualize high-dimensional embeddings in 2D, to remove noisy or redundant features before training, and to speed up learning.

**Robotics example.** Fitting a plane to a LiDAR point cloud: the eigenvector with the *smallest* eigenvalue of the points' covariance is the surface normal. A robot compresses thousands of sensor channels or joint-trajectory samples into a few principal "movement synergies".

**Caution:** PCA is sensitive to feature scale. Standardize features with different units (amps vs. degrees) first.

**Key takeaway:** PCA = eigenvectors of the covariance matrix = right singular vectors of the centered data.

**Bridge to the next question:** PCA tells us which directions contain the most variance. But when we build an optimisation objective from errors and penalties, how can we tell whether the resulting cost surface has a well-defined minimum?

---

## 16. Quadratic Forms and Positive Definite Matrices

PCA used symmetric matrices. We now ask which symmetric matrices are "well-behaved" for optimization.

### 16.1 Motivation: a cost for joint movement

Consider a robot arm with joint angles

$$
\mathbf{q}=\begin{bmatrix}q_1\\q_2\end{bmatrix}
$$

and a cost function that penalizes large joint movements:

$$
J(\mathbf{q})=3q_1^2+2q_1q_2+2q_2^2
$$

We want this cost to satisfy:

- $J(\mathbf{q})=0$ when there is no movement,
- $J(\mathbf{q})>0$ for every nonzero movement,
- the cost never becomes negative.

This is exactly the behaviour of a **positive definite** quadratic form. A matrix is not just a collection of numbers; its properties tell us whether an optimization cost is well-behaved, whether a solution is unique, and whether certain numerical algorithms are appropriate.

### 16.2 Quadratic forms

A **quadratic form** has the form

$$
\boxed{J(\mathbf{x})=\mathbf{x}^TA\mathbf{x}}
$$

where $\mathbf{x}$ is a vector, $A$ is a square matrix and $J(\mathbf{x})$ is a scalar.

The cost above is $\mathbf{q}^TA\mathbf{q}$ with the symmetric matrix $A=\begin{bmatrix}3&1\\1&2\end{bmatrix}$ (the cross-term $2q_1q_2$ is split as $1+1$ between the off-diagonal entries).

**Why are quadratic forms important in robotics and AI?** They appear in:

1. joint-movement penalties,
2. robot trajectory optimization,
3. model predictive control (MPC),
4. state-estimation uncertainty,
5. mechanical energy and stability analysis,
6. least-squares optimization.

For instance, a simplified trajectory cost is

$$
J=\sum_{k=0}^{N}\left(\mathbf{e}_k^TQ\,\mathbf{e}_k+\mathbf{u}_k^TR\,\mathbf{u}_k\right)
$$

Here $Q$ penalizes state-tracking errors and $R$ penalizes control effort. Their mathematical properties strongly influence the optimization problem.

**AI example.** The squared-error loss $\lVert A\mathbf{x}-\mathbf{b}\rVert^2$ is a quadratic form in $\mathbf{x}$; weight decay adds $\lambda\mathbf{w}^T\mathbf{w}$, a quadratic form with $A=\lambda I$; Gaussian likelihoods contain $(\mathbf{x}-\boldsymbol\mu)^T\Sigma^{-1}(\mathbf{x}-\boldsymbol\mu)$.

### 16.3 Positive, negative and indefinite matrices

For a real **symmetric** matrix $A$, examine $\mathbf{x}^TA\mathbf{x}$ for nonzero $\mathbf{x}$:

| Classification | Condition |
|---|---|
| Positive definite (PD) | Always $>0$ |
| Positive semidefinite (PSD) | Always $\ge0$ |
| Negative definite | Always $<0$ |
| Negative semidefinite | Always $\le0$ |
| Indefinite | Positive for some vectors and negative for others |

The symmetry condition matters: the standard eigenvalue tests below are stated for real symmetric matrices.

### 16.4 How to test positive definiteness

#### Method 1: eigenvalue test

$$
A\succ0\iff\lambda_i>0\ \text{for every } i
$$

- All eigenvalues nonnegative → positive semidefinite.
- All eigenvalues negative → negative definite.
- Eigenvalues of both signs → indefinite.

For $A=\begin{bmatrix}3&1\\1&2\end{bmatrix}$:

$$
\det(A-\lambda I)=(3-\lambda)(2-\lambda)-1=\lambda^2-5\lambda+5=0
\;\Rightarrow\;
\lambda_{1,2}=\frac{5\pm\sqrt5}{2}\approx3.618,\ 1.382
$$

Both eigenvalues are positive, so $A$ is **positive definite**, and so is our joint-movement cost.

#### Method 2: Sylvester's criterion

A real symmetric matrix is positive definite if and only if **all its leading principal minors are positive**. For $\begin{bmatrix}a&b\\b&c\end{bmatrix}$:

$$
a>0,\qquad ac-b^2>0
$$

Check: $3>0$ and $3\cdot2-1^2=5>0$ .

For a $3\times3$ matrix, check the top-left $1\times1$ determinant, the top-left $2\times2$ determinant and the full $3\times3$ determinant; all three must be positive.

**Important:** checking only the determinant is **not** sufficient. For example $\mathrm{diag}(-1,-1)$ has $\det=1>0$ but is negative definite.

#### Method 3: Cholesky factorization

A real symmetric positive definite matrix can be written

$$
\boxed{A=LL^T}
$$

where $L$ is lower triangular with positive diagonal entries. For $A=\begin{bmatrix}4&2\\2&3\end{bmatrix}$ assume $L=\begin{bmatrix}l_{11}&0\\l_{21}&l_{22}\end{bmatrix}$. Then

$$
LL^T=\begin{bmatrix}l_{11}^2&l_{11}l_{21}\\l_{11}l_{21}&l_{21}^2+l_{22}^2\end{bmatrix}
$$

Equating entries: $l_{11}^2=4\Rightarrow l_{11}=2$; $2l_{21}=2\Rightarrow l_{21}=1$; $1+l_{22}^2=3\Rightarrow l_{22}=\sqrt2$. Hence

$$
\boxed{L=\begin{bmatrix}2&0\\1&\sqrt2\end{bmatrix}}
$$

Verify: $LL^T=\begin{bmatrix}4&2\\2&3\end{bmatrix}$ .

This factorization exists for every real symmetric positive definite matrix. For a positive *semi*definite matrix, ordinary Cholesky may fail or need a modified factorization. A successful Cholesky factorization with positive diagonal entries is a convenient numerical check for positive definiteness.

### 16.5 Geometric interpretation: quadratic surfaces

Fix $J(\mathbf{x})=\mathbf{x}^TA\mathbf{x}=c$ with $c>0$. For a 2D positive definite $A$, this is an **ellipse centred at the origin**.

- The **eigenvectors** give the principal directions of the ellipse.
- The **eigenvalues** say how rapidly the cost increases along those directions.

For $A=\begin{bmatrix}3&1\\1&2\end{bmatrix}$ ($\lambda_1=3.618$, $\lambda_2=1.382$), the cost rises fastest along the eigenvector for the larger eigenvalue (the ellipse is narrowest there). The shape of the cost surface affects how an optimization algorithm moves toward its minimum.

### 16.6 Connection to gradient descent

For a symmetric $A$ and $J(\mathbf{x})=\mathbf{x}^TA\mathbf{x}$:

$$
\nabla J=2A\mathbf{x},\qquad\nabla^2J=2A
$$

If $A$ is positive definite, the Hessian is positive definite, so $J$ is **strictly convex** and has a **unique global minimum** at $\mathbf{x}^*=\mathbf{0}$. This is one reason positive definite matrices are so important in optimization.

Gradient descent $\mathbf{x}\leftarrow\mathbf{x}-\alpha\,2A\mathbf{x}$ converges when $\alpha<1/\lambda_{\max}$, and the speed depends on the ratio $\kappa=\lambda_{\max}/\lambda_{\min}$. Here $\kappa\approx2.62$, a gentle bowl; a very elongated ellipse (large $\kappa$) makes the algorithm zig-zag and converge slowly.

**Robotics example.** In LQR/MPC, $Q$ must be PSD and $R$ PD so the optimal control problem has a unique, well-defined solution. Covariance matrices in a Kalman filter must be PSD; a numerically non-PSD covariance is a classic cause of filter divergence.

**Key takeaway:** Positive definite ⇒ all eigenvalues positive ⇒ bowl-shaped cost ⇒ unique minimum. Test it with eigenvalues, Sylvester's criterion, or Cholesky.

**Bridge to the next question:** Once we know a matrix has useful structure, can we factor it so that repeated engineering calculations become faster and more reliable? This leads to LU, Cholesky and eigenvalue decompositions.

---

## 17. Matrix Decompositions: LU, Cholesky and Eigen

Many of the factorizations we met share one idea: **express a matrix as a product of simpler matrices**. Instead of repeatedly operating on a complicated matrix, use its factors to solve equations, understand structure, reduce computation or improve numerical reliability.

| Decomposition | Form | Main purpose |
|---|---|---|
| **LU** | $A=LU$ | Solve systems of linear equations |
| **QR** | $A=QR$ | Least-squares problems and orthogonalization (Section 11) |
| **Cholesky** | $A=LL^T$ | Efficiently solve systems with positive definite matrices |
| **Eigenvalue decomposition** | $A=V\Lambda V^{-1}$ | Understand matrix directions and scaling |
| **SVD** | $A=U\Sigma V^T$ | Rank, geometry, low-rank approximation (Section 14) |

QR was covered in Section 11 and SVD in Section 14; the remaining three are described here.

### 17.1 LU decomposition

LU factorization expresses a square matrix as

$$
\boxed{A=LU}
$$

where $L$ is **lower triangular** (with ones on the diagonal) and $U$ is **upper triangular**. It is Gaussian elimination (Section 8.2) saved in matrix form. In practical numerical computation, **pivoting** is often required:

$$
PA=LU
$$

where $P$ is a permutation matrix (row swaps).

**Worked example.** $A=\begin{bmatrix}2&1\\4&3\end{bmatrix}$. We want $L=\begin{bmatrix}1&0\\l&1\end{bmatrix}$ and $U=\begin{bmatrix}u_{11}&u_{12}\\0&u_{22}\end{bmatrix}$.

- First row: $u_{11}=2$, $u_{12}=1$.
- Elimination multiplier: $l=4/2=2$.
- Remaining entry: $u_{22}=3-(2)(1)=1$.

$$
L=\begin{bmatrix}1&0\\2&1\end{bmatrix},\quad
U=\begin{bmatrix}2&1\\0&1\end{bmatrix},\quad
LU=\begin{bmatrix}2&1\\4&3\end{bmatrix}=A
$$

This is the same multiplier 2 we used in the Gaussian-elimination example. To solve $A\mathbf{x}=\mathbf{b}$ with $\mathbf{b}=[5,11]^T$: solve $L\mathbf{y}=\mathbf{b}$ (forward substitution: $y_1=5$, $y_2=11-10=1$), then $U\mathbf{x}=\mathbf{y}$ (back substitution: $x_2=1$, $x_1=2$).

**Robotics application.** In a control or estimation loop, the coefficient matrix is often the same while the right-hand side changes every step. Factorize **once**, then reuse $L$ and $U$ for each new $\mathbf{b}$, which is much cheaper than solving from scratch, provided the matrix remains unchanged.

### 17.2 Cholesky decomposition

For a symmetric positive definite matrix we derived $A=LL^T$ in Section 16.4. It is especially useful for solving $A\mathbf{x}=\mathbf{b}$: instead of solving the original system directly, solve two triangular systems

$$
L\mathbf{y}=\mathbf{b}\quad\text{(forward substitution)},\qquad
L^T\mathbf{x}=\mathbf{y}\quad\text{(backward substitution)}
$$

**Example.** With $A=\begin{bmatrix}4&2\\2&3\end{bmatrix}$, $L=\begin{bmatrix}2&0\\1&\sqrt2\end{bmatrix}$ and $\mathbf{b}=[2,5]^T$: $y_1=1$, $y_2=(5-1)/\sqrt2=2\sqrt2$; then $x_2=2$, $x_1=(1-2)/2=-0.5$. Check: $A\mathbf{x}=[4(-0.5)+2(2),\;2(-0.5)+3(2)]^T=[2,5]^T$ .

It needs roughly half the work of LU.

**Robotics application.** Quadratic optimization (MPC solvers) and covariance computations. Cholesky is also used to **sample** from a Gaussian with covariance $\Sigma=LL^T$: draw $\mathbf{z}\sim\mathcal{N}(0,I)$ and compute $\boldsymbol\mu+L\mathbf{z}$. This is how particle filters and Monte-Carlo simulations generate correlated noise.

### 17.3 Eigenvalue decomposition

For a diagonalizable matrix (Section 13):

$$
\boxed{A=V\Lambda V^{-1}}
$$

where the columns of $V$ are eigenvectors and $\Lambda$ is the diagonal matrix of eigenvalues. For a **real symmetric** matrix the eigenvectors can be chosen orthonormal, giving

$$
A=Q\Lambda Q^T
$$

called **orthogonal diagonalization**. Why is it useful? It transforms a *coupled* linear operation into *independent* scaling operations along the eigenvector directions. This is central to understanding PCA (Section 15), stability and general matrix behaviour.

**Key takeaway:** Factor once, solve many times. LU for general square systems, Cholesky for positive definite ones (fastest), QR for least squares, SVD for rank-deficient or ill-conditioned problems.

**Bridge to the next question:** What if no ordinary inverse exists, because the system is rectangular or redundant? We need a generalised inverse that still gives a meaningful solution.

---
## 18. The Pseudoinverse

For a square non-singular matrix the ordinary inverse satisfies

$$
AA^{-1}=A^{-1}A=I
$$

But what if:

- the matrix is **rectangular**?
- the matrix is **singular**?
- the system has **infinitely many** solutions?
- there is **no exact** solution?

Then the ordinary inverse may not exist. The **Moore-Penrose pseudoinverse**, written $A^+$, is a generalised inverse defined for **every** real matrix, including rectangular and rank-deficient ones.

The pseudoinverse solution is

$$
\boxed{\mathbf{x}^*=A^+\mathbf{b}}
$$

and it has an important property:

- For an **inconsistent** system, it gives a **least-squares** solution.
- Among all least-squares solutions, it gives the one with **minimum Euclidean norm**.

### 18.1 The four Moore-Penrose conditions

The pseudoinverse is the unique matrix $A^+$ satisfying

$$
AA^+A=A,\qquad A^+AA^+=A^+,\qquad(AA^+)^T=AA^+,\qquad(A^+A)^T=A^+A
$$

These conditions define it uniquely. You do not need to memorize them blindly: they generalise the useful properties of an ordinary inverse while also working for rectangular and singular matrices.

### 18.2 How to calculate a pseudoinverse

**Case 1: full column rank** (more equations than unknowns, independent columns)

$$
\boxed{A^+=(A^TA)^{-1}A^T}
$$

This is the same expression that appeared in the least-squares solution (Section 11.2).

**Case 2: full row rank** (fewer equations than unknowns, independent rows)

$$
\boxed{A^+=A^T(AA^T)^{-1}}
$$

This is particularly useful for **underdetermined** systems.

*Example.* For $A=\begin{bmatrix}1&1\end{bmatrix}$ (one equation, two unknowns): $A^+=\begin{bmatrix}1\\1\end{bmatrix}\tfrac12=\begin{bmatrix}0.5\\0.5\end{bmatrix}$. To solve $x_1+x_2=2$, the pseudoinverse gives $\mathbf{x}=[1,1]^T$, the solution of smallest length among infinitely many.

**Case 3: general matrix** (including rank-deficient)

$$
\boxed{A^+=V\Sigma^+U^T}
$$

computed from the SVD (Section 14). $\Sigma^+$ is obtained by **inverting the nonzero singular values** and leaving zero singular values as zero (then transposing the shape).

*Example (rank-deficient).* $A=\begin{bmatrix}1&2\\2&4\end{bmatrix}$ has rank 1 with $A=5\,\mathbf{u}\mathbf{u}^T$, $\mathbf{u}=\tfrac1{\sqrt5}[1,2]^T$, so

$$
A^+=\tfrac15\,\mathbf{u}\mathbf{u}^T=\frac1{25}\begin{bmatrix}1&2\\2&4\end{bmatrix}
$$

For $\mathbf{b}=[1,2]^T$: $\mathbf{x}=A^+\mathbf{b}=[0.2,\,0.4]^T$. Among all solutions of $x_1+2x_2=1$, this is the one with the smallest norm .

The pseudoinverse is deeply connected to SVD, and SVD provides a robust way to calculate it.

### 18.3 Why does this matter in robotics?

A **redundant robot arm** has more joints than the number of task-space constraints. For example, a 7-DOF manipulator may be asked to produce a 6-dimensional end-effector velocity. There are many joint-velocity combinations that produce the same hand motion (the null space of Section 9).

The pseudoinverse of the Jacobian gives one particular solution, the **minimum-norm joint-velocity solution**:

$$
\dot{\mathbf{q}}=J^+\dot{\mathbf{x}}
$$

The pseudoinverse does *not* automatically optimize other objectives such as collision avoidance or joint-limit avoidance. Those require additional methods. The standard extension adds a **null-space term**:

$$
\dot{\mathbf{q}}=J^+\dot{\mathbf{x}}+(I-J^+J)\,\dot{\mathbf{q}}_0
$$

Here $(I-J^+J)$ projects any secondary motion $\dot{\mathbf{q}}_0$ (e.g., "move away from the joint limit") onto the null space of $J$, so it does not disturb the hand motion at all. Near a singularity the plain pseudoinverse produces huge joint velocities, so robots commonly use **damped least squares**, $J^T(JJ^T+\lambda^2I)^{-1}$, which trades a small tracking error for bounded joint speeds.

**AI example.** The closed-form linear-regression weights are $\mathbf{w}=X^+\mathbf{y}$. When features are redundant ($X^TX$ singular), the pseudoinverse still returns the minimum-norm weights, which is a form of implicit regularisation.

**Key takeaway:** The pseudoinverse solves *any* linear system in the best-fit, smallest-size sense; in robotics it is the workhorse of redundant-arm inverse kinematics.

**Bridge to the next question:** The pseudoinverse gives a mathematical answer, but which numerical method should a real controller use when the data are noisy or nearly singular? We now compare practical solvers.

---

## 19. Choosing a Least-Squares Method in Practice

The pseudoinverse formula for full column rank suggests solving the **normal equations**

$$
A^TA\,\mathbf{x}=A^T\mathbf{b}
$$

Is that a good idea numerically? This is an important engineering decision.

### 19.1 The condition-number problem

The condition number measures how much errors in the data are amplified in the solution. For full column rank in the 2-norm,

$$
\boxed{\kappa_2(A^TA)=\kappa_2(A)^2}
$$

This means the normal equations **square the condition number**. A poorly conditioned problem becomes even more numerically sensitive. For example, if $\kappa(A)=10^4$, the normal equations have $\kappa=10^8$, which can cost you roughly half of your available digits of precision.

### 19.2 Comparison of methods

| Method | Strength | Limitation |
|---|---|---|
| **Normal equations** | Simple, efficient in suitable cases | Can amplify numerical errors |
| **QR decomposition** | More numerically stable for full-rank least squares | Rank deficiency requires careful handling |
| **SVD** | Handles rank deficiency and reveals numerical rank | Often more computationally expensive |
| **`np.linalg.lstsq`** | Convenient, robust solver | Internal method is implementation-dependent |

**Practical rule:** Prefer a reliable least-squares solver such as `np.linalg.lstsq` over explicitly forming and inverting $A^TA$. For difficult or rank-deficient problems, SVD-based methods are especially useful.

```python
import numpy as np

A = np.array([[1, 0], [1, 1], [1, 2]], dtype=float)
b = np.array([1, 3, 4], dtype=float)

x_bad  = np.linalg.inv(A.T @ A) @ A.T @ b        # avoid: squares the condition number
x_good = np.linalg.lstsq(A, b, rcond=None)[0]    # preferred: stable solver
x_svd  = np.linalg.pinv(A) @ b                   # SVD-based pseudoinverse

print(np.linalg.cond(A), np.linalg.cond(A.T @ A))  # second is the square of the first
```

**Robotics /  AI example.** Camera calibration, SLAM back-ends, pose-graph optimization and neural-network fitting all reduce to huge least-squares problems. Production libraries use QR, Cholesky on carefully regularised systems, or SVD, never an explicit matrix inverse, because sensor data are noisy and often nearly degenerate.

**Key takeaway:** Do not invert $A^TA$. Use QR for well-conditioned full-rank problems and SVD when rank or conditioning is in doubt.

**Bridge to the next question:** We have now selected the tools needed to represent, transform, estimate and analyse the robot. The next step is to deepen the practical ideas that determine whether these methods behave reliably with real measurements.

---

## 20. Integration Checkpoint: Summary and Quick Reference

### 20.1 Returning to the six-joint arm

We began with a six-joint arm and asked how to compute and control its end-effector. Each concept answered one part:

| Question | Linear-algebra tool | Section |
|---|---|---|
| How do we store six joint angles together? | Vector $\mathbf{q}\in\mathbb{R}^6$ | 2 |
| How far is the target, and in which direction? | Magnitude, unit vector, `atan2` | 2, 4 |
| How do we compute hand pose and change frames? | Matrix products, rotation matrices | 6 |
| When does the arm lose a direction of motion? | Determinant, rank, singular values of $J$ | 7, 9, 14 |
| Which joint motions leave the hand fixed? | Null space | 9 |
| How do we solve for joint motions or fit noisy data? | Gaussian elimination, QR, least squares | 8, 11 |
| Is the motion stable, and what are its modes? | Eigenvalues, diagonalization | 12, 13 |
| How do we compress sensor data? | SVD, PCA | 14, 15 |
| Is my cost function well-behaved? | Positive definite matrices | 16 |
| How do we solve efficiently and reliably? | LU, Cholesky, QR, SVD | 17, 19 |
| What if the system is redundant or singular? | Pseudoinverse | 18 |

### 20.2 Concept map

| Concept | One-line meaning | Robotics use | AI use |
|---|---|---|---|
| Vector | Magnitude + direction, list of numbers | Pose, velocity, force | Feature, embedding |
| Dot product | Alignment, projection | Work, heading error | Neuron, attention, cosine similarity |
| Cross product | Perpendicular vector (3D) | Torque, normals | (Geometry in 3D vision) |
| Linear independence | No redundant vectors | Non-redundant sensors | No collinear features |
| Matrix | Linear transformation / data table | Kinematics, frame changes | Layers, datasets |
| Determinant | Volume scaling; 0 = collapse | Singular poses, handedness | Flow models, Gaussians |
| Inverse / Gaussian elimination | Undo transformation; solve $A\mathbf{x}=\mathbf{b}$ | Dynamics, circuits | Closed-form fits |
| Rank / null space | Reachable outputs / invisible inputs | Redundancy, self-motion | Low-rank structure |
| Orthonormal basis | Perpendicular unit axes | Rotations | PCA, orthogonal init |
| Gram-Schmidt / QR | Orthogonalize; stable solve | Re-orthonormalize rotations | Regression |
| Eigenvalues / eigenvectors | Directions only scaled | Stability, vibration modes | PCA, Hessian, PageRank |
| Diagonalization | Decouple into independent modes | $A^k$ prediction | RNN gradient behaviour |
| SVD | Rotate, stretch, rotate | Singularity, conditioning | Compression, LoRA |
| PCA | Max-variance directions | Point-cloud planes, synergies | Dimensionality reduction |
| Positive definite | Bowl-shaped cost | LQR/MPC, Kalman covariances | Convex losses |
| LU / Cholesky | Factor once, solve fast | Real-time control loops | Gaussian sampling, GPs |
| Pseudoinverse | Best-fit minimum-norm inverse | Redundant-arm IK | Min-norm regression |

### 20.3 Formula cheat sheet

| Topic | Formula |
|---|---|
| Magnitude | $\lVert\mathbf{v}\rVert=\sqrt{\sum v_i^2}$ |
| Direction (2D) | $\theta=\mathrm{atan2}(v_y,v_x)$ |
| Dot product | $\mathbf{a}\cdot\mathbf{b}=\lVert\mathbf{a}\rVert\lVert\mathbf{b}\rVert\cos\theta$ |
| Torque | $\boldsymbol\tau=\mathbf{r}\times\mathbf{F}$ |
| Unit vector | $\hat{\mathbf{a}}=\mathbf{a}/\lVert\mathbf{a}\rVert$ |
| Scalar projection | $\mathbf{A}\cdot\mathbf{B}/\lVert\mathbf{B}\rVert$ |
| Vector projection | $\dfrac{\mathbf{A}\cdot\mathbf{B}}{\lVert\mathbf{B}\rVert^2}\mathbf{B}$ |
| $2\times2$ determinant | $ad-bc$ |
| Singular matrix | $\det A=0$ |
| Rank-nullity | $\mathrm{rank}(A)+\mathrm{nullity}(A)=n$ |
| Gram-Schmidt | $\mathbf{u}_k=\mathbf{a}_k-\sum_{j<k}(\mathbf{q}_j^T\mathbf{a}_k)\mathbf{q}_j$ |
| QR least squares | $R\mathbf{x}=Q^T\mathbf{b}$ |
| Normal equations | $A^TA\mathbf{x}=A^T\mathbf{b}$ |
| Rotation matrix | $R^TR=I,\ \det R=1$ |
| Eigen equation | $A\mathbf{v}=\lambda\mathbf{v}$ |
| Trace / determinant | $\sum\lambda_i=\mathrm{tr}A$, $\prod\lambda_i=\det A$ |
| Diagonalization | $A=PDP^{-1}$, $A^n=PD^nP^{-1}$ |
| SVD | $A=U\Sigma V^T$, $\sigma_i=\sqrt{\lambda_i(A^TA)}$ |
| Quadratic form | $J=\mathbf{x}^TA\mathbf{x}$ |
| Cholesky | $A=LL^T$ |
| LU | $PA=LU$ |
| Pseudoinverse (col. rank) | $A^+=(A^TA)^{-1}A^T$ |
| Pseudoinverse (row rank) | $A^+=A^T(AA^T)^{-1}$ |
| Pseudoinverse (general) | $A^+=V\Sigma^+U^T$ |
| Conditioning | $\kappa_2(A^TA)=\kappa_2(A)^2$ |

### 20.4 Self-check questions

1. A velocity is $[6,8]^T$. What are its speed and heading? *(10, $\mathrm{atan2}(8,6)\approx53.1^\circ$)*
2. A 2-link arm has $q_2=0$. Is its Jacobian invertible? Why? *(No: $\det J=l_1l_2\sin q_2=0$.)*
3. A $3\times5$ Jacobian has rank 3. What is the dimension of its null space? *($5-3=2$.)*
4. A matrix has eigenvalues 3 and 0. Is it singular? *(Yes: the product of eigenvalues, the determinant, is 0.)*
5. Why should you avoid `inv(A.T @ A)` for regression? *(It squares the condition number; use `lstsq`, QR or SVD.)*
6. A symmetric matrix has eigenvalues $2,\,-1$. Is it a valid positive definite cost matrix? *(No: it is indefinite.)*




---

# Additional connected topics and engineering investigations

The following material was included after the original core chapters. It is retained in full and placed here as a connected extension. It deepens the ideas of magnitude, matrix amplification, conditioning, eigen-analysis, SVD and PCA. Use it to answer practical questions that arise when the ideal mathematical model is implemented on a real robot.

## 21. Vector norms and matrix norms

**Starting engineering question:** A robot controller reports an error vector. Is the error "large" because the total displacement is large, because one joint is far out of position, or because the sum of all joint deviations is large? The answer depends on how we measure magnitude. Norms make that choice explicit.


### 21.1 Vector norms

21.1.1 L1 norm – Manhattan norm
The L1 norm is the sum of the absolute values of all vector components.
\[
\boxed{
\|\mathbf x\|_1=\sum_{i=1}^{n}|x_i|
}
\]

Example:
\[
\mathbf x=
\begin{bmatrix}
3\\-4\\2
\end{bmatrix}
\]

\[
\|\mathbf x\|_1=|3|+|-4|+|2|
\]

\[
\boxed{\|\mathbf x\|_1=9}
\]

Engineering interpretation: It measures total absolute magnitude.

Applications include:
- Sparse optimization.
- L1 regularization in machine learning.
- Penalizing the total absolute control effort in a robot.
21.1.2 L2 norm – Euclidean norm
The L2 norm is the ordinary geometric length of a vector.
\[
\boxed{
\|\mathbf x\|_2=
\sqrt{\sum_{i=1}^{n}x_i^2}
}
\]

For our vector:
\[
\mathbf x=
\begin{bmatrix}
3\\-4\\2
\end{bmatrix}
\]

\[
\|\mathbf x\|_2=\sqrt{9+16+4}
\]

\[
\boxed{\|\mathbf x\|_2=\sqrt{29}\approx5.385}
\]

Applications:
- Robot joint displacement.
- Position error.
- Trajectory tracking error.
- Least-squares optimization.
21.1.3 L-infinity norm – Maximum norm
This norm measures the largest absolute component.
\[
\boxed{
\|\mathbf x\|_\infty=\max_i|x_i|
}
\]

For:
\[
\mathbf x=
\begin{bmatrix}
3\\-4\\2
\end{bmatrix}
\]

\[
\boxed{\|\mathbf x\|_\infty=4}
\]

Applications:
- Maximum joint tracking error.
- Worst-case sensor error.
- Maximum deviation from a desired position.
- Constraint monitoring.
21.1.4 Comparing the norms
For the same vector:
\[
\mathbf x=
\begin{bmatrix}
3\\-4\\2
\end{bmatrix}
\]

Norm	Result
L1	9
L2	5.385
L-infinity	4









ubcmath.github.io


The different norms measure magnitude differently. They are not competing definitions of physical distance; they are different mathematical tools suited to different objectives.

21.1.5 Fundamental properties of norms
A function qualifies as a norm if it satisfies four properties.

For any vectors \(\mathbf x,\mathbf y\) and scalar \(a\):

Property 1 – Non-negativity
\[
\|\mathbf x\|\geq0
\]

Property 2 – Definiteness
\[
\|\mathbf x\|=0
\iff
\mathbf x=\mathbf0
\]

Property 3 – Absolute homogeneity
\[
\|a\mathbf x\|=|a|\|\mathbf x\|
\]

Property 4 – Triangle inequality
\[
\boxed{
\|\mathbf x+\mathbf y\|
\leq
\|\mathbf x\|+\|\mathbf y\|
}
\]

These properties ensure that the norm behaves consistently as a measure of magnitude.

**Next question:** We can now measure the size of an error vector. But a matrix transforms vectors and may amplify some directions more than others. How do we measure the size and maximum amplification of a matrix?

For example, the triangle inequality says that travelling directly between two points cannot be longer than travelling through an intermediate point, when distance is measured using a norm.
### 21.2 Matrix norms

We have studied vector norms. Now we need to measure matrices.

A matrix norm measures the magnitude of a matrix.

Consider:
\[
A=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
\]

21.2.1 Frobenius norm
The Frobenius norm is the square root of the sum of squares of all matrix elements.
\[
\boxed{
\|A\|_F=
\sqrt{\sum_{i=1}^{m}\sum_{j=1}^{n}a_{ij}^2}
}
\]

For our matrix:
\[
\|A\|_F=
\sqrt{1^2+2^2+3^2+4^2}
\]

\[
\boxed{\|A\|_F=\sqrt{30}\approx5.477}
\]

Applications:
- Measuring matrix reconstruction error.
- Comparing predicted and actual matrices.
- Evaluating SVD approximations.
- Measuring error in numerical simulations.
21.2.2 Induced matrix norm
An induced matrix norm measures the maximum amplification of a vector by a matrix.
\[
\boxed{
\|A\|=\max_{\mathbf x\neq0}
\frac{\|A\mathbf x\|}{\|\mathbf x\|}
}
\]

In simple terms:

How much can matrix \(A\) stretch a vector at most?

For common induced norms:

Induced L1 norm:
\[
\boxed{
\|A\|_1=
\max_j\sum_i|a_{ij}|
}
\]

Maximum absolute column sum.

Induced L-infinity norm:
\[
\boxed{
\|A\|_\infty=
\max_i\sum_j|a_{ij}|
}
\]

Maximum absolute row sum.

Induced L2 norm:
\[
\boxed{
\|A\|_2=\sigma_{\max}(A)
}
\]

This is the largest singular value of the matrix.

For the example matrix:
\[
A=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
\]

\[
\|A\|_1=\max(4,6)=6
\]

\[
\|A\|_\infty=\max(3,7)=7
\]

The L2 norm requires the largest singular value, which we will calculate using Python.

**Next question:** If a matrix can stretch a vector strongly in one direction and barely in another, what happens when we solve a system using that matrix? This leads to conditioning and sensitivity.

## 22. Conditioning and sensitivity: will a small measurement error create a large solution error?

Now we reach the most important concept in this lesson.

Consider the linear system:
\[
A\mathbf x=\mathbf b
\]

Suppose we solve it and obtain:
\[
\mathbf x=A^{-1}\mathbf b
\]

Now imagine that the measured input \(\mathbf b\) contains a tiny error.

Will the solution \(\mathbf x\) also change only slightly?

Not necessarily.

Some matrices are highly sensitive to small changes in their inputs.

The condition number measures this sensitivity.

For a nonsingular matrix:
\[
\boxed{
\kappa(A)=\|A\|\|A^{-1}\|
}
\]

For the induced L2 norm:
\[
\boxed{
\kappa_2(A)=
\frac{\sigma_{\max}(A)}
{\sigma_{\min}(A)}
}
\]

where:
- \(\sigma_{\max}\) is the largest singular value.
- \(\sigma_{\min}\) is the smallest singular value.
The condition number is always at least 1 for a nonsingular square matrix.
Interpretation
Condition number	Interpretation
Close to 1	Well-conditioned
10–100	Some sensitivity
1,000–1,000,000	Potentially sensitive
Extremely large	Highly ill-conditioned
Infinite	Singular matrix

These are illustrative ranges, not universal pass/fail thresholds. The acceptable condition number depends on the problem, precision and required accuracy.

Numerical experiment: small input error, large output error
Consider:
\[
A=
\begin{bmatrix}
1&0\\
0&0.001
\end{bmatrix}
\]

Original input:
\[
\mathbf b=
\begin{bmatrix}
1\\0.001
\end{bmatrix}
\]

Solution:
\[
\mathbf x=
\begin{bmatrix}
1\\1
\end{bmatrix}
\]

Now perturb the second input:
\[
\Delta\mathbf b=
\begin{bmatrix}
0\\0.0001
\end{bmatrix}
\]

New input:
\[
\mathbf b'=
\begin{bmatrix}
1\\0.0011
\end{bmatrix}
\]

New solution:
\[
\mathbf x'=
\begin{bmatrix}
1\\1.1
\end{bmatrix}
\]

A 10% change in the second input produced a 10% change in the second solution component.

The overall relative change is smaller because the first component did not change. This example shows directional sensitivity.

For a general nonsingular system, a standard bound is:
\[
\frac{\|\Delta\mathbf x\|}{\|\mathbf x\|}
\leq
\kappa(A)
\frac{\|\Delta\mathbf b\|}{\|\mathbf b\|}
\]

This assumes \(A\) is unchanged and the same induced norm is used consistently.

The condition number gives a worst-case amplification bound, not a prediction that every perturbation will be amplified by exactly that factor.

**Next question:** A robot Jacobian is also a matrix that maps joint motion to hand motion. What does poor conditioning mean when the robot tries to move its end-effector near a singular pose?

### 22.1 Connection to robotics: singularities in inverse kinematics

This concept is extremely important in robotics.

Recall the velocity relationship:
\[
\dot{\mathbf x}=J(\mathbf q)\dot{\mathbf q}
\]

Where \(J\) is the robot Jacobian.

To calculate joint velocities:
\[
\dot{\mathbf q}=J^{-1}\dot{\mathbf x}
\]

For a square, nonsingular Jacobian, this is mathematically possible.

But near a singular configuration, the smallest singular value of \(J\) approaches zero.
\[
\sigma_{\min}(J)\rightarrow0
\]

Therefore:
\[
\kappa_2(J)=
\frac{\sigma_{\max}(J)}
{\sigma_{\min}(J)}
\rightarrow\infty
\]

This means tiny changes in the desired end-effector velocity can cause very large changes in calculated joint velocities.








compu-tools.com


Example: two-link planar robot
For a two-link arm, the Jacobian is:
\[
J=
\begin{bmatrix}
-l_1\sin q_1-l_2\sin(q_1+q_2)&-l_2\sin(q_1+q_2)\\
l_1\cos q_1+l_2\cos(q_1+q_2)&l_2\cos(q_1+q_2)
\end{bmatrix}
\]

Its determinant is:
\[
\det(J)=l_1l_2\sin q_2
\]

When:
\[
q_2=0
\]

or:
\[
q_2=\pi
\]

the determinant becomes zero.

The arm is fully extended or folded, and the Jacobian becomes singular.

This is why robot arms may struggle to generate certain end-effector motions near particular configurations.
Engineering solution: damped least squares
Instead of directly using the pseudoinverse near singularities, one option is damped least squares:
\[
\boxed{
\dot{\mathbf q}
=
J^T(JJ^T+\lambda^2I)^{-1}
\dot{\mathbf x}
}
\]

Here:
- \(\lambda\) is the damping parameter.
- \(I\) is the identity matrix.
The damping term improves numerical behaviour near singularities, at the cost of some task-space accuracy.

**Next question:** The same matrix tools also describe physical systems. Can eigenvalues tell us how a robot structure vibrates, whether a controller is stable, and how uncertainty is oriented?


## 23. Engineering case study 1 – Vibration analysis of a two-degree-of-freedom robot structure

Engineering case study
Imagine a robot mounting structure with two moving masses connected by springs.

The system can vibrate in two independent natural modes.

This is a simplified model of vibration behaviour in robotic structures, gantry systems and mechanical assemblies.
Problem definition
Assume:
- Two equal masses, each \(m=1\text{ kg}\).
- Two springs, each with stiffness \(k=1\text{ N/m}\).
- One spring connects the two masses, and the other connects the first mass to a fixed support.
The mass and stiffness matrices are:
\[
M=
\begin{bmatrix}
1&0\\
0&1
\end{bmatrix}
\]

\[
K=
\begin{bmatrix}
2&-1\\
-1&1
\end{bmatrix}
\]

The undamped vibration equation is:
\[
M\ddot{\mathbf x}+K\mathbf x=0
\]

Assume a harmonic response:
\[
\mathbf x(t)=\boldsymbol\phi e^{j\omega t}
\]

Differentiating twice:
\[
\ddot{\mathbf x}=-\omega^2\boldsymbol\phi e^{j\omega t}
\]

Substitute:
\[
-\omega^2M\boldsymbol\phi e^{j\omega t}
+K\boldsymbol\phi e^{j\omega t}=0
\]

Cancel the exponential:
\[
(K-\omega^2M)\boldsymbol\phi=0
\]

This is a generalised eigenvalue problem.
\[
\boxed{K\boldsymbol\phi=\lambda M\boldsymbol\phi}
\]

where:
\[
\lambda=\omega^2
\]

Step 1 – Calculate eigenvalues
Because \(M=I\):
\[
\det(K-\lambda I)=0
\]

\[
\begin{vmatrix}
2-\lambda&-1\\
-1&1-\lambda
\end{vmatrix}=0
\]

\[
(2-\lambda)(1-\lambda)-1=0
\]

\[
\lambda^2-3\lambda+1=0
\]

Therefore:
\[
\lambda_{1,2}=\frac{3\pm\sqrt5}{2}
\]

Numerically:
\[
\lambda_1=0.382,\qquad \lambda_2=2.618
\]

Step 2 – Calculate natural frequencies
\[
\omega_i=\sqrt{\lambda_i}
\]

Therefore:
\[
\omega_1\approx0.618\text{ rad/s}
\]

\[
\omega_2\approx1.618\text{ rad/s}
\]

Convert to Hz:
\[
f_i=\frac{\omega_i}{2\pi}
\]

\[
f_1\approx0.0984\text{ Hz}
\]

\[
f_2\approx0.2576\text{ Hz}
\]

Step 3 – Calculate mode shapes
For the lower eigenvalue:
\[
(K-\lambda_1I)\boldsymbol\phi_1=0
\]

The first equation gives:
\[
(2-0.382)\phi_{11}-\phi_{12}=0
\]

\[
\phi_{12}=1.618\phi_{11}
\]

Choose \(\phi_{11}=1\):
\[
\boldsymbol\phi_1=
\begin{bmatrix}
1\\1.618
\end{bmatrix}
\]

For the higher eigenvalue:
\[
\phi_{12}=-0.618\phi_{11}
\]

So:
\[
\boldsymbol\phi_2=
\begin{bmatrix}
1\\-0.618
\end{bmatrix}
\]

Engineering interpretation


- First mode: both masses move in the same direction.
- Second mode: the masses move in opposite directions.
- Each eigenvalue determines the square of a natural frequency.
- Each eigenvector describes the relative motion of the masses.
Why is this relevant to robotics?
Suppose a robot arm carries a payload at its end.

Its motion can excite structural vibration. If the commanded trajectory contains frequencies close to the natural frequencies, unwanted vibration may occur.

Eigenvalue analysis helps engineers:
1. Identify natural frequencies.
2. Identify vibration mode shapes.
3. Select appropriate trajectory profiles.
4. Design structural stiffness.
5. Avoid excitation near resonant frequencies.
Important limitation: This is an undamped linear model. Real robot structures may have damping, changing configurations, nonlinear stiffness and coupled actuator dynamics. Those need more detailed models.

**Next question:** Vibration analysis studies the natural modes of a physical structure. What if the matrix instead describes how a robot's tracking error evolves from one control sample to the next?

## 24. Engineering case study 2 – Stability of a discrete-time robot control system

Control systems application
Consider a simplified robot tracking controller represented by:
\[
\mathbf x_{k+1}=A\mathbf x_k
\]

Here:
- \(\mathbf x_k\) is the state at time step \(k\).
- \(A\) is the state-transition matrix.
Suppose:
\[
A=
\begin{bmatrix}
0.8&0\\
0&1.1
\end{bmatrix}
\]

Initial state:
\[
\mathbf x_0=
\begin{bmatrix}
1\\1
\end{bmatrix}
\]

The system evolves according to:
\[
\mathbf x_1=A\mathbf x_0
\]

\[
\mathbf x_2=A^2\mathbf x_0
\]

In general:
\[
\boxed{\mathbf x_k=A^k\mathbf x_0}
\]

Step 1 – Identify eigenvalues
Because \(A\) is diagonal:
\[
\lambda_1=0.8,\qquad\lambda_2=1.1
\]

Step 2 – Understand the behaviour
The first state component evolves as:
\[
x_{1,k}=0.8^k
\]

It approaches zero.

The second evolves as:
\[
x_{2,k}=1.1^k
\]

It grows without bound.

Therefore, the system is unstable.
Discrete-time stability condition
For an autonomous linear discrete-time system:
\[
\boxed{|\lambda_i|<1\quad\text{for every eigenvalue}}
\]

is the condition for asymptotic stability.

If any eigenvalue has magnitude greater than one, the system is unstable.

If eigenvalues have magnitude exactly one, further analysis is required; simply checking the magnitude is not enough to conclude asymptotic stability.
Engineering application problem
A robot controller has three closed-loop eigenvalues:
\[
\lambda_1=0.65,\quad
\lambda_2=0.92,\quad
\lambda_3=1.04
\]

Determine:
1. Whether the system is asymptotically stable.
2. Which mode is unstable.
3. What happens if the initial condition contains a component in the unstable eigenvector direction.
4. Why reducing the controller sampling interval or retuning gains might change the eigenvalues.
Research question: How does the spectral radius of a closed-loop system relate to its convergence rate?

**Next question:** A robot's state is never known perfectly. How can we represent uncertainty in position and identify the directions in which the estimate is least certain?

The spectral radius is:
\[
\rho(A)=\max_i|\lambda_i|
\]

For an asymptotically stable discrete-time system, it is less than one. A value close to one generally indicates a slowly decaying mode.

## 25. Engineering case study 3 – Eigenvalue analysis for robot sensor fusion

AI and estimation application
Suppose a mobile robot estimates its two-dimensional position using GPS and wheel encoders.

The uncertainty in its position estimate is represented by:
\[
P=
\begin{bmatrix}
4&1\\
1&2
\end{bmatrix}
\]

This is a covariance matrix.

Its eigenvalues describe the variance along its principal uncertainty directions.
Step 1 – Calculate eigenvalues
\[
\det(P-\lambda I)=0
\]

\[
(4-\lambda)(2-\lambda)-1=0
\]

\[
\lambda^2-6\lambda+7=0
\]

Therefore:
\[
\lambda_{1,2}=3\pm\sqrt2
\]

\[
\lambda_1\approx4.414
\]

\[
\lambda_2\approx1.586
\]

Step 2 – Interpret the results
The direction corresponding to the larger eigenvalue has greater uncertainty.

The direction corresponding to the smaller eigenvalue has lower uncertainty.

The eigenvectors identify these principal directions.

This is the same mathematical principle used in:
- PCA.
- Covariance ellipse analysis.
- Kalman filtering.
- Point-cloud analysis.
- Robot localization.
Practical question
If the robot moves into an environment with poor GPS reception, what might happen to its covariance matrix?

Discuss which uncertainty directions might increase and how sensor fusion could reduce uncertainty using wheel encoder and IMU measurements.

**Next question:** We have seen eigenvalues describe vibration modes, stability and uncertainty. How can we extend the same ideas to rectangular measurement matrices, identify effective rank, and construct a robust pseudoinverse? The extended SVD section develops this.

For a general mass matrix \(M\), use a generalized eigenvalue solver such as:
```python
from scipy.linalg import eigh
eigenvalues, modes = eigh(K, M)
```



The eigh solver is appropriate here because both matrices are real symmetric and \(M\) is positive definite.

## 26. Extended SVD: numerical rank, pseudoinverse and conditioning

For a square matrix \(A\), an eigenvector keeps its direction under multiplication by \(A\):
\[
Av=\lambda v
\]

But eigenvalue decomposition has limitations:
- It is principally defined for square matrices.
- A matrix may not have a complete set of linearly independent eigenvectors.
- It does not directly provide the same geometric description for arbitrary rectangular matrices.
- It can be less useful for understanding rank, least-squares problems and numerical stability.
SVD provides a more general decomposition. It works for any real matrix:
\[
A\in\mathbb R^{m\times n}
\]

It is particularly useful in robotics because robot Jacobians are often rectangular, redundant, rank-deficient or poorly conditioned.

Why does the decomposition work?
From the definition of \(u_i\):
\[
Av_i=\sigma_i u_i
\]

Putting all these relationships together:
\[
AV=U\Sigma
\]

Multiplying on the right by \(V^T\):
\[
AVV^T=U\Sigma V^T
\]

Since \(VV^T=I\):
\[
\boxed{A=U\Sigma V^T}
\]

That is the central construction.
Geometric interpretation: rotate, stretch, rotate
SVD is more than a matrix factorization. It describes exactly how a linear transformation changes space.
\[
A=U\Sigma V^T
\]

Think of applying the transformation in three stages:
Stage 1 – \(V^T\): change the input orientation








ctm.pages.compute.dtu.dk


The input is expressed along the right singular-vector directions.


Stage 2 – \(\Sigma\): stretch or compress








hengyiwang.github.io


Each singular value determines the scale along one principal direction.


Stage 3 – \(U\): change the output orientation








mlwithramin.com


The stretched shape is oriented in the output coordinate system.


For a 2D unit circle, a general linear transformation produces an ellipse. The ellipse's principal axes are oriented along the left singular vectors, and their lengths are the singular values.
3.1 What do the singular values tell us?
Singular value behaviour	Geometric meaning
Large \(\sigma_i\)	Strong stretching
Small \(\sigma_i\)	Strong compression
\(\sigma_i=0\)	A direction is collapsed
Similar singular values	Similar scaling in all directions
Very different singular values	Anisotropic transformation

The largest singular value gives the maximum possible stretching:
\[
\boxed{\|A\|_2=\sigma_{\max}}
\]

The smallest singular value (for a full-column-rank matrix) gives the minimum stretching over unit input vectors.
3.2 Connection to eigenvalues
The singular values are related to the eigenvalues of \(A^TA\):
\[
\boxed{\sigma_i=\sqrt{\lambda_i(A^TA)}}
\]

For a real symmetric positive semidefinite matrix, its singular values equal its eigenvalues because those eigenvalues are non-negative.

But for a general matrix, eigenvalues and singular values are not interchangeable.

Important distinction: eigenvalues can be negative or complex; singular values are always real and non-negative.
Full, reduced and compact SVD
These forms are important when implementing SVD for large datasets.

For \(A\in\mathbb R^{m\times n}\):
Form	\(U\) dimensions	\(\Sigma\) dimensions	\(V^T\) dimensions
Full	\(m\times m\)	\(m\times n\)	\(n\times n\)
Reduced	\(m\times k\)	\(k\times k\)	\(k\times n\)

Here \(k=\min(m,n)\).

A compact rank-\(r\) SVD retains only the \(r\) nonzero singular values and their corresponding vectors:
\[
A=U_r\Sigma_rV_r^T
\]

For a rank-deficient matrix, this representation avoids carrying unnecessary zero singular-value directions.
Rank, pseudoinverse and condition number using SVD
6.1 Numerical rank
The rank of a matrix is the number of nonzero singular values:
\[
\boxed{\operatorname{rank}(A)=
\#\{i:\sigma_i>0\}}
\]

In real computation, floating-point rounding means exact zero is not a reliable test.

A common tolerance is:
\[
\tau=\max(m,n)\,\epsilon\,\sigma_{\max}
\]

where \(\epsilon\) is machine precision.

Count singular values greater than \(\tau\).
6.2 Pseudoinverse from SVD
For a full-rank matrix:
\[
A=U\Sigma V^T
\]

The Moore–Penrose pseudoinverse is:
\[
\boxed{A^+=V\Sigma^+U^T}
\]

Here \(\Sigma^+\) is formed by taking the reciprocal of each nonzero singular value and transposing the rectangular diagonal structure.

For example:
\[
\Sigma=
\begin{bmatrix}
4&0\\
0&2\\
0&0
\end{bmatrix}
\quad\Longrightarrow\quad
\Sigma^+=
\begin{bmatrix}
1/4&0&0\\
0&1/2&0
\end{bmatrix}
\]

The pseudoinverse is useful for solving:
\[
Ax\approx b
\]

and gives a least-squares solution. When infinitely many least-squares solutions exist, it returns the minimum Euclidean norm solution.
6.3 Condition number
For a full-rank matrix:
\[
\boxed{\kappa_2(A)=
\frac{\sigma_{\max}}{\sigma_{\min}}}
\]

A high condition number means small input or measurement errors can produce large changes in the solution.

For the worked matrix:
\[
\sigma_{\max}=2,\quad\sigma_{\min}=1
\]

\[
\kappa_2(A)=2
\]

This is relatively well-conditioned.

For a rank-deficient matrix, the conventional condition number is infinite.

7. Low-rank approximation and data compression
SVD can identify the dominant directions in a matrix.

Suppose:
\[
A=U\Sigma V^T
\]

Retain only the first \(r\) singular values:
\[
\boxed{A_r=U_r\Sigma_rV_r^T}
\]

This is the best rank-\(r\) approximation of \(A\) in both the spectral norm and Frobenius norm.

The Frobenius reconstruction error is:
\[
\boxed{
\|A-A_r\|_F=
\sqrt{\sum_{i=r+1}^{k}\sigma_i^2}
}
\]

The proportion of squared singular-value energy retained is:
\[
E_r=
\frac{\sum_{i=1}^{r}\sigma_i^2}
{\sum_{i=1}^{k}\sigma_i^2}
\]

This is useful for:
- Compressing image and sensor datasets.
- Removing weak components from noisy data.
- Reducing the dimensionality of learned features.
- Building efficient approximations of large matrices.
Caution: a small reconstruction error does not automatically mean the discarded information is irrelevant to the robot's task. A low-energy feature may still be important for detecting a small obstacle or a fault.

## 27. Extended PCA: derivation, variance, reconstruction and feature scaling

PCA is a mathematical method for identifying the directions in a dataset along which the data varies most. It helps reduce the number of variables while retaining as much of the original variation as possible.

In robotics and AI, PCA is useful for:
- Reducing high-dimensional sensor data.
- Extracting features from camera and LiDAR measurements.
- Finding the dominant orientation of a point cloud.
- Removing correlated or redundant features.
- Visualising complex datasets.
- Preprocessing data before machine-learning algorithms.
Important distinction: PCA is an unsupervised linear dimensionality-reduction method. It does not know which features are important to a particular task. It preserves variance, not necessarily task-relevant information.

Imagine an autonomous mobile robot collecting five measurements at every time step:
- Linear velocity.
- Angular velocity.
- Left-wheel encoder speed.
- Right-wheel encoder speed.
- IMU acceleration.
Some measurements may be strongly correlated. For example, left- and right-wheel speeds may both increase when the robot moves faster.

If we train a machine-learning model using every measurement, we may introduce redundant information.

PCA tries to find a smaller set of new variables that captures most of the variation in the original measurements.
Suppose the original dataset has \(n\) observations and \(d\) features:
\[
X\in\mathbb R^{n\times d}
\]

PCA transforms it into:
\[
Z\in\mathbb R^{n\times k}
\]

where:
\[
k<d
\]

The transformed features are called principal components.

2. Mathematical foundations: mean, variance and covariance
Before deriving PCA, we need to understand three concepts.
2.1 Mean
For a feature \(x\) containing \(n\) observations:
\[
\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i
\]

The mean represents the central value of the observations.
2.2 Variance
Variance measures how widely observations are distributed around their mean:
\[
\sigma_x^2=\frac{1}{n-1}
\sum_{i=1}^{n}(x_i-\bar{x})^2
\]

A large variance means the feature changes considerably. A small variance means its values are concentrated near the mean.
2.3 Covariance
Covariance measures how two variables change together:
\[
\operatorname{Cov}(x,y)=
\frac{1}{n-1}
\sum_{i=1}^{n}(x_i-\bar{x})(y_i-\bar{y})
\]

Interpretation:
Covariance	Meaning
Positive	Both variables tend to increase or decrease together
Negative	One tends to increase as the other decreases
Near zero	Little linear co-variation

Covariance is not the same as correlation. Its magnitude depends on the measurement units.
2.4 Covariance matrix
For a dataset with \(d\) features, the covariance matrix is:
\[
\boxed{C=\frac{1}{n-1}X_c^TX_c}
\]

where \(X_c\) is the mean-centred data matrix.

For three features:
\[
C=
\begin{bmatrix}
\operatorname{Var}(x_1)&
\operatorname{Cov}(x_1,x_2)&
\operatorname{Cov}(x_1,x_3)\\
\operatorname{Cov}(x_2,x_1)&
\operatorname{Var}(x_2)&
\operatorname{Cov}(x_2,x_3)\\
\operatorname{Cov}(x_3,x_1)&
\operatorname{Cov}(x_3,x_2)&
\operatorname{Var}(x_3)
\end{bmatrix}
\]

The covariance matrix is symmetric and positive semidefinite. This is why eigenvalue decomposition can be used to derive PCA.

3. Deriving PCA from first principles
This is the most important mathematical part of the lesson.
3.1 Find a direction of maximum variance
Let \(x\) be a mean-centred observation and let \(w\) be a unit vector representing a candidate direction.

Project the observation onto that direction:
\[
z=w^Tx
\]

The variance of the projected data is:
\[
\operatorname{Var}(z)=w^TCw
\]

We want to find the direction \(w\) that maximises this variance:
\[
\max_w w^TCw
\]

subject to:
\[
w^Tw=1
\]

The unit-length constraint prevents us from making the variance arbitrarily large simply by increasing the length of \(w\).
3.2 Apply the Lagrange multiplier method
Construct the Lagrangian:
\[
\mathcal L(w,\lambda)=
w^TCw-\lambda(w^Tw-1)
\]

Differentiate with respect to \(w\):
\[
\frac{\partial\mathcal L}{\partial w}
=2Cw-2\lambda w=0
\]

Rearranging:
\[
Cw=\lambda w
\]

Therefore:
\[
\boxed{Cw=\lambda w}
\]

This is an eigenvalue equation.

Key result: the principal directions of a centred dataset are the eigenvectors of its covariance matrix.
3.3 Identify the principal components
The eigenvector associated with the largest eigenvalue is the first principal component.
\[
Cw_1=\lambda_1w_1
\]

with:
\[
\lambda_1\geq\lambda_2\geq\cdots\geq\lambda_d\geq0
\]

The second principal component is the eigenvector corresponding to the second-largest eigenvalue, and so on.

For a covariance matrix, these eigenvectors can be chosen orthonormally.
3.4 Why are the components uncorrelated?
Let:
\[
W=[w_1\ w_2\ \cdots\ w_d]
\]

and transform the centred dataset:
\[
Z=X_cW
\]

The covariance matrix of the transformed data is:
\[
C_Z=W^TCW
\]

Since the columns of \(W\) are orthonormal eigenvectors:
\[
\boxed{
C_Z=
\begin{bmatrix}
\lambda_1&0&\cdots&0\\
0&\lambda_2&\cdots&0\\
\vdots&\vdots&\ddots&\vdots\\
0&0&\cdots&\lambda_d
\end{bmatrix}
}
\]

The transformed components are uncorrelated.

Note: uncorrelated does not necessarily mean statistically independent. Independence requires additional assumptions, such as certain distributional conditions.

4. Worked numerical example: PCA by hand
Consider a dataset with two features:
\[
X=
\begin{bmatrix}
2&1\\
3&2\\
4&3\\
5&4
\end{bmatrix}
\]

We want to reduce the two features into one principal component.
Step 1: Calculate the mean
\[
\bar{x}_1=\frac{2+3+4+5}{4}=3.5
\]

\[
\bar{x}_2=\frac{1+2+3+4}{4}=2.5
\]

Step 2: Centre the data
Subtract the mean of each column:
\[
X_c=
\begin{bmatrix}
-1.5&-1.5\\
-0.5&-0.5\\
0.5&0.5\\
1.5&1.5
\end{bmatrix}
\]

Step 3: Calculate covariance
\[
C=\frac{1}{n-1}X_c^TX_c
\]

\[
C=\frac13
\begin{bmatrix}
5&5\\
5&5
\end{bmatrix}
\]

Therefore:
\[
C=
\begin{bmatrix}
5/3&5/3\\
5/3&5/3
\end{bmatrix}
\]

Step 4: Calculate eigenvalues
\[
\det(C-\lambda I)=0
\]

\[
\begin{vmatrix}
5/3-\lambda&5/3\\
5/3&5/3-\lambda
\end{vmatrix}=0
\]

\[
(5/3-\lambda)^2-(5/3)^2=0
\]

Expanding:
\[
\lambda^2-\frac{10}{3}\lambda=0
\]

Hence:
\[
\boxed{\lambda_1=\frac{10}{3},\qquad\lambda_2=0}
\]

Step 5: Calculate eigenvectors
For the largest eigenvalue:
\[
w_1=
\frac{1}{\sqrt2}
\begin{bmatrix}1\\1\end{bmatrix}
\]

For the second eigenvalue:
\[
w_2=
\frac{1}{\sqrt2}
\begin{bmatrix}1\\-1\end{bmatrix}
\]

The first principal component points along the direction in which both features increase together.
Step 6: Calculate explained variance
Total variance:
\[
\lambda_1+\lambda_2=\frac{10}{3}
\]

First component:
\[
EVR_1=\frac{\lambda_1}{\lambda_1+\lambda_2}=1
\]

\[
\boxed{EVR_1=100\%}
\]

In this deliberately simple dataset, the second feature is exactly the first feature minus one. The data lies on a straight line, so one principal component retains all its variation.
Step 7: Project the data
\[
Z=X_cw_1
\]

\[
Z=
\begin{bmatrix}
-1.5&-1.5\\
-0.5&-0.5\\
0.5&0.5\\
1.5&1.5
\end{bmatrix}
\frac{1}{\sqrt2}
\begin{bmatrix}1\\1\end{bmatrix}
\]

\[
\boxed{
Z=
\begin{bmatrix}
-2.121\\
-0.707\\
0.707\\
2.121
\end{bmatrix}
}
\]

We have converted the original two-dimensional observations into one-dimensional values without losing any variation in this example.

PCA can be calculated using either eigenvalue decomposition of the covariance matrix or SVD of the centred data matrix.

This connection is important because SVD is often numerically preferable, particularly for high-dimensional datasets.

Let:
\[
X_c=U\Sigma V^T
\]

be the SVD of the centred data matrix.

The covariance matrix is:
\[
C=\frac{1}{n-1}X_c^TX_c
\]

Substitute the SVD:
\[
C=\frac{1}{n-1}
(U\Sigma V^T)^T(U\Sigma V^T)
\]

\[
C=\frac{1}{n-1}
V\Sigma^TU^TU\Sigma V^T
\]

Since:
\[
U^TU=I
\]

we obtain:
\[
\boxed{
C=V\frac{\Sigma^T\Sigma}{n-1}V^T
}
\]

Therefore:
- The columns of \(V\) are the principal directions.
- The eigenvalues of the covariance matrix are the squared singular values divided by \(n-1\).
- The principal-component scores are obtained from \(X_cV=U\Sigma\).
Thus:
\[
\boxed{\lambda_i=\frac{\sigma_i^2}{n-1}}
\]

This is the mathematical relationship between PCA and SVD.
Which approach should you use?
Method	Advantages	Limitations
Covariance + eigenvalue decomposition	Directly explains the covariance structure	Forming covariance can worsen numerical conditioning
SVD of centred data	More numerically stable; avoids explicitly forming covariance	Can be computationally expensive for very large datasets
Randomised/truncated SVD	Efficient for large matrices when only leading components are needed	Approximate; needs accuracy validation

For most practical implementations, use a trusted PCA or SVD library rather than writing a production eigensolver yourself.

6. Selecting the number of principal components
A practical question is: how many components should we retain?

Suppose a dataset has eigenvalues:
\[
\lambda=[8,\ 4,\ 2,\ 1]
\]

Total variance:
\[
V_T=8+4+2+1=15
\]

Explained variance ratio:
\[
EVR_i=\frac{\lambda_i}{\sum_j\lambda_j}
\]

Component	Eigenvalue	Explained variance	Cumulative variance
PC1	8	53.33%	53.33%
PC2	4	26.67%	80.00%
PC3	2	13.33%	93.33%
PC4	1	6.67%	100.00%

If we want at least 90% explained variance, retain three components.

Scree plot
A scree plot displays eigenvalues in descending order.

Look for an elbow: a point after which adding components contributes relatively little additional variance.

However, an elbow is a heuristic, not a mathematical guarantee.
6.2 Cumulative explained variance
\[
CEV(k)=
\frac{\sum_{i=1}^{k}\lambda_i}
{\sum_{i=1}^{d}\lambda_i}
\]

A common practice is to retain enough components to reach a chosen threshold, such as 90%, 95% or 99%.

The threshold must be selected based on the application, not simply because it is a popular value.

7. Standardisation: why feature scaling matters
Consider a robot dataset containing:
- Linear velocity: m/s.
- Motor current: A.
- Temperature: °C.
- Wheel position: radians.
These features have different units and numerical ranges.

PCA on the raw covariance matrix may be dominated by a feature with a large numerical scale, even if that feature is not inherently more informative.
7.1 Standard score
For feature \(j\):
\[
z_{ij}=\frac{x_{ij}-\mu_j}{s_j}
\]

where \(s_j\) is the sample standard deviation.

This gives each standardised feature approximately zero mean and unit variance.
7.2 Covariance PCA versus correlation PCA
- PCA on mean-centred raw features uses their covariance matrix.
- PCA on standardised features is equivalent to PCA using the correlation matrix.
Engineering decision:

Use standardisation when features have different units or scales and you want to prevent scale alone from dominating.

Do not standardise automatically. If physical magnitudes are meaningful and deliberately calibrated, removing those scale differences may hide important engineering information.

Also, fit the scaler using training data only. Applying statistics from the full dataset before train/test splitting causes data leakage.

8. Reconstruction and information loss
PCA is not only a transformation. It can also reconstruct an approximation of the original dataset.

For \(k\) retained components:
\[
Z=X_cW_k
\]

where \(W_k\) contains the first \(k\) principal directions.

The reconstructed data is:
\[
\boxed{\hat X=ZW_k^T+\mu}
\]

where \(\mu\) is the original feature-mean vector.

The reconstruction error is:
\[
E=\|X-\hat X\|_F^2
\]

For the optimal PCA subspace, the discarded variance equals the sum of the omitted eigenvalues:
\[
\frac{E}{n-1}=\sum_{i=k+1}^{d}\lambda_i
\]

This is a useful relationship for checking your implementation.

**Next question:** PCA preserves directions of high variance, but how do we calculate the sensitivity of a model's output when its input or parameters change? We now move from linear transformations to derivatives of functions.

Important: low reconstruction error does not guarantee good classification, obstacle detection, fault detection or robot control. PCA optimises variance preservation, not task accuracy.

## 28. Vector and Matrix Differentiation – Foundations, Derivations and Robotics Applications
Consider a robot arm. Its end-effector position depends on its joint angles:
\[
\mathbf{x}=f(\mathbf{q})
\]

If you change one joint angle slightly, how does the end-effector move?

If you change several joint angles simultaneously, how does the entire robot configuration affect its position?

These questions are answered using Jacobians and derivatives.

If you want to optimize the robot's trajectory, you need gradients. If you want to understand curvature and second-order optimization, you need Hessians.

1. First understand the types of functions
Before differentiating, identify the input and output dimensions.
1.1 Scalar-valued function of a scalar
\[
y=f(x)
\]

Example:
\[
f(x)=x^2+3x+2
\]

Its derivative is:
\[
\frac{df}{dx}=2x+3
\]

1.2 Scalar-valued function of a vector
Now consider:
\[
f:\mathbb R^n\rightarrow\mathbb R
\]

The input is a vector, but the output is one scalar.

Example:
\[
f(x,y)=x^2+3xy+2y^2
\]

The derivative is represented by the gradient:
\[
\nabla f=
\begin{bmatrix}
\frac{\partial f}{\partial x}\\
\frac{\partial f}{\partial y}
\end{bmatrix}
\]

1.3 Vector-valued function of a vector
Consider:
\[
\mathbf y=f(\mathbf x)
\]

where:
\[
f:\mathbb R^n\rightarrow\mathbb R^m
\]

The output contains multiple functions. Its derivative is the Jacobian:
\[
J=
\frac{\partial\mathbf y}{\partial\mathbf x}
\]

with dimensions:
\[
J\in\mathbb R^{m\times n}
\]

1.4 Matrix-valued function
A function may also produce a matrix:
\[
A=A(x,y)
\]

For example:
\[
A(t)=
\begin{bmatrix}
t^2&\sin t\\
e^t&3t
\end{bmatrix}
\]

Its derivative is calculated element by element:
\[
\frac{dA}{dt}=
\begin{bmatrix}
2t&\cos t\\
e^t&3
\end{bmatrix}
\]

The four important derivative types
Scalar → scalar	Ordinary derivative
Vector → scalar	Gradient
Vector → vector	Jacobian
Scalar → matrix	Element-wise matrix derivative



2. Partial differentiation and gradients
A multivariable function may depend on several independent variables.

Consider:
\[
f(x,y)=x^2+3xy+2y^2
\]

To differentiate with respect to \(x\), treat \(y\) as constant:
\[
\frac{\partial f}{\partial x}=2x+3y
\]

To differentiate with respect to \(y\), treat \(x\) as constant:
\[
\frac{\partial f}{\partial y}=3x+4y
\]

Therefore, the gradient is:
\[
\boxed{
\nabla f(x,y)=
\begin{bmatrix}
2x+3y\\
3x+4y
\end{bmatrix}
}
\]

2.1 Numerical example
Evaluate the gradient at:
\[
x=1,\qquad y=2
\]

\[
\nabla f(1,2)=
\begin{bmatrix}
2(1)+3(2)\\
3(1)+4(2)
\end{bmatrix}
\]

\[
\boxed{
\nabla f(1,2)=
\begin{bmatrix}
8\\11
\end{bmatrix}
}
\]

This means:
- A small positive change in \(x\) increases \(f\) at approximately 8 units per unit change.
- A small positive change in \(y\) increases \(f\) at approximately 11 units per unit change.
2.2 Geometric meaning of the gradient
The gradient points in the direction of maximum local increase of a differentiable scalar function.

The negative gradient points in the direction of maximum local decrease.

For a robot optimizer, the gradient can tell us which direction to adjust a trajectory parameter to reduce a cost function.
2.3 Directional derivative
The directional derivative measures the rate of change along a specified direction.

For a unit vector \(d\):
\[
\boxed{D_df=\nabla f^Td}
\]

For the previous example, let:
\[
d=\frac{1}{\sqrt5}
\begin{bmatrix}1\\2\end{bmatrix}
\]

Then:
\[
D_df=
\begin{bmatrix}8&11\end{bmatrix}
\frac{1}{\sqrt5}
\begin{bmatrix}1\\2\end{bmatrix}
\]

\[
\boxed{D_df=\frac{30}{\sqrt5}=6\sqrt5}
\]

This is the rate of increase in that direction at the chosen point.

3. The Jacobian matrix
The Jacobian generalises the derivative to vector-valued functions.

Suppose:
\[
f(x,y)=
\begin{bmatrix}
f_1(x,y)\\
f_2(x,y)
\end{bmatrix}
\]

Its Jacobian is:
\[
\boxed{
J=
\begin{bmatrix}
\frac{\partial f_1}{\partial x}&
\frac{\partial f_1}{\partial y}\\
\frac{\partial f_2}{\partial x}&
\frac{\partial f_2}{\partial y}
\end{bmatrix}
}
\]

Each row corresponds to one output; each column corresponds to one input.
3.1 Worked example
Let:
\[
f(x,y)=
\begin{bmatrix}
x^2+y\\
xy+\sin y
\end{bmatrix}
\]

Calculate each partial derivative:
\[
\frac{\partial f_1}{\partial x}=2x
,\quad
\frac{\partial f_1}{\partial y}=1
\]

\[
\frac{\partial f_2}{\partial x}=y
,\quad
\frac{\partial f_2}{\partial y}=x+\cos y
\]

Therefore:
\[
\boxed{
J(x,y)=
\begin{bmatrix}
2x&1\\
y&x+\cos y
\end{bmatrix}
}
\]

At \(x=2,y=0\):
\[
J(2,0)=
\begin{bmatrix}
4&1\\
0&3
\end{bmatrix}
\]

3.2 Why is the Jacobian important?
For a small input change \(\Delta x\):
\[
\boxed{
\Delta y\approx J\Delta x
}
\]

This is the local linear approximation of a nonlinear function.

The approximation becomes more accurate as the input change becomes sufficiently small, provided the function is differentiable.

This relationship is fundamental to:
- Robot forward and inverse kinematics.
- Sensor fusion and state estimation.
- Neural-network backpropagation.
- Nonlinear least-squares optimization.
- Motion planning and trajectory optimization.

The multivariable chain rule
The chain rule is essential when a function is built from multiple transformations.

Suppose:
\[
\mathbf z=f(\mathbf y)
\]

and:
\[
\mathbf y=g(\mathbf x)
\]

Then:
\[
\mathbf z=f(g(\mathbf x))
\]

The Jacobian of the composite function is:
\[
\boxed{
J_{\mathbf z,\mathbf x}
=
J_{\mathbf z,\mathbf y}
J_{\mathbf y,\mathbf x}
}
\]

Notice the order: the Jacobian of the outer function comes first.
6.1 Worked example
Let:
\[
u=x^2+y
\]

\[
z=3u^2
\]

First:
\[
\frac{du}{d\mathbf x}
=
\begin{bmatrix}
2x&1
\end{bmatrix}
\]

Next:
\[
\frac{dz}{du}=6u
\]

Therefore:
\[
\frac{dz}{d\mathbf x}
=
6u
\begin{bmatrix}
2x&1
\end{bmatrix}
\]

Substitute \(u=x^2+y\):
\[
\boxed{
\nabla z=
\begin{bmatrix}
12x(x^2+y)\\
6(x^2+y)
\end{bmatrix}
}
\]

You can verify this by first expanding:
\[
z=3(x^2+y)^2
\]

and differentiating directly.

Both methods give the same result.
6.2 Connection to neural-network backpropagation
A neural network consists of successive transformations:
\[
x\rightarrow h_1\rightarrow h_2\rightarrow\hat y
\]

The chain rule propagates derivatives backwards from the output loss to earlier layers.

This is the mathematical basis of backpropagation.

For a sequence of layers:
\[
J_{\hat y,x}
=
J_{\hat y,h_2}
J_{h_2,h_1}
J_{h_1,x}
\]

The same mathematical principle applies whether the transformations describe robot kinematics or a neural network.

7. Matrix differentiation: essential identities
Matrix calculus is a collection of derivative rules for expressions involving vectors and matrices.

We will use column vectors throughout this section.
7.1 Derivative of a linear function
Let:
\[
f(x)=a^Tx
\]

where \(a,x\in\mathbb R^n\).

Then:
\[
\boxed{\nabla_x f=a}
\]

7.2 Derivative of a squared norm
\[
f(x)=x^Tx=\|x\|_2^2
\]

Expand:
\[
f(x)=x_1^2+x_2^2+\cdots+x_n^2
\]

Therefore:
\[
\boxed{\nabla_x(x^Tx)=2x}
\]

7.3 Derivative of a quadratic form
Consider:
\[
f(x)=x^TAx
\]

where \(A\) is a constant matrix.

The derivative is:
\[
\boxed{
\nabla_x(x^TAx)=(A+A^T)x
}
\]

If \(A\) is symmetric:
\[
A=A^T
\]

then:
\[
\boxed{\nabla_x(x^TAx)=2Ax}
\]

The Hessian is:
\[
\boxed{H=A+A^T}
\]

For symmetric \(A\), it becomes \(2A\).
7.4 Derivative of a least-squares cost
This identity is extremely important in robotics and machine learning.

Let:
\[
J(x)=\frac12\|Ax-b\|_2^2
\]

Define the residual:
\[
r=Ax-b
\]

Then:
\[
J(x)=\frac12(Ax-b)^T(Ax-b)
\]

Differentiating:
\[
\boxed{
\nabla_xJ=A^T(Ax-b)
}
\]

The Hessian is:
\[
\boxed{
H=A^TA
}
\]

This result is used in least-squares estimation, inverse problems and parameter fitting.
7.5 A compact reference table
Expression	Gradient with respect to \(x\)
\(a^Tx\)	\(a\)
\(x^Tx\)	\(2x\)
\(b^Tx\)	\(b\)
\(x^TAx\)	\((A+A^T)x\)
\(\frac12\|Ax-b\|^2\)	\(A^T(Ax-b)\)
\(\frac12x^TAx-b^Tx\), symmetric \(A\)	\(Ax-b\)

These identities assume the matrices and vectors not being differentiated are constant.

Numerical differentiation: checking your analytical derivatives
In practical research, an analytical derivative may contain a sign error, indexing error or incorrect matrix orientation.

A numerical approximation can help verify it.
9.1 Forward finite difference
For a scalar function:
\[
f:\mathbb R^n\rightarrow\mathbb R
\]

the derivative with respect to \(x_i\) can be approximated as:
\[
\boxed{
\frac{\partial f}{\partial x_i}
\approx
\frac{f(x+he_i)-f(x)}{h}
}
\]

where \(e_i\) is the unit vector in direction \(i\).
9.2 Central finite difference
A more accurate approximation for smooth functions is:
\[
\boxed{
\frac{\partial f}{\partial x_i}
\approx
\frac{f(x+he_i)-f(x-he_i)}{2h}
}
\]

The central difference has a truncation error of order \(O(h^2)\), compared with \(O(h)\) for the forward difference.

However, choosing \(h\) extremely small can increase floating-point cancellation errors.
9.3 Numerical Jacobian
For a vector-valued function:
\[
f:\mathbb R^n\rightarrow\mathbb R^m
\]

each Jacobian column can be approximated as:
\[
\boxed{
J_{:,i}\approx
\frac{f(x+he_i)-f(x-he_i)}{2h}
}
\]

This provides a way to compare an analytical Jacobian with a numerical one.
9.4 Numerical Hessian
One option is to numerically differentiate the gradient:
\[
H_{:,i}\approx
\frac{\nabla f(x+he_i)-\nabla f(x-he_i)}{2h}
\]

For research work, use appropriate step sizes and compare errors across several values of \(h\).

Additional matrix-calculus identities
11.1 Trace differentiation
The trace of a square matrix is the sum of its diagonal elements:
\[
\operatorname{tr}(A)=\sum_i A_{ii}
\]

For a constant matrix \(A\):
\[
\boxed{
\nabla_x\operatorname{tr}(Axx^T)
=(A+A^T)x
}
\]

If \(A\) is symmetric:
\[
\nabla_x\operatorname{tr}(Axx^T)=2Ax
\]

This is equivalent to differentiating a quadratic form because:
\[
\operatorname{tr}(Axx^T)=x^TAx
\]

11.2 Derivative of a matrix product
If:
\[
C(t)=A(t)B(t)
\]

then:
\[
\boxed{
\frac{dC}{dt}
=
\frac{dA}{dt}B+
A\frac{dB}{dt}
}
\]

The order of multiplication matters. Matrix multiplication is generally not commutative.
11.3 Derivative of a transpose
\[
\boxed{
\frac{dA^T}{dt}
=
\left(\frac{dA}{dt}\right)^T
}
\]

11.4 Derivative of a matrix inverse
For an invertible differentiable matrix \(A(t)\):
\[
A^{-1}A=I
\]

Differentiate both sides:
\[
\frac{dA^{-1}}{dt}A+
A^{-1}\frac{dA}{dt}=0
\]

Rearranging:
\[
\boxed{
\frac{dA^{-1}}{dt}
=
-A^{-1}\frac{dA}{dt}A^{-1}
}
\]

This is useful in sensitivity analysis and differentiable numerical models.

---

## what have we gained, and why does calculus come next?

Linear algebra has given us tools to represent a robot's state, combine directions, transform coordinate frames, test reachability, solve systems, fit noisy measurements, analyse vibration and stability, represent uncertainty, and reduce high-dimensional data.

Differentiation now tells us how these quantities change when an input, joint angle, trajectory parameter or model parameter changes. In this section, the gradient describes the local direction of change of a scalar objective, the Jacobian describes the local change of a vector output, and the Hessian describes second-order curvature.

**Important distinction:** differentiation is one part of calculus. Calculus also studies integration and the broader behaviour of changing quantities. The next module, **Calculus**, will build on the derivatives introduced here and develop limits, continuity, differentiation techniques, integration and their engineering applications.

### Question to open the next module

A robot arm is moving toward a target. Linear algebra lets us represent its joint angles and calculate how a small joint change maps to a small end-effector displacement. But how can we calculate the exact rate of change at an instant, determine how velocity changes into acceleration, and use those rates to design a smooth trajectory over time?

**This is the starting question for the next module: Calculus.**

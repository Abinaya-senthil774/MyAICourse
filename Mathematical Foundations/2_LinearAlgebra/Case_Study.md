# Case Studies: Linear Algebra in Robotics

## Case Study 1: Solving a System of Motor Inputs

A robot needs to meet two independent motion requirements. Two control inputs $u_1, u_2$ relate to the required outputs by:

$$2u_1 + u_2 = 10$$
$$u_1 + 3u_2 = 15$$

In matrix form, $AX = B$:

$$\begin{bmatrix}2&1\\1&3\end{bmatrix}\begin{bmatrix}u_1\\u_2\end{bmatrix}=\begin{bmatrix}10\\15\end{bmatrix}$$

**Solution:** $u_1 = 3,\; u_2 = 4$

**Check:** $2(3)+4 = 10$ ✓ and $3 + 3(4) = 15$ ✓

> **Engineering note:** Real differential-drive robots have specific relationships between wheel speeds and linear/angular velocity (derived later in the kinematics module). This is a general linear system, not a complete physical motor model.

### What if the system becomes singular?

$$2u_1 + 4u_2 = 10$$
$$u_1 + 2u_2 = 5$$

- The second equation is exactly half of the first, so $\det A = 2(2) - 4(1) = 0$.
- There are **infinitely many solutions**; the system cannot uniquely determine both inputs.
- This is the practical meaning of a **rank-deficient** system (rank 1 instead of 2).

---

## Case Study 2: Redundant Manipulator

A three-joint planar robot relates end-effector velocity to joint velocity through the Jacobian:

$$\dot p = J(q)\,\dot q$$

| Symbol | Meaning |
|---|---|
| $\dot p$ | End-effector velocity |
| $J(q)$ | Jacobian matrix |
| $\dot q$ | Joint angular velocities |

For a 2D position task (a simplified numerical Jacobian used to demonstrate redundancy, not the Jacobian of a specific 3-link arm):

$$\begin{bmatrix}\dot x\\\dot y\end{bmatrix}=\underbrace{\begin{bmatrix}1&0&1\\0&1&1\end{bmatrix}}_{J}\begin{bmatrix}\dot q_1\\\dot q_2\\\dot q_3\end{bmatrix}$$

Desired velocity: $\dot p = [1,\,2]^T$. This gives:

$$\dot q_1 + \dot q_3 = 1,\qquad \dot q_2 + \dot q_3 = 2$$

Let $\dot q_3 = t$. The general solution is:

$$\boxed{\dot q=\begin{bmatrix}1-t\\2-t\\t\end{bmatrix}}$$

There are infinitely many joint-velocity solutions for the same end-effector velocity:

| $t$ | Joint velocity $\dot q$ | End-effector velocity |
|---|---|---|
| 0 | $[1,2,0]^T$ | $[1,2]^T$ |
| 0.5 | $[0.5,1.5,0.5]^T$ | $[1,2]^T$ |
| 1 | $[0,1,1]^T$ | $[1,2]^T$ |
| 2 | $[-1,0,2]^T$ | $[1,2]^T$ |

### Null-space direction

$$n=\begin{bmatrix}-1\\-1\\1\end{bmatrix}$$

**Verify:** $Jn = \begin{bmatrix}-1+0+1\\0-1+1\end{bmatrix}=\begin{bmatrix}0\\0\end{bmatrix}$ ✓

Adding any multiple of $n$ to a valid joint-velocity solution does **not** change the instantaneous end-effector velocity (under this linearized model). The robot has "free" motion to use for secondary goals.

---

## Case Study 3: Sensor Measurements and Least-Squares Estimation

A mobile robot estimates a parameter from noisy measurements that approximately follow:

$$y = mx + c$$

($m$ = slope, $c$ = intercept, $x$ = measured input, $y$ = observed output)

| $x$ | Measured $y$ |
|---|---|
| 0 | 1.1 |
| 1 | 2.9 |
| 2 | 5.2 |
| 3 | 6.8 |
| 4 | 9.1 |

**Set-up:**

$$A=\begin{bmatrix}0&1\\1&1\\2&1\\3&1\\4&1\end{bmatrix},\quad \theta=\begin{bmatrix}m\\c\end{bmatrix},\quad b=\begin{bmatrix}1.1\\2.9\\5.2\\6.8\\9.1\end{bmatrix},\qquad A\theta\approx b$$

**Least-squares solution:**

$$\hat\theta=\arg\min_\theta\|A\theta-b\|_2^2$$

**Using QR:** factor $A = QR$, then solve

$$R\hat\theta = Q^Tb$$

**Worked result** (equivalent to the normal equations $A^TA\hat\theta = A^Tb$):

- $\bar x = 2,\ \bar y = 5.02$
- $S_{xy} = \sum (x-\bar x)(y-\bar y) = 19.9,\quad S_{xx} = 10$
- $\hat m = 19.9/10 = \mathbf{1.99}$
- $\hat c = 5.02 - 1.99(2) = \mathbf{1.04}$

**Best-fit line:** $y \approx 1.99x + 1.04$

---

## Case Study 4: Joint Movement Optimization

A two-joint arm should move toward a target while avoiding unnecessarily large joint movements. Let

$$\Delta\mathbf q=\begin{bmatrix}\Delta q_1\\\Delta q_2\end{bmatrix}$$

Define the cost (called $J$ here, not to be confused with the Jacobian):

$$J(\Delta\mathbf q)=\Delta\mathbf q^T A\,\Delta\mathbf q,\qquad A=\begin{bmatrix}4&1\\1&2\end{bmatrix}$$

### Is $A$ positive definite?

$A$ is symmetric. Its leading principal minors:

- $D_1 = 4 > 0$
- $D_2 = 4(2) - 1^2 = 7 > 0$

Both are positive, so $A$ is **positive definite**: the cost is positive for every nonzero $\Delta\mathbf q$.

### Numerical example

$\Delta\mathbf q=\begin{bmatrix}0.2\\-0.1\end{bmatrix}$

$$A\Delta\mathbf q=\begin{bmatrix}4(0.2)+1(-0.1)\\1(0.2)+2(-0.1)\end{bmatrix}=\begin{bmatrix}0.7\\0\end{bmatrix}$$

$$J=\begin{bmatrix}0.2&-0.1\end{bmatrix}\begin{bmatrix}0.7\\0\end{bmatrix}=0.14$$

The cost is positive, as expected.

---

## Case Study 5: Inverse Kinematics Using the Pseudoinverse

Connecting everything to robot motion. For joint configuration $\mathbf q=[q_1,q_2]^T$:

$$\dot{\mathbf x}=J(\mathbf q)\,\dot{\mathbf q}$$

($J$ = Jacobian, $\dot{\mathbf q}$ = joint velocities, $\dot{\mathbf x}$ = end-effector velocity)

For a simple two-joint planar arm:

$$J=\begin{bmatrix}-l_1\sin q_1-l_2\sin(q_1+q_2)&-l_2\sin(q_1+q_2)\\l_1\cos q_1+l_2\cos(q_1+q_2)&l_2\cos(q_1+q_2)\end{bmatrix}$$

If the robot is **not** at a singular configuration:

$$\dot{\mathbf q}=J^{-1}\dot{\mathbf x}$$

But when the robot has **more joints than task-space dimensions**, or when $J$ is **singular**, the inverse doesn't exist. Use the **pseudoinverse**:

$$\boxed{\dot{\mathbf q}=J^+\dot{\mathbf x}}$$

### Case Study 6 - redundant manipulator

$$J=\begin{bmatrix}1&0&1\\0&1&1\end{bmatrix},\qquad \dot{\mathbf x}=\begin{bmatrix}2\\3\end{bmatrix}$$

Since $J$ has full row rank, $J^+ = J^T(JJ^T)^{-1}$.

1. $JJ^T=\begin{bmatrix}2&1\\1&2\end{bmatrix}$, so $(JJ^T)^{-1}=\tfrac13\begin{bmatrix}2&-1\\-1&2\end{bmatrix}$
2. $(JJ^T)^{-1}\dot{\mathbf x}=\tfrac13\begin{bmatrix}1\\4\end{bmatrix}$
3. $\dot{\mathbf q}=J^T\cdot\tfrac13\begin{bmatrix}1\\4\end{bmatrix}=\begin{bmatrix}1/3\\4/3\\5/3\end{bmatrix}$

**Verify:** $1/3+5/3=2$ ✓ and $4/3+5/3=3$ ✓

This is the **minimum-norm solution**: of all the infinitely many $\dot{\mathbf q}$ that produce the required motion, it is the one with the smallest $\|\dot{\mathbf q}\|$. All three joints contribute to the desired motion.

### Case Study 7 - singularity and manipulability of a robot arm
A robot manipulator's Jacobian maps joint velocities to end-effector velocity:
\[
\dot{x}=J(q)\dot{q}
\]

For a planar two-joint robot, consider a simplified Jacobian at a particular configuration:
\[
J=
\begin{bmatrix}
1&0\\
0&0.01
\end{bmatrix}
\]

This example represents a configuration where movement in the second Cartesian direction is much less responsive than movement in the first.
Step 1: Calculate singular values
\[
J^TJ=
\begin{bmatrix}
1&0\\
0&0.0001
\end{bmatrix}
\]

Its eigenvalues are:
\[
\lambda_1=1,\qquad\lambda_2=0.0001
\]

Therefore:
\[
\sigma_1=1,\qquad\sigma_2=0.01
\]

Step 2: Calculate condition number
\[
\kappa_2(J)=\frac{1}{0.01}=100
\]

The Jacobian is poorly conditioned.
Step 3: Understand the engineering consequence
Suppose the robot must produce:
\[
\dot{x}=
\begin{bmatrix}
0.1\\
0.1
\end{bmatrix}
\]

Then:
\[
\dot{q}=J^{-1}\dot{x}
=
\begin{bmatrix}
1&0\\
0&100
\end{bmatrix}
\begin{bmatrix}
0.1\\
0.1
\end{bmatrix}
\]

\[
\boxed{
\dot{q}=
\begin{bmatrix}
0.1\\
10
\end{bmatrix}
}
\]

A modest end-effector velocity requires a very high velocity at joint 2.

That may exceed actuator limits, cause vibration, or make control sensitive to measurement noise.
Step 4: Damped least-squares solution
One way to reduce excessive joint velocities is damped least squares:
\[
\boxed{
\dot q=
J^T(JJ^T+\lambda^2I)^{-1}\dot x
}
\]

The damping factor \(\lambda\) controls the trade-off between tracking accuracy and solution magnitude.

For this diagonal Jacobian, the second joint velocity becomes:
\[
\dot q_2=
\frac{0.01}{0.01^2+\lambda^2}(0.1)
\]

If \(\lambda=0.05\):
\[
\dot q_2=
\frac{0.001}{0.0026}
\approx0.3846
\]

Compare this with the undamped value of 10.

The damped result is much smaller, although it no longer produces the requested Cartesian velocity exactly.
Engineering investigation
Build an experiment in which the second singular value decreases from 1 to 0.0001. Record:
- Minimum singular value.
- Condition number.
- Required joint velocity.
- Cartesian tracking error.
- Effect of different damping values.
This demonstrates why SVD is valuable in inverse kinematics and robot control.

## Case Study 8 - aligning two 3D point clouds using SVD
A mobile robot or robotic arm may observe the same physical object from two different positions. The point clouds must be aligned to estimate the relative rotation and translation.

This is a common problem in:
- LiDAR-based localization.
- 3D scanning.
- Robot mapping.
- Object pose estimation.
- Point-cloud registration.
Problem definition
Suppose a sensor observes three corresponding points in its original coordinate system:
\[
P=
\begin{bmatrix}
0&0&0\\
1&0&0\\
0&1&0
\end{bmatrix}
\]

A second observation contains the same points after a 90-degree rotation around the Z-axis and a translation:
\[
R=
\begin{bmatrix}
0&-1&0\\
1&0&0\\
0&0&1
\end{bmatrix}
\]

\[
t=
\begin{bmatrix}
2\\3\\1
\end{bmatrix}
\]

Using row-vector point storage, the transformed points are:
\[
Q=PR^T+\mathbf{1}t^T
\]

Therefore:
\[
Q=
\begin{bmatrix}
2&3&1\\
2&4&1\\
1&3&1
\end{bmatrix}
\]

Your task is to recover \(R\) and \(t\) from \(P\) and \(Q\).
Step 1: Calculate centroids
\[
\bar p=\frac{1}{N}\sum_i p_i
,\qquad
\bar q=\frac{1}{N}\sum_i q_i
\]

For the first point cloud:
\[
\bar p=
\begin{bmatrix}
1/3&1/3&0
\end{bmatrix}
\]

For the second:
\[
\bar q=
\begin{bmatrix}
5/3&10/3&1
\end{bmatrix}
\]

Step 2: Centre the point clouds
\[
P_c=P-\bar p,\qquad Q_c=Q-\bar q
\]

This removes the translation component.
Step 3: Construct the covariance matrix
Using the row-vector convention:
\[
H=P_c^TQ_c
\]

Step 4: Perform SVD
\[
H=U\Sigma V^T
\]

The optimal rotation estimate is:
\[
\boxed{R=V
\begin{bmatrix}
1&0&0\\
0&1&0\\
0&0&\det(VU^T)
\end{bmatrix}
U^T}
\]

The determinant correction is important. Without it, the solution can accidentally be a reflection rather than a proper rotation.
Step 5: Recover translation
\[
\boxed{t=\bar q^T-R\bar p^T}
\]

With the correct convention, the algorithm should recover the specified rotation and translation, up to numerical precision.
Why this is a research-worthy application
A real point-cloud dataset contains noise, missing points, outliers and imperfect correspondences. A useful experiment should compare:
1. Clean point clouds.
2. Gaussian measurement noise.
3. Different point distributions.
4. Outlier contamination.
5. Nearly collinear or nearly planar points.
Measure rotation error, translation error, point alignment RMSE and runtime. SVD gives the least-squares rigid alignment for known correspondences, but it does not by itself solve the correspondence or outlier problem.

## Case Study 9 - finding the dominant orientation of a 3D point cloud
A robot uses LiDAR or a depth camera to observe a surface. We want to estimate the dominant directions of the point cloud.

PCA can identify the principal axes of the observed geometry.








mdpi.com


Problem
Suppose the robot observes points on a roughly planar surface. The point cloud has three coordinates:
\[
P=
\begin{bmatrix}
x_1&y_1&z_1\\
x_2&y_2&z_2\\
\vdots&\vdots&\vdots\\
x_N&y_N&z_N
\end{bmatrix}
\]

We need to estimate:
1. The centroid.
2. The main direction of variation.
3. The second direction within the plane.
4. The direction normal to the plane.
Step 1: Centre the point cloud
\[
P_c=P-\bar P
\]

Step 2: Calculate covariance
\[
C=\frac{1}{N-1}P_c^TP_c
\]

Step 3: Perform eigenvalue decomposition
\[
Cw_i=\lambda_iw_i
\]

Sort the eigenvalues:
\[
\lambda_1\geq\lambda_2\geq\lambda_3
\]

Interpretation:
- \(w_1\): direction of maximum spread.
- \(w_2\): second principal direction.
- \(w_3\): direction of minimum spread.
For a clean planar point cloud, \(w_3\) approximates the plane normal.
Step 4: Estimate a plane
Let the centroid be \(\bar p\) and the normal be \(w_3\).

The plane equation is:
\[
\boxed{w_3^T(p-\bar p)=0}
\]

This can support:
- Surface orientation estimation.
- Robot grasping.
- Table and floor detection.
- Point-cloud segmentation.
- Local geometric feature extraction.
Step 5: Assess the geometry
Use the eigenvalues to understand the point distribution.
Eigenvalue pattern	Likely geometry
\(\lambda_1\gg\lambda_2\approx\lambda_3\)	Approximately line-like
\(\lambda_1\approx\lambda_2\gg\lambda_3\)	Approximately planar
All three similar	Approximately volumetric or isotropic

These are qualitative patterns, not absolute classification rules.
Critical limitation
If the point cloud is perfectly symmetric or has repeated eigenvalues, individual principal directions may not be unique. Noise can cause the estimated orientation to change substantially.

PCA also does not automatically identify which points belong to the surface. Outliers must be addressed, for example using filtering or robust plane-fitting methods.

## Case Study 10 - dimensionality reduction for motor condition monitoring
Imagine a robot's motor produces sensor data containing:
- RMS vibration.
- Peak vibration.
- Vibration kurtosis.
- Motor current.
- Motor temperature.
- Rotational speed.
- Spectral energy in multiple frequency bands.
A fault-monitoring system may have dozens of correlated input features.

PCA can transform these into a smaller number of components before a classification or anomaly-detection model.
Problem definition
Assume:
\[
X\in\mathbb R^{1000\times20}
\]

There are 1,000 measurement windows and 20 extracted features.

We want to determine whether a smaller set of principal components can represent most of the variation.
Workflow
1. Divide data into training and testing sets.
2. Fit a scaler using training data only.
3. Transform training data.
4. Fit PCA on the scaled training data.
5. Select the number of components using the training data.
6. Transform training and testing data using the same fitted PCA.
7. Train a baseline fault classifier on all original features.
8. Train another classifier using the reduced features.
9. Compare the results.
Metrics
Metric	Why it matters
Explained variance	Measures retained statistical variation
Reconstruction error	Measures information lost during dimensionality reduction
Accuracy	Overall classification performance
Precision and recall	Particularly important when faults are rare
F1-score	Balances precision and recall
Inference time	Measures deployment efficiency
Model size	Relevant to embedded robot syste
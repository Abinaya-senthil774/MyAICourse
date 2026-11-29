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

### Example: redundant manipulator

$$J=\begin{bmatrix}1&0&1\\0&1&1\end{bmatrix},\qquad \dot{\mathbf x}=\begin{bmatrix}2\\3\end{bmatrix}$$

Since $J$ has full row rank, $J^+ = J^T(JJ^T)^{-1}$.

1. $JJ^T=\begin{bmatrix}2&1\\1&2\end{bmatrix}$, so $(JJ^T)^{-1}=\tfrac13\begin{bmatrix}2&-1\\-1&2\end{bmatrix}$
2. $(JJ^T)^{-1}\dot{\mathbf x}=\tfrac13\begin{bmatrix}1\\4\end{bmatrix}$
3. $\dot{\mathbf q}=J^T\cdot\tfrac13\begin{bmatrix}1\\4\end{bmatrix}=\begin{bmatrix}1/3\\4/3\\5/3\end{bmatrix}$

**Verify:** $1/3+5/3=2$ ✓ and $4/3+5/3=3$ ✓

This is the **minimum-norm solution**: of all the infinitely many $\dot{\mathbf q}$ that produce the required motion, it is the one with the smallest $\|\dot{\mathbf q}\|$. All three joints contribute to the desired motion.
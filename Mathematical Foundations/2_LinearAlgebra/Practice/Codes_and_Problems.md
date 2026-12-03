# Codes and Problems
 
## Problems
 
## Vectors
 
### Problem 1: Vector magnitude
$\vec A=\begin{bmatrix}6\\8\end{bmatrix}$
 
$$|\vec A|=\sqrt{6^2+8^2}=\sqrt{100}=\mathbf{10}$$
 
### Problem 2: Vector addition
$$\vec A+\vec B=\begin{bmatrix}2+4\\5+1\\3+6\end{bmatrix}=\begin{bmatrix}6\\6\\9\end{bmatrix}$$
 
### Problem 3: Dot product
$$\vec A\cdot\vec B=2(4)+3(5)=8+15=\mathbf{23}$$
 
### Problem 4: Unit vector
$$\hat A=\frac{\vec A}{|\vec A|}=\frac{1}{10}\begin{bmatrix}6\\8\end{bmatrix}=\begin{bmatrix}0.6\\0.8\end{bmatrix}$$
 
### Problem 5: Vector components
$$F_x=200\cos60^\circ=\mathbf{100\ N}$$
$$F_y=200\sin60^\circ=100\sqrt3\approx\mathbf{173.2\ N}$$
 
---
 
## Matrices
 
### Problem 6: Matrix dimensions
$A_{2\times3}$ and $B_{3\times4}$: the inner dimensions match (3 = 3), so **yes, $AB$ can be calculated**. The result is **$2\times4$**.
 
### Problem 7: Matrix addition
$$A+B=\begin{bmatrix}1+5&3+2\\2+6&4+1\end{bmatrix}=\begin{bmatrix}6&5\\8&5\end{bmatrix}$$
 
### Problem 8: Matrix multiplication
$$AB=\begin{bmatrix}1&3\\2&4\end{bmatrix}\begin{bmatrix}5&2\\6&1\end{bmatrix}=\begin{bmatrix}1(5)+3(6)&1(2)+3(1)\\2(5)+4(6)&2(2)+4(1)\end{bmatrix}=\begin{bmatrix}23&5\\34&8\end{bmatrix}$$
 
### Problem 9: Transpose
$$A^T=\begin{bmatrix}1&4\\2&5\\3&6\end{bmatrix}$$
 
### Problem 10: Robotics rotation (90° CCW)
$$R=\begin{bmatrix}\cos90^\circ&-\sin90^\circ\\\sin90^\circ&\cos90^\circ\end{bmatrix}=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$$
 
$$P'=RP=\begin{bmatrix}0(5)-1(2)\\1(5)+0(2)\end{bmatrix}=\begin{bmatrix}-2\\5\end{bmatrix}$$
 
New position: **(−2, 5)**
 
### Problem 11: Neural network calculation
$$Wx=\begin{bmatrix}2(2)+1(4)\\1(2)+3(4)\end{bmatrix}=\begin{bmatrix}8\\14\end{bmatrix},\qquad y=Wx+b=\begin{bmatrix}9\\16\end{bmatrix}$$
 
---
 
## Determinant, Inverse, Rank
 
### Problem 12: Determinant
$$\det A=4(5)-2(3)=20-6=\mathbf{14}$$
 
### Problem 13: Singular or non-singular?
$$\det B=2(3)-6(1)=0$$
 
$B$ is **singular** (row 1 = 2 × row 2).
 
### Problem 14: Inverse
$\det C=3(1)-1(2)=1$
 
$$C^{-1}=\frac{1}{1}\begin{bmatrix}1&-1\\-2&3\end{bmatrix}=\begin{bmatrix}1&-1\\-2&3\end{bmatrix}$$
 
Check: $CC^{-1}=\begin{bmatrix}3-2&-3+3\\2-2&-2+3\end{bmatrix}=I$ ✓
 
### Problem 15: Rank
Row 2 = 2 × Row 1 and Row 3 = 3 × Row 1, so only one independent row.
 
$$\operatorname{rank}(D)=\mathbf{1}$$
 
---
 
## Linear Systems
 
### Problem 16: Simultaneous equations (matrix form)
$$\begin{bmatrix}3&1\\1&2\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}=\begin{bmatrix}11\\9\end{bmatrix}$$
 
$\det=6-1=5$, so $A^{-1}=\frac15\begin{bmatrix}2&-1\\-1&3\end{bmatrix}$:
 
$$\begin{bmatrix}x\\y\end{bmatrix}=\frac15\begin{bmatrix}22-9\\-11+27\end{bmatrix}=\begin{bmatrix}2.6\\3.2\end{bmatrix}$$
 
$x=13/5=2.6,\ y=16/5=3.2$. Check: $3(2.6)+3.2=11$ ✓, $2.6+2(3.2)=9$ ✓
 
### Problem 17: Gaussian elimination
$$\left[\begin{array}{cc|c}2&3&12\\4&1&10\end{array}\right]\xrightarrow{R_2-2R_1}\left[\begin{array}{cc|c}2&3&12\\0&-5&-14\end{array}\right]$$
 
$-5y=-14\Rightarrow y=2.8$. Then $2x=12-3(2.8)=3.6\Rightarrow x=1.8$.
 
**Solution: $x=1.8,\ y=2.8$.** Check: $4(1.8)+2.8=10$ ✓
 
### Problem 18: Robotics application
$$\begin{bmatrix}2&1\\1&2\end{bmatrix}\begin{bmatrix}u_1\\u_2\end{bmatrix}=\begin{bmatrix}8\\7\end{bmatrix}$$
 
$\det=3$, $A^{-1}=\frac13\begin{bmatrix}2&-1\\-1&2\end{bmatrix}$:
 
$$u=\frac13\begin{bmatrix}16-7\\-8+14\end{bmatrix}=\begin{bmatrix}3\\2\end{bmatrix}$$
 
**$u_1=3,\ u_2=2$.** Check: $2(3)+2=8$ ✓, $3+2(2)=7$ ✓
 
### Problem 19: Orthogonality
$$A\cdot B=2(3)+3(-2)=0$$
 
Dot product is zero, so the vectors **are orthogonal**.
 
### Problem 20: Linear combination
$$C=5A+7B=5\begin{bmatrix}1\\0\end{bmatrix}+7\begin{bmatrix}0\\1\end{bmatrix}$$
 
---
 
## Eigenvalues and Applications
 
### Problem 21: Eigenvalues of a diagonal matrix
For a diagonal matrix the eigenvalues are the diagonal entries: **$\lambda=3,\ 7$**.
 
### Problem 22: Characteristic equation
$$\det(B-\lambda I)=(2-\lambda)^2-1=0\;\Rightarrow\;\lambda^2-4\lambda+3=0\;\Rightarrow\;(\lambda-1)(\lambda-3)=0$$
 
**$\lambda=1,\ 3$**
 
### Problem 23: Eigenvector verification
$$Av=\begin{bmatrix}3&1\\1&3\end{bmatrix}\begin{bmatrix}1\\1\end{bmatrix}=\begin{bmatrix}4\\4\end{bmatrix}=4\begin{bmatrix}1\\1\end{bmatrix}$$
 
Yes, $v$ **is an eigenvector**, with **eigenvalue $\lambda=4$**.
 
### Problem 24: Stability (discrete-time)
A discrete-time system is asymptotically stable if all eigenvalues satisfy $|\lambda|<1$.
 
- Eigenvalues $0.5,\ 0.9$: both inside the unit circle → **asymptotically stable**.
- Eigenvalues $0.5,\ 1.2$: $|1.2|>1$ → **unstable** (that mode grows).
### Problem 25: PCA
$$\text{Variance explained}=\frac{\lambda_1}{\lambda_1+\lambda_2}=\frac{90}{100}=\mathbf{90\%}$$
 
---
 
## Orthogonalization
 
### Problem 26: Gram–Schmidt
$a_1=[1,0,1]^T,\ a_2=[1,1,0]^T$
 
**Step 1:** $\|a_1\|=\sqrt2$, so $e_1=\frac{1}{\sqrt2}[1,0,1]^T$.
 
**Step 2:** Remove the component of $a_2$ along $e_1$:
- $a_2\cdot e_1=\frac{1}{\sqrt2}$
- $u_2=a_2-(a_2\cdot e_1)e_1=[1,1,0]^T-\tfrac12[1,0,1]^T=[\tfrac12,\,1,\,-\tfrac12]^T$
- $\|u_2\|=\sqrt{\tfrac14+1+\tfrac14}=\sqrt{3/2}=\tfrac{\sqrt6}{2}$
- $e_2=\frac{1}{\sqrt6}[1,2,-1]^T$
**Orthonormal basis:**
$$e_1=\frac{1}{\sqrt2}\begin{bmatrix}1\\0\\1\end{bmatrix},\qquad e_2=\frac{1}{\sqrt6}\begin{bmatrix}1\\2\\-1\end{bmatrix}$$
 
**Verification:**
- $e_1\cdot e_2=\frac{1(1)+0(2)+1(-1)}{\sqrt{12}}=0$ ✓
- $\|e_1\|^2=\tfrac12+\tfrac12=1$ ✓
- $\|e_2\|^2=\tfrac{1+4+1}{6}=1$ ✓
### Problem 27: QR decomposition
$A=\begin{bmatrix}1&1\\1&0\\0&1\end{bmatrix}$, columns $a_1=[1,1,0]^T,\ a_2=[1,0,1]^T$.
 
**Step 1:** $r_{11}=\|a_1\|=\sqrt2$, $q_1=\frac{1}{\sqrt2}[1,1,0]^T$.
 
**Step 2:** $r_{12}=q_1\cdot a_2=\frac{1}{\sqrt2}$.
$u_2=a_2-r_{12}q_1=[1,0,1]^T-\tfrac12[1,1,0]^T=[\tfrac12,-\tfrac12,1]^T$,
$r_{22}=\|u_2\|=\frac{\sqrt6}{2}$, $q_2=\frac{1}{\sqrt6}[1,-1,2]^T$.
 
$$Q=\begin{bmatrix}\frac1{\sqrt2}&\frac1{\sqrt6}\\\frac1{\sqrt2}&-\frac1{\sqrt6}\\0&\frac2{\sqrt6}\end{bmatrix},\qquad R=\begin{bmatrix}\sqrt2&\frac1{\sqrt2}\\0&\frac{\sqrt6}{2}\end{bmatrix}$$
 
**Verify $A=QR$:**
- Column 1: $\sqrt2\,q_1=[1,1,0]^T$ ✓
- Column 2: $\frac1{\sqrt2}q_1+\frac{\sqrt6}{2}q_2=[\tfrac12,\tfrac12,0]+[\tfrac12,-\tfrac12,1]=[1,0,1]^T$ ✓
---

### Problem 28: Robot actuator response
A simplified actuator system has the state-transition matrix:
\[
A=
\begin{bmatrix}
0.7&0\\
0&0.9
\end{bmatrix}
\]

Initial state:
\[
x_0=
\begin{bmatrix}
5\\3
\end{bmatrix}
\]

Calculate:
1. Eigenvalues and eigenvectors.
2. State after 5 iterations.
3. State after 20 iterations.
4. Which mode decays faster?
5. Estimate how many iterations are required for each component to fall below 1% of its initial magnitude.

### Problem 29: Manipulator vibration
A robot structure has:
\[
M=
\begin{bmatrix}
2&0\\
0&1
\end{bmatrix}
\]

\[
K=
\begin{bmatrix}
6&-2\\
-2&4
\end{bmatrix}
\]

Calculate:

1. The generalized eigenvalues from:
\[
\det(K-\lambda M)=0
\]

2. The natural frequencies.
3. The corresponding mode shapes.
4. Which mode has the higher frequency?
5. What structural change might increase the natural frequencies?

### Problem 30: Robot localization uncertainty
A robot has covariance matrix:
\[
P=
\begin{bmatrix}
9&3\\
3&4
\end{bmatrix}
\]

Calculate:
1. Eigenvalues.
2. Eigenvectors.
3. Principal uncertainty directions.
4. The ratio between maximum and minimum principal variances.
5. Explain how this information can help sensor placement or localization analysis.

### Problem 31:  Diagonalization
Given:
\[
A=
\begin{bmatrix}
6&2\\
2&3
\end{bmatrix}
\]

Calculate:
1. Characteristic polynomial.
2. Eigenvalues.
3. Eigenvectors.
4. \(P\), \(D\) and \(P^{-1}\).
5. Verify \(A=PDP^{-1}\).
6. Calculate \(A^5\) using diagonalization.

### Problem 32: Stability diagnosis
A discrete-time robot controller has eigenvalues:
\[
0.8,\quad -0.95,\quad 1.02
\]

Answer:
1. Is the system asymptotically stable?
2. Which mode grows?
3. What does the negative eigenvalue indicate?
4. What happens to the system if the initial condition has no component along the unstable eigenvector?
5. Why is checking only the determinant insufficient for stability?

### Problem 33: singular values and robot movement
A robot Jacobian has singular values:
\[
\sigma_1=5,\qquad \sigma_2=0.5
\]

Calculate:
1. The 2-norm of the Jacobian.
2. The condition number.
3. The ratio between maximum and minimum directional stretching.
4. Explain what happens if the second singular value approaches zero.

### Problem 34: rank and degrees of freedom
A robot's task Jacobian has singular values:
\[
[4,\ 2,\ 0,\ 0]
\]

Find:
1. The numerical rank.
2. The number of independent task-space directions.
3. The dimension of the null space if the Jacobian has four columns.
4. What this implies about the robot's ability to achieve arbitrary task-space velocities.

### Problem 35:pseudoinverse
Given:
\[
A=
\begin{bmatrix}
2&0\\
0&4
\end{bmatrix}
,\qquad
b=
\begin{bmatrix}
6\\8
\end{bmatrix}
\]

Calculate \(A^+\) and solve:
\[
x=A^+b
\]

Verify by substituting into \(Ax=b\).
### Additional Exercise: Low-Rank Approximation
A data matrix has singular values:
\[
[10,\ 5,\ 2,\ 1]
\]

Calculate:
1. Total squared singular-value energy.
2. Energy retained by a rank-1 approximation.
3. Energy retained by a rank-2 approximation.
4. Rank required to retain at least 95% of the energy.
Explain why retaining 95% of energy may not be sufficient for a safety-critical perception task.

### Problem 36: point-cloud alignment
A robot observes a set of points before and after a rigid transformation.

Explain why the centroids must be subtracted before estimating rotation. What error could arise if you estimate rotation directly from the uncentred coordinates?

### Problem 37: covariance matrix
Given the centred dataset:
\[
X_c=
\begin{bmatrix}
1&2\\
2&1\\
-1&-2\\
-2&-1
\end{bmatrix}
\]

Calculate:
1. \(X_c^TX_c\).
2. The sample covariance matrix.
3. The eigenvalues of the covariance matrix.
4. The first principal direction.
5. The percentage of variance explained by PC1.

### Problem 38: explained variance
A robot perception dataset has covariance eigenvalues:
\[
[12,\ 6,\ 1.5,\ 0.5]
\]

Calculate:
1. Total variance.
2. Individual explained variance ratios.
3. Cumulative explained variance.
4. Minimum components required to retain at least 90% variance.
5. Minimum components required to retain at least 95% variance.

### Problem 39: feature standardisation
A mobile robot collects two features:
- Velocity: values around 0–2 m/s.
- Motor current: values around 0–100 A.
Explain why PCA on the raw covariance matrix may favour current.

Calculate the standardised values for one observation with velocity \(1.5\), mean velocity \(1.0\), velocity standard deviation \(0.5\); and current \(60\), mean current \(50\), current standard deviation \(10\).

### Problem 40: dimensionality reduction and reconstruction
A dataset has eigenvalues:
\[
[9,\ 4,\ 1]
\]

You retain only two components.

Calculate:
1. The retained variance.
2. The discarded variance.
3. The percentage of variance lost.
4. Explain what this means for reconstruction.

### Problem 41: point-cloud geometry
A 3D point cloud has covariance eigenvalues:
\[
[10,\ 9.5,\ 0.01]
\]

Answer:
1. Is the point cloud approximately planar, linear or volumetric?
2. Which eigenvector estimates the surface normal?
3. Why could measurement noise affect the estimated normal?
4. What happens if the second eigenvalue is also very small?

### Problem 42: PCA for motor-fault monitoring
A motor-fault dataset contains 30 features. PCA retains 5 components and explains 96% of the variance.

A classifier trained on the original features has:
- Recall: 98%
- Inference time: 12 ms
The PCA-based classifier has:
- Recall: 90%
- Inference time: 5 ms
Discuss whether this is an acceptable engineering trade-off. What additional information would you need before deciding?

### Problem 43: gradient calculation
Given:
\[
f(x,y)=3x^2+2xy+4y^2
\]

Calculate:
1. \(\partial f/\partial x\).
2. \(\partial f/\partial y\).
3. The gradient.
4. The gradient at \((1,2)\).
5. The directional derivative along the unit vector:
   \[
   d=\frac1{\sqrt2}\begin{bmatrix}1\1\end{bmatrix}
   \]
### Problem 44: Jacobian calculation
Given:
\[
f(x,y)=
\begin{bmatrix}
x^2+y^2\\
xy\\
x-y
\end{bmatrix}
\]

Calculate the \(3\times2\) Jacobian matrix.

Then evaluate it at:
\[
(x,y)=(2,1)
\]

Explain the physical meaning of the three rows and two columns if the inputs represent robot joint variables and the outputs represent three measured quantities.

### Problem 45: Hessian and classification
Given:
\[
f(x,y)=2x^2+4xy+5y^2
\]

Calculate:
1. The gradient.
2. The Hessian.
3. The determinant of the Hessian.
4. Its eigenvalues.
5. Whether the Hessian is positive definite, negative definite or indefinite.
What does this imply about the curvature of the function?

### Problem 46: least-squares gradient
Given:
\[
A=
\begin{bmatrix}
1&0\\
1&1\\
1&2
\end{bmatrix}
,\qquad
b=
\begin{bmatrix}
1\\2\\2
\end{bmatrix}
\]

and:
\[
J(x)=\frac12\|Ax-b\|^2
\]

Calculate:
1. \(\nabla J(x)\).
2. \(A^TA\).
3. The Hessian.
4. The least-squares minimiser by solving the normal equations.
Verify that the gradient is zero at the solution.

### Problem 47: two-link robot Jacobian
For:
\[
L_1=0.5\text{ m},\qquad L_2=0.3\text{ m}
\]

\[
\theta_1=30^\circ,\qquad\theta_2=60^\circ
\]

Calculate:
1. End-effector position.
2. The Jacobian.
3. End-effector velocity for:
   \[
   \dot q=\begin{bmatrix}0.2\0.4\end{bmatrix}
   \text{ rad/s}
   \]
4. Verify the result with a small numerical joint displacement.

### Problem 48: trajectory optimization
Given:
\[
X_{\text{ref}}=
\begin{bmatrix}
0\\1\\2\\4
\end{bmatrix}
,\qquad
X=
\begin{bmatrix}
0\\0\\0\\0
\end{bmatrix}
,\qquad
\lambda=2
\]

Calculate:
1. The first-difference matrix \(D\).
2. The smoothness matrix \(L=D^TD\).
3. The cost \(J(X)\).
4. The gradient \(\nabla J(X)\).
5. One gradient-descent update with \(\alpha=0.1\).


# Part B: Python Implementation Exercises
 
All examples use NumPy/SciPy/Matplotlib. Install with `pip install numpy scipy matplotlib`.
 
## 1. Position of a simple robotic arm (2-link planar, forward kinematics)
 
```python
import numpy as np
 
# Assumed parameters
base = np.array([0.0, 0.0])      # base position
l1, l2 = 1.0, 0.8                # link lengths (m)
q1, q2 = np.deg2rad(40), np.deg2rad(30)   # joint angles
 
# Joint 2 (elbow) and end-effector positions
elbow = base + np.array([l1*np.cos(q1), l1*np.sin(q1)])
end   = elbow + np.array([l2*np.cos(q1+q2), l2*np.sin(q1+q2)])
 
print("Elbow position:", elbow.round(4))
print("End-effector  :", end.round(4))
```
 
## 2. Neural-network linear layer (NumPy)
 
```python
import numpy as np
 
class Linear:
    def __init__(self, n_in, n_out, seed=0):
        rng = np.random.default_rng(seed)
        self.W = rng.normal(0, 0.1, size=(n_out, n_in))
        self.b = np.zeros(n_out)
 
    def forward(self, x):
        return self.W @ x + self.b       # y = Wx + b
 
layer = Linear(3, 2)
x = np.array([1.0, 2.0, 3.0])
print("Output:", layer.forward(x))
 
# Check against Problem 11
W = np.array([[2, 1], [1, 3]]); x = np.array([2, 4]); b = np.array([1, 2])
print(W @ x + b)                         # [ 9 16]
```
 
## 3. LU decomposition (SciPy)
 
```python
import numpy as np
from scipy.linalg import lu, lu_factor, lu_solve
 
A = np.array([[2., 1., 1.], [4., -6., 0.], [-2., 7., 2.]])
P, L, U = lu(A)
print("P =\n", P, "\nL =\n", L, "\nU =\n", U)
print("A == P @ L @ U ?", np.allclose(A, P @ L @ U))
 
# Reuse the factorization to solve Ax = b
b = np.array([5., -2., 9.])
x = lu_solve(lu_factor(A), b)
print("x =", x)
```
 
## 4. Program that accepts a matrix and solves a linear system
 
```python
import numpy as np
 
def read_matrix():
    n = int(input("Number of equations/unknowns n: "))
    print(f"Enter the {n}x{n} matrix A, one row per line (space-separated):")
    A = np.array([list(map(float, input().split())) for _ in range(n)])
    b = np.array(list(map(float, input(f"Enter b ({n} values): ").split())))
    return A, b
 
def main():
    A, b = read_matrix()
    rank = np.linalg.matrix_rank(A)
    if rank < A.shape[0]:
        print(f"Matrix is singular (rank {rank}); no unique solution.")
        return
    x = np.linalg.solve(A, b)
    print("Solution:", x)
    print("Residual ||Ax-b||:", np.linalg.norm(A @ x - b))
 
if __name__ == "__main__":
    main()
```
 
## 5. Eigenvalues and eigenvectors for three matrices
 
```python
import numpy as np
 
matrices = {
    "diagonal":  np.array([[3, 0], [0, 7]]),
    "symmetric": np.array([[2, 1], [1, 2]]),
    "general":   np.array([[4, 1], [2, 3]]),
}
 
for name, M in matrices.items():
    vals, vecs = np.linalg.eig(M)
    print(f"\n{name}:\n eigenvalues  = {vals}\n eigenvectors (columns) =\n{vecs}")
```
 
## 6. Verify the eigenvector equation $Av=\lambda v$
 
```python
import numpy as np
 
A = np.array([[3., 1.], [1., 3.]])
vals, vecs = np.linalg.eig(A)
 
for i in range(len(vals)):
    v, lam = vecs[:, i], vals[i]
    print(f"lambda={lam:.3f}:  Av={A @ v},  lambda*v={lam * v},  "
          f"equal? {np.allclose(A @ v, lam * v)}")
```
 
## 7. Diagonalization ($A=PDP^{-1}$)
 
```python
import numpy as np
 
A = np.array([[2., 1.], [1., 2.]])      # symmetric -> diagonalizable
vals, P = np.linalg.eig(A)
D = np.diag(vals)
 
print("D =\n", D)
print("A = P D P^-1 ?", np.allclose(A, P @ D @ np.linalg.inv(P)))
 
# Payoff: fast matrix powers  A^5 = P D^5 P^-1
A5 = P @ np.diag(vals**5) @ np.linalg.inv(P)
print("A^5 matches:", np.allclose(A5, np.linalg.matrix_power(A, 5)))
```
 
## 8. SVD of a rectangular matrix
 
```python
import numpy as np
 
A = np.array([[1., 1.], [1., 0.], [0., 1.]])   # 3x2
U, s, Vt = np.linalg.svd(A, full_matrices=False)
print("Singular values:", s)
print("Rank:", np.sum(s > 1e-10))
 
# Reconstruct
print("Reconstruction OK:", np.allclose(A, U @ np.diag(s) @ Vt))
 
# Condition number = s_max / s_min
print("Condition number:", s[0] / s[-1])
```
 
## 9. PCA on a sample dataset with explained variance
 
```python
import numpy as np
 
rng = np.random.default_rng(1)
# 200 correlated 2D points
X = rng.multivariate_normal([0, 0], [[3, 2], [2, 2]], size=200)
 
Xc = X - X.mean(axis=0)                     # centre the data
C = np.cov(Xc, rowvar=False)                # covariance matrix
vals, vecs = np.linalg.eigh(C)              # eigh for symmetric matrices
 
idx = np.argsort(vals)[::-1]                # sort descending
vals, vecs = vals[idx], vecs[:, idx]
 
explained = vals / vals.sum()
print("Eigenvalues:", vals)
print("Explained variance ratio:", explained)
print("PC1 explains {:.1f}%".format(100 * explained[0]))
 
Z = Xc @ vecs[:, :1]                        # project onto first PC
```
 
## 10. Discrete-time system and stability
 
```python
import numpy as np
import matplotlib.pyplot as plt
 
def simulate(A, x0, steps=30):
    xs = [x0]
    for _ in range(steps):
        xs.append(A @ xs[-1])
    return np.array(xs)
 
A_stable   = np.diag([0.5, 0.9])
A_unstable = np.diag([0.5, 1.2])
 
for name, A in [("stable", A_stable), ("unstable", A_unstable)]:
    rho = max(abs(np.linalg.eigvals(A)))    # spectral radius
    print(f"{name}: spectral radius = {rho}  ->  "
          f"{'asymptotically stable' if rho < 1 else 'NOT stable'}")
    traj = simulate(A, np.array([1.0, 1.0]))
    plt.plot(np.linalg.norm(traj, axis=1), label=name)
 
plt.xlabel("step k"); plt.ylabel("||x_k||"); plt.legend(); plt.yscale("log")
plt.title("Discrete-time stability"); plt.show()
```
**Observation:** the stable system's state decays to zero (spectral radius < 1), while the unstable one grows without bound (spectral radius > 

## 11. Norms
Vector and matrix norms
For at least five vectors and five matrices, calculate:
- L1 norm.
- L2 norm.
- L-infinity norm.
- Frobenius norm.
- Induced matrix norms.
Explain what each measurement tells you.

## 12. Condition-number experiment
Construct five matrices with different condition numbers.

For example:
\[
A_1=
\begin{bmatrix}
1&0\\0&1
\end{bmatrix}
\]

\[
A_2=
\begin{bmatrix}
1&0\\0&0.1
\end{bmatrix}
\]

\[
A_3=
\begin{bmatrix}
1&0\\0&0.001
\end{bmatrix}
\]

Continue with more extreme values.

Plot:
- Condition number.
- Relative input perturbation.
- Relative solution error.

## 13. Robotics Jacobian
Implement a two-link planar robot Jacobian.

Vary the second joint angle from \(0\) to \(\pi\).

Calculate:
\[
\kappa_2(J)
\]

Plot condition number against joint angle.

Explain where the singularities occur.

## 14. Damped least-squares inverse kinematics
Implement:
\[
\dot{\mathbf q}
=
J^T(JJ^T+\lambda^2I)^{-1}\dot{\mathbf x}
\]

Compare:
- Ordinary pseudoinverse.
- Damped least squares.
Test the robot near a singular configuration.

Measure joint velocity magnitude and end-effector velocity error.
 
### 15. Write a function that calculates eigenvalues and eigenvectors and verifies each eigenpair.


### 16. Write a function that checks whether a matrix is diagonalizable numerically.


### 17. Write a simulation that calculates x(k+1) = Ax(k) for 100 steps.

### 18. Implement a generalized eigenvalue solver for a mechanical vibration system.

### 19. Write a function that verifies:
\[
|A-U\Sigma V^T|_F<10^{-10}
\]
for a well-scaled test matrix.

### 20. Implement numerical rank using a tolerance you calculate yourself.

### 21.Implement a pseudoinverse using SVD, including a configurable singular-value cutoff.

### 22. Write a low-rank approximation function that accepts the requested rank \(r\).

### 23. Implement the Kabsch alignment algorithm and test it using a known 3D rotation and translation.

### 24. Add Gaussian noise to the transformed point cloud and measure how the alignment error changes.

### 25. Reconstruct_data(X, components) – project and reconstruct the original observations.

### 26. select_components(eigenvalues, threshold) – find the minimum component count for a target variance.

### 27. estimate_plane_normal(points) – estimate a 3D plane normal using PCA.

### 28. compare_pca_methods(X) – compare covariance-based PCA and SVD-based PCA.

### For the following code problems
Required test conditions:
- At least three different input dimensions.
- At least three robot configurations.
- Multiple finite-difference step sizes.
- A singular or near-singular Jacobian configuration.
- A convex quadratic optimization problem.
- A comparison of analytical and numerical derivatives.

### gradient(f, x) – central finite-difference gradient for a scalar function.

### jacobian(f, x) – central finite-difference Jacobian for a vector-valued function.

### hessian_from_gradient(grad_f, x) – numerical Hessian.

### two_link_jacobian(q, L1, L2) – analytical robot Jacobian.

### verify_jacobian(analytical, numerical) – calculate absolute and relative error.

### quadratic_cost(x, A, b) – least-squares cost and gradient.

### trajectory_cost(X, X_ref, lam) – trajectory objective.

### trajectory_gradient(X, X_ref, lam) – analytical gradient.

### gradient_descent(f, grad_f, x0, alpha) – optimizer with convergence monitoring.

---


# Part D: Worked Python Implementations for Programming Exercises 15–23

The following implementations correspond to the programming exercises numbered 15–23 in Part B. They are kept in a separate section so that they are not confused with the earlier numerical/application problem set, which uses some of the same numbers.

## Programming Exercise 15: Eigenvalues, eigenvectors, and eigenpair verification

```python
import numpy as np

def eigenpairs_with_verification(A, tol=1e-9):
    A = np.asarray(A, dtype=float)
    values, vectors = np.linalg.eig(A)
    results = []

    for i, lam in enumerate(values):
        v = vectors[:, i]
        residual = np.linalg.norm(A @ v - lam * v)
        results.append({
            "eigenvalue": lam,
            "eigenvector": v,
            "residual": residual,
            "verified": residual <= tol * max(1.0, np.linalg.norm(A))
        })
    return results

A = np.array([[4., 1.], [2., 3.]])
for item in eigenpairs_with_verification(A):
    print(item)
```

The residual \(||Av-\lambda v||_2\) measures how closely each computed pair satisfies the eigenvalue equation.

## Programming Exercise 16: Numerical diagonalizability check

```python
import numpy as np

def check_diagonalizable(A, tol=1e-9):
    A = np.asarray(A, dtype=float)
    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        raise ValueError("A must be square.")

    values, vectors = np.linalg.eig(A)
    n = A.shape[0]

    rank = np.linalg.matrix_rank(vectors, tol=tol)
    condition = np.linalg.cond(vectors)
    return {
        "diagonalizable_numerically": rank == n,
        "eigenvector_matrix_rank": rank,
        "matrix_size": n,
        "eigenvector_matrix_condition": condition,
        "warning": "A very large condition number means the numerical test may be unreliable."
    }

print(check_diagonalizable(np.array([[2., 1.], [1., 2.]])))
print(check_diagonalizable(np.array([[1., 1.], [0., 1.]])))
```

A matrix is diagonalizable when it has a complete set of linearly independent eigenvectors. Numerically, the eigenvector matrix should have full rank. A poorly conditioned eigenvector matrix makes the decision sensitive to floating-point error.

## Programming Exercise 17: Discrete state simulation for 100 steps

```python
import numpy as np
import matplotlib.pyplot as plt

def simulate_discrete_system(A, x0, steps=100):
    A = np.asarray(A, dtype=float)
    x = np.asarray(x0, dtype=float)
    if A.shape != (x.size, x.size):
        raise ValueError("A must be square and compatible with x0.")

    states = np.empty((steps + 1, x.size))
    states[0] = x
    for k in range(steps):
        states[k + 1] = A @ states[k]
    return states

A = np.array([[0.90, 0.05], [0.00, 0.80]])
x0 = np.array([1.0, 2.0])
states = simulate_discrete_system(A, x0, 100)

plt.plot(states[:, 0], label="State x1")
plt.plot(states[:, 1], label="State x2")
plt.xlabel("Step k")
plt.ylabel("State value")
plt.title("Discrete-time state evolution")
plt.legend()
plt.grid(True)
plt.show()
```

The simulation applies \(x_{k+1}=Ax_k\) repeatedly, storing the initial state and all 100 subsequent states.

## Programming Exercise 18: Generalized eigenvalue solver for mechanical vibration

For an undamped system, the vibration modes satisfy \(K\phi=\omega^2M\phi\), where \(K\) is the stiffness matrix and \(M\) is the mass matrix.

```python
import numpy as np
from scipy.linalg import eigh

def vibration_modes(K, M):
    K = np.asarray(K, dtype=float)
    M = np.asarray(M, dtype=float)
    if K.shape != M.shape or K.shape[0] != K.shape[1]:
        raise ValueError("K and M must be square matrices of the same size.")

    eigenvalues, modes = eigh(K, M)
    if np.any(eigenvalues < -1e-10):
        raise ValueError("Negative eigenvalue: check the physical model.")

    omega = np.sqrt(np.clip(eigenvalues, 0.0, None))
    frequencies_hz = omega / (2 * np.pi)
    return eigenvalues, omega, frequencies_hz, modes

M = np.diag([2.0, 1.0])
K = np.array([[6.0, -2.0], [-2.0, 4.0]])
lam, omega, freq, modes = vibration_modes(K, M)

print("Eigenvalues (omega^2):", lam)
print("Natural frequencies (rad/s):", omega)
print("Natural frequencies (Hz):", freq)
print("Mode shapes (columns):\n", modes)
```

`eigh` is appropriate here because the standard mechanical mass and stiffness matrices are symmetric, and the mass matrix should be positive definite.

## Programming Exercise 19: Verify SVD reconstruction

```python
import numpy as np

def verify_svd_reconstruction(A, tolerance=1e-10):
    A = np.asarray(A, dtype=float)
    U, singular_values, Vt = np.linalg.svd(A, full_matrices=False)
    reconstructed = U @ np.diag(singular_values) @ Vt
    error = np.linalg.norm(A - reconstructed, ord="fro")
    return {
        "frobenius_error": error,
        "tolerance": tolerance,
        "verified": error < tolerance,
        "U": U,
        "singular_values": singular_values,
        "Vt": Vt
    }

A = np.array([[3.0, 1.0], [0.0, 2.0], [1.0, 4.0]])
result = verify_svd_reconstruction(A)
print("Reconstruction error:", result["frobenius_error"])
print("Verified:", result["verified"])
```

The requested inequality is checked directly using the Frobenius norm. A well-scaled test matrix helps avoid an unnecessarily strict absolute tolerance.

## Programming Exercise 20: Numerical rank with a calculated tolerance

```python
import numpy as np

def numerical_rank(A):
    A = np.asarray(A, dtype=float)
    singular_values = np.linalg.svd(A, compute_uv=False)
    if singular_values.size == 0:
        return 0, 0.0, singular_values

    tol = max(A.shape) * np.finfo(float).eps * singular_values[0]
    rank = int(np.sum(singular_values > tol))
    return rank, tol, singular_values

A = np.array([[1., 2., 3.], [2., 4., 6.], [1., 1., 1.]])
rank, tol, s = numerical_rank(A)
print("Singular values:", s)
print("Calculated tolerance:", tol)
print("Numerical rank:", rank)
```

The tolerance follows the common floating-point rule
\(\tau=\max(m,n)\epsilon_{\mathrm{machine}}\sigma_{\max}\).

## Programming Exercise 21: Pseudoinverse using SVD and configurable cutoff

```python
import numpy as np

def pseudoinverse_svd(A, rtol=None, atol=0.0):
    A = np.asarray(A, dtype=float)
    U, s, Vt = np.linalg.svd(A, full_matrices=False)

    if rtol is None:
        rtol = max(A.shape) * np.finfo(float).eps
    cutoff = max(atol, rtol * s[0]) if s.size else atol

    s_inv = np.zeros_like(s)
    keep = s > cutoff
    s_inv[keep] = 1.0 / s[keep]
    A_pinv = Vt.T @ np.diag(s_inv) @ U.T
    return A_pinv, cutoff

A = np.array([[1., 0.], [0., 1.], [1., 1.]])
A_pinv, cutoff = pseudoinverse_svd(A, rtol=1e-10)
print("Pseudoinverse:\n", A_pinv)
print("Cutoff:", cutoff)
print("Moore-Penrose check:", np.allclose(A @ A_pinv @ A, A))
```

The relative cutoff controls which singular values are treated as numerically zero. Increasing it suppresses small, noise-sensitive singular directions.

## Programming Exercise 22: Rank-r low-rank approximation

```python
import numpy as np

def low_rank_approximation(A, r):
    A = np.asarray(A, dtype=float)
    U, s, Vt = np.linalg.svd(A, full_matrices=False)
    if not 1 <= r <= len(s):
        raise ValueError("r must be between 1 and the number of singular values.")

    A_r = U[:, :r] @ np.diag(s[:r]) @ Vt[:r, :]
    return A_r, s

A = np.array([[4., 0., 0.], [0., 2., 0.], [0., 0., 1.]])
A2, singular_values = low_rank_approximation(A, r=2)
print("Singular values:", singular_values)
print("Rank-2 approximation:\n", A2)
print("Frobenius approximation error:", np.linalg.norm(A - A2, ord="fro"))
```

Truncating the SVD to the largest \(r\) singular values gives the best rank-\(r\) approximation in the Frobenius norm.

## Programming Exercise 23: Kabsch point-cloud alignment

The implementation below finds the rigid rotation and translation that align corresponding points. Points are stored row-wise.

```python
import numpy as np

def kabsch_alignment(P, Q):
    P = np.asarray(P, dtype=float)
    Q = np.asarray(Q, dtype=float)
    if P.shape != Q.shape or P.ndim != 2 or P.shape[1] != 3:
        raise ValueError("P and Q must have the same (N, 3) shape.")

    p_mean = P.mean(axis=0)
    q_mean = Q.mean(axis=0)
    Pc = P - p_mean
    Qc = Q - q_mean

    H = Pc.T @ Qc
    U, _, Vt = np.linalg.svd(H)
    correction = np.eye(3)
    correction[2, 2] = np.linalg.det(U @ Vt)
    R = U @ correction @ Vt
    t = q_mean - p_mean @ R
    P_aligned = P @ R + t
    return R, t, P_aligned

# Generate a known 3D rotation (about z) and translation.
theta = np.deg2rad(30.0)
R_true = np.array([
    [np.cos(theta), -np.sin(theta), 0.0],
    [np.sin(theta),  np.cos(theta), 0.0],
    [0.0,            0.0,           1.0]
])
t_true = np.array([1.0, -2.0, 0.5])

P = np.array([
    [0., 0., 0.],
    [1., 0., 0.],
    [0., 1., 0.],
    [0., 0., 1.],
    [1., 1., 1.]
])
Q = P @ R_true + t_true

R_est, t_est, P_fit = kabsch_alignment(P, Q)
print("Rotation error:", np.linalg.norm(R_est - R_true))
print("Translation error:", np.linalg.norm(t_est - t_true))
print("Point alignment RMS error:",
      np.sqrt(np.mean(np.sum((P_fit - Q)**2, axis=1))))
```

The determinant correction prevents the SVD solution from returning a reflection. For exact, non-degenerate test points, the recovered rotation, translation, and alignment error should be close to their theoretical values, subject to floating-point precision.


# Part C: Worked Solutions for the Extended Problem Set

This section supplies worked answers for the numerical/application exercises that were originally posed without solutions. The separate programming exercises 15–23 are implemented in Part D above; their numbering is independent of the numerical problem numbering.

## Problem 20: Linear Combination

The expression defines \(A=[1,0]^T\) and \(B=[0,1]^T\). Therefore,

\[
C=5A+7B
=5\begin{bmatrix}1\0\end{bmatrix}
+7\begin{bmatrix}0\1\end{bmatrix}
=\boxed{\begin{bmatrix}5\7\end{bmatrix}}.
\]

## Problem 28: Robot Actuator Response

Given \(A=\operatorname{diag}(0.7,0.9)\) and \(\mathbf x_0=[5,3]^T\):

1. **Eigenvalues and eigenvectors**

   \[
   \lambda_1=0.7,\quad v_1=[1,0]^T;\qquad
   \lambda_2=0.9,\quad v_2=[0,1]^T.
   \]

2. **State after five iterations**

   \[
   \mathbf x_5=A^5\mathbf x_0
   =\begin{bmatrix}5(0.7)^5\\3(0.9)^5\end{bmatrix}
   \approx\begin{bmatrix}0.84035\\1.77147\end{bmatrix}.
   \]

3. **State after twenty iterations**

   \[
   \mathbf x_{20}
   =\begin{bmatrix}5(0.7)^{20}\\3(0.9)^{20}\end{bmatrix}
   \approx\begin{bmatrix}0.0039896\\0.364730\end{bmatrix}.
   \]

4. **Faster-decaying mode:** the first component, because \(0.7<0.9\).

5. **Iterations to fall below 1% of the initial magnitude**

   Require \(|\lambda|^k<0.01\). Thus
   \(k>\ln(0.01)/\ln|\lambda|\).
   The first component requires **13 iterations** and the second requires **44 iterations**.

## Problem 29: Manipulator Vibration

Solve the generalised eigenvalue problem \(K\mathbf v=\lambda M\mathbf v\).

\[
\det(K-\lambda M)
=\begin{vmatrix}6-2\lambda&-2\\-2&4-\lambda\end{vmatrix}
=2(\lambda-2)(\lambda-5)=0.
\]

Therefore \(\lambda_1=2\) and \(\lambda_2=5\).

- For \(\lambda=2\), a mode shape is \(\mathbf v_1=[1,1]^T\).
- For \(\lambda=5\), a mode shape is \(\mathbf v_2=[1,-2]^T\).

The natural angular frequencies are

\[
\omega_1=\sqrt2\approx1.414\ \text{rad/s},\qquad
\omega_2=\sqrt5\approx2.236\ \text{rad/s}.
\]

The second mode has the higher frequency. Increasing effective stiffness or reducing mass generally raises natural frequencies; the actual effect depends on how the structural change affects each mode.

## Problem 30: Robot Localisation Uncertainty

For \(P=\begin{bmatrix}9&3\\3&4\end{bmatrix}\),

\[
\det(P-\lambda I)=\lambda^2-13\lambda+27=0.
\]

Hence

\[
\lambda_{\max,\min}=\frac{13\pm\sqrt{61}}2
\approx10.4051,\ 2.5949.
\]

Corresponding eigenvector directions can be taken as

\[
v_{\max}\propto
\begin{bmatrix}(5+\sqrt{61})/6\\1\end{bmatrix},
\qquad
v_{\min}\propto
\begin{bmatrix}(5-\sqrt{61})/6\\1\end{bmatrix}.
\]

Normalise these vectors if unit eigenvectors are required. The eigenvectors give the principal uncertainty directions; the eigenvalues give the variances along them.

\[
\frac{\lambda_{\max}}{\lambda_{\min}}
=\frac{13+\sqrt{61}}{13-\sqrt{61}}
\approx4.01.
\]

The larger-variance direction is less certain. Sensor placement or measurement design can prioritise reducing uncertainty along that direction.

## Problem 31: Diagonalisation

For \(A=\begin{bmatrix}6&2\\2&3\end{bmatrix}\),

\[
\det(A-\lambda I)
=(6-\lambda)(3-\lambda)-4
=\lambda^2-9\lambda+14
=(\lambda-7)(\lambda-2).
\]

Thus the eigenvalues are \(7\) and \(2\). Choose eigenvectors

\[
v_1=\begin{bmatrix}2\\1\end{bmatrix},\qquad
v_2=\begin{bmatrix}-1\\2\end{bmatrix}.
\]

Then

\[
P=\begin{bmatrix}2&-1\\1&2\end{bmatrix},\quad
D=\begin{bmatrix}7&0\\0&2\end{bmatrix},\quad
P^{-1}=\frac15\begin{bmatrix}2&1\\-1&2\end{bmatrix}.
\]

These satisfy \(A=PDP^{-1}\). Therefore

\[
A^5=PD^5P^{-1}
=\begin{bmatrix}13452&6710\\6710&3387\end{bmatrix}.
\]

## Problem 32: Stability Diagnosis

The eigenvalues are \(0.8,-0.95,1.02\).

1. The system is **not asymptotically stable**, because one eigenvalue has magnitude \(1.02>1\).
2. The mode associated with \(1.02\) grows.
3. The negative eigenvalue \(-0.95\) produces sign alternation from one step to the next, while its magnitude below one makes the mode decay.
4. If the initial state has exactly zero component along the unstable eigenvector, that unstable mode is not excited in the ideal linear model; the remaining modes decay. In practice, disturbances and numerical errors can excite it.
5. The determinant is the product of eigenvalues. A product alone does not reveal whether each eigenvalue lies inside the unit circle; for example, one eigenvalue can exceed one while another has small magnitude.

## Problem 33: Singular Values and Robot Movement

Given \(\sigma_{\max}=5\) and \(\sigma_{\min}=0.5\):

\[
\|J\|_2=\sigma_{\max}=5,\qquad
\kappa_2(J)=\frac{5}{0.5}=10.
\]

The maximum-to-minimum directional stretching ratio is **10**. If the second singular value approaches zero, the condition number grows without bound; motion in one task-space direction becomes poorly controllable, and inverse-kinematics solutions can require very large joint velocities.

## Problem 34: Rank and Degrees of Freedom

The singular values are \([4,2,0,0]\).

1. Numerical rank: **2** (using the exact zero values supplied).
2. Independent task-space directions: **2**.
3. With four columns, nullity \(=4-2=\mathbf2\).
4. The Jacobian can produce only a two-dimensional subspace of task-space velocities. It cannot produce an arbitrary velocity in a task space with more than two independent dimensions.

## Problem 35: Pseudoinverse

For \(A=\operatorname{diag}(2,4)\), the matrix is invertible, so its pseudoinverse equals its inverse:

\[
A^+=A^{-1}=\begin{bmatrix}1/2&0\\0&1/4\end{bmatrix}.
\]

Therefore

\[
x=A^+b
=\begin{bmatrix}1/2&0\\0&1/4\end{bmatrix}
\begin{bmatrix}6\\8\end{bmatrix}
=\begin{bmatrix}3\\2\end{bmatrix}.
\]

Verification: \(Ax=[6,8]^T=b\).

## Additional Exercise: Low-Rank Approximation

The singular values are \([10,5,2,1]\). Total squared energy is

\[
10^2+5^2+2^2+1^2=130.
\]

- Rank-1 retained energy: \(100/130\approx\mathbf{76.92\%}\).
- Rank-2 retained energy: \(125/130\approx\mathbf{96.15\%}\).
- Minimum rank for at least 95%: **2**.

Retaining 95% of total energy may still discard a low-variance feature that is crucial for detecting a rare or safety-critical fault. Explained variance is not the same as task performance or safety.

## Problem 36: Point-Cloud Alignment

Subtracting the centroids removes the translation component:

\[
P_c=P-\bar p,\qquad Q_c=Q-\bar q.
\]

Rotation can then be estimated from the centred point distributions. If the original, uncentred coordinates are used directly, the translation can contaminate the covariance/cross-covariance calculation and bias the estimated rotation. After estimating rotation, translation is recovered from the centroids.

## Problem 37: Covariance Matrix

For the supplied centred data,

\[
X_c^TX_c=
\begin{bmatrix}10&8\\8&10\end{bmatrix}.
\]

There are \(N=4\) observations, so the sample covariance is

\[
C=\frac{1}{N-1}X_c^TX_c
=\begin{bmatrix}10/3&8/3\\8/3&10/3\end{bmatrix}.
\]

Its eigenvalues are \(6\) and \(2/3\). A unit first principal direction is

\[
w_1=\frac1{\sqrt2}\begin{bmatrix}1\\1\end{bmatrix}.
\]

The explained variance of PC1 is

\[
\frac{6}{6+2/3}=0.9=\mathbf{90\%}.
\]

## Problem 38: Explained Variance

Eigenvalues: \([12,6,1.5,0.5]\). Total variance \(=20\).

| Component | Individual explained variance | Cumulative |
|---|---:|---:|
| PC1 | 60% | 60% |
| PC2 | 30% | 90% |
| PC3 | 7.5% | 97.5% |
| PC4 | 2.5% | 100% |

Minimum components: **2** for at least 90%; **3** for at least 95%.

## Problem 39: Feature Standardisation

Raw covariance PCA may favour motor current because its numerical scale and variance can be much larger than velocity's. Standardisation puts both features on a comparable scale:

\[
z_v=\frac{1.5-1.0}{0.5}=\mathbf1,\qquad
z_I=\frac{60-50}{10}=\mathbf1.
\]

The standardised observation is \([1,1]^T\).

## Problem 40: Dimensionality Reduction and Reconstruction

Total variance \(=9+4+1=14\). Retaining two components preserves \(9+4=13\).

- Retained variance: **13**.
- Discarded variance: **1**.
- Percentage lost: \(1/14\times100\approx\mathbf{7.14\%}\).

The reconstruction omits variation along the third principal direction. The actual reconstruction error depends on the data and the retained subspace; for PCA, the discarded eigenvalue sum is the average squared reconstruction error under the usual centred-data convention.

## Problem 41: Point-Cloud Geometry

The eigenvalues are \([10,9.5,0.01]\). Two large eigenvalues and one very small eigenvalue indicate an approximately **planar** point cloud. The eigenvector associated with \(0.01\), the smallest eigenvalue, estimates the plane normal.

Noise can perturb the covariance matrix and rotate the estimated eigenvector, especially when the separation between eigenvalues is small. If the second eigenvalue also becomes very small, the point cloud becomes approximately line-like; a unique plane normal is then not well determined.

## Problem 42: PCA for Motor-Fault Monitoring

The PCA classifier reduces inference time from 12 ms to 5 ms, but recall falls from 98% to 90% (an 8-percentage-point reduction). Whether this is acceptable depends on the consequences of missed faults and the real-time requirement.

Before deciding, obtain:
- The cost and severity of false negatives and false positives.
- Per-fault recall, especially for rare or dangerous faults.
- Precision, F1-score and confusion matrices.
- Test-set size, class balance and confidence intervals.
- End-to-end latency, including preprocessing and PCA projection.
- Memory and compute requirements on the target hardware.
- Whether the 90% recall meets a predefined safety requirement.

For safety-critical monitoring, the recall reduction should not be accepted solely because 96% of variance is retained.

## Problem 43: Gradient Calculation

\[
f(x,y)=3x^2+2xy+4y^2.
\]

\[
\frac{\partial f}{\partial x}=6x+2y,\qquad
\frac{\partial f}{\partial y}=2x+8y.
\]

Thus

\[
\nabla f=\begin{bmatrix}6x+2y\\2x+8y\end{bmatrix},
\qquad
\nabla f(1,2)=\begin{bmatrix}10\\18\end{bmatrix}.
\]

For \(d=[1,1]^T/\sqrt2\), the directional derivative is

\[
\nabla f(1,2)^Td=\frac{28}{\sqrt2}=\mathbf{14\sqrt2}\approx19.799.
\]

## Problem 44: Jacobian Calculation

For

\[
f(x,y)=\begin{bmatrix}x^2+y^2\\xy\\x-y\end{bmatrix},
\]

the Jacobian is

\[
J(x,y)=
\begin{bmatrix}
2x&2y\\
y&x\\
1&-1
\end{bmatrix}.
\]

At \((2,1)\),

\[
J(2,1)=
\begin{bmatrix}
4&2\\
1&2\\
1&-1
\end{bmatrix}.
\]

Each row corresponds to one output quantity; each column corresponds to sensitivity to one input variable (for example, one robot joint). Entry \(J_{ij}\) is the rate of change of output \(i\) with respect to input \(j\).

## Problem 45: Hessian and Classification

\[
f(x,y)=2x^2+4xy+5y^2.
\]

Gradient:

\[
\nabla f=\begin{bmatrix}4x+4y\\4x+10y\end{bmatrix}.
\]

Hessian:

\[
H=\begin{bmatrix}4&4\\4&10\end{bmatrix},\qquad
\det(H)=40-16=\mathbf{24}.
\]

The eigenvalues are \(2\) and \(12\), both positive. Therefore \(H\) is **positive definite**, and the function is strictly convex. Its curvature is positive in every nonzero direction, so its stationary point is a strict global minimum.

## Problem 46: Least-Squares Gradient

Given \(J(x)=\frac12\|Ax-b\|_2^2\),

\[
\nabla J(x)=A^T(Ax-b),\qquad
H=A^TA.
\]

For the supplied \(A\) and \(b\),

\[
A^TA=\begin{bmatrix}3&3\\3&5\end{bmatrix},\qquad
A^Tb=\begin{bmatrix}5\\6\end{bmatrix}.
\]

The normal equations are

\[
\begin{bmatrix}3&3\\3&5\end{bmatrix}
\begin{bmatrix}x_1\\x_2\end{bmatrix}
=\begin{bmatrix}5\\6\end{bmatrix}.
\]

Solving gives

\[
\hat x=\begin{bmatrix}7/6\\1/2\end{bmatrix}.
\]

At this solution \(A^T(A\hat x-b)=0\), so the gradient is zero. The Hessian \(A^TA\) is positive definite, hence this is the unique least-squares minimiser.

## Problem 47: Two-Link Robot Jacobian

Given \(L_1=0.5\) m, \(L_2=0.3\) m, \(\theta_1=30^\circ\), \(\theta_2=60^\circ\):

\[
x=0.5\cos30^\circ+0.3\cos90^\circ
\approx\mathbf{0.4330\ m},
\]

\[
y=0.5\sin30^\circ+0.3\sin90^\circ
=\mathbf{0.5500\ m}.
\]

The Jacobian is

\[
J=
\begin{bmatrix}
-0.55&-0.30\\
0.4330&0
\end{bmatrix}.
\]

For \(\dot q=[0.2,0.4]^T\) rad/s,

\[
\dot p=J\dot q
=\begin{bmatrix}-0.23\\0.08660\end{bmatrix}\text{ m/s}.
\]

A forward finite-difference check uses
\([f(q+\epsilon\dot q)-f(q)]/\epsilon\). For \(\epsilon=10^{-3}\), it gives approximately \([-0.23000865,\ 0.08654354]^T\) m/s; for \(\epsilon=10^{-5}\), approximately \([-0.23000009,\ 0.08660195]^T\) m/s. These approach the analytical result \([-0.23,\ 0.08660254]^T\) m/s. Reducing the step improves truncation error here, but an excessively small step can eventually increase round-off error.

## Problem 48: Trajectory Optimisation

For four points,

\[
D=\begin{bmatrix}
-1&1&0&0\\
0&-1&1&0\\
0&0&-1&1
\end{bmatrix},
\]

\[
L=D^TD=
\begin{bmatrix}
1&-1&0&0\\
-1&2&-1&0\\
0&-1&2&-1\\
0&0&-1&1
\end{bmatrix}.
\]

Using the objective defined in Case Study 13,

\[
J(X)=\frac12\|X-X_{\rm ref}\|^2+
\frac{\lambda}{2}X^TLX,
\qquad
\nabla J(X)=X-X_{\rm ref}+\lambda LX.
\]

Here \(X_{\rm ref}=[0,1,2,4]^T\), \(X=0\), and \(\lambda=2\).

- Since \(X=0\), \(LX=0\).
- Cost: \(J(0)=\frac12(0^2+1^2+2^2+4^2)=\mathbf{10.5}\).
- Gradient: \(\nabla J(0)=[0,-1,-2,-4]^T\).
- With \(\alpha=0.1\),

\[
X_{\rm new}=X-\alpha\nabla J(X)
=\boxed{\begin{bmatrix}0\\0.1\\0.2\\0.4\end{bmatrix}}.
\]

This is one gradient-descent step toward the reference trajectory.

# Conceptual Q&A: Linear Algebra

## Q1. Why does the unit circle matter in robotics?

Robots rotate wheels and joints through angles, and the angle determines the resulting direction. For a point at distance $r$ from the origin at angle $\theta$:

$$x=r\cos\theta,\qquad y=r\sin\theta$$

This converts an angle and a distance into Cartesian coordinates. On the unit circle ($r=1$), $(\cos\theta,\sin\theta)$ is a unit direction vector, which is the foundation of rotation matrices, heading vectors, and forward kinematics.

## Q2. What is a determinant?

A single number computed from a **square** matrix that summarizes how the matrix scales space and whether it is invertible. For a $2\times2$ matrix: $\det\begin{bmatrix}a&b\\c&d\end{bmatrix}=ad-bc$.

## Q3. What is the difference between singular and non-singular matrices?

| | Non-singular | Singular |
|---|---|---|
| Determinant | $\neq0$ | $=0$ |
| Rank | Full | Rank-deficient |
| Inverse | Exists | Does not exist |
| $Ax=b$ | Unique solution | No solution or infinitely many |
| Columns | Linearly independent | Linearly dependent |

## Q4. When does a matrix inverse exist?

Only when the matrix is **square** and **non-singular**: $\det A\neq0$, equivalently full rank, linearly independent columns, and no zero eigenvalue.

## Q5. What does matrix rank represent?

The number of **linearly independent rows (or columns)**, i.e. the dimension of the space the matrix can actually reach (its column space). It measures how much independent information the matrix carries.

## Q6. What is the geometric meaning of a determinant?

$|\det A|$ is the factor by which the matrix scales **area** (2D) or **volume** (3D). The sign tells whether orientation is preserved (positive) or flipped/reflected (negative). If $\det=0$, space is squashed into a lower dimension (a plane collapses to a line), which is why information is lost and no inverse exists.

## Q7. Why does a rotation matrix have determinant 1?

$$\det\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}=\cos^2\theta+\sin^2\theta=1$$

Geometrically, rotation preserves lengths and areas (so $|\det|=1$) and does not mirror the space (so the sign is $+$). Reflections have $\det=-1$.

## Q8. What is Gaussian elimination?

A systematic method to solve $Ax=b$ by applying row operations (swap, scale, add a multiple of one row to another) to reduce the augmented matrix to upper-triangular (row echelon) form, then finding the unknowns by **back-substitution**. It also reveals rank and whether the system is consistent.

## Q9. What is the purpose of LU decomposition?

It factors $A=LU$ (often $PA=LU$ with row pivoting), where $L$ is lower-triangular and $U$ is upper-triangular. The expensive factorization is done **once**; then each new right-hand side $b$ is solved cheaply with forward and back substitution. It is also used to compute determinants and is the basis of efficient solvers.

## Q10. Why use `np.linalg.solve()` instead of computing an inverse?

- **Faster:** it solves directly via LU, avoiding the extra work of forming $A^{-1}$.
- **More accurate:** computing an explicit inverse amplifies rounding errors, especially for ill-conditioned matrices.
- **Better numerically:** `solve` returns a solution with a smaller residual.

So `x = np.linalg.solve(A, b)` is preferred over `x = np.linalg.inv(A) @ b`.

## Q11. How does matrix rank relate to feature redundancy in machine learning?

If the data matrix has rank lower than its number of features, some features are **linear combinations of others** (redundant, i.e. multicollinear). Rank counts the truly independent features. Redundancy makes $X^TX$ singular, causing unstable regression coefficients, which motivates dimensionality reduction (PCA) or regularization.

## Q12. What is the difference between eigenvalues and singular values?

| Eigenvalues | Singular values |
|---|---|
| Defined only for **square** matrices | Defined for **any** matrix |
| $Av=\lambda v$ | $\sigma_i=\sqrt{\lambda_i(A^TA)}$ |
| Can be negative or complex | Always real and $\ge0$ |
| Describe invariant directions | Describe stretching along orthogonal input/output directions |

For symmetric positive semi-definite matrices they coincide.

## Q13. Why does PCA use eigenvectors?

The eigenvectors of the data **covariance matrix** are orthogonal directions of maximum variance. Each eigenvalue gives the variance along its eigenvector. Sorting by eigenvalue gives the principal components, so keeping the top few preserves most of the variance while reducing dimensions.

## Q14. What is the relationship between eigenvalues and discrete-time system stability?

For $x_{k+1}=Ax_k$, each eigenvalue gives a mode that evolves as $\lambda^k$.

- All $|\lambda|<1$: every mode decays → **asymptotically stable**.
- Any $|\lambda|>1$: that mode grows → **unstable**.
- $|\lambda|=1$: marginal (neither grows nor decays).

In other words, stable eigenvalues lie **inside the unit circle**.

## Q15. What does SVD help us understand about a matrix?

$A=U\Sigma V^T$ reveals:
- **Rank** (number of nonzero singular values).
- **Strength of each direction** (large vs. small singular values).
- **Condition number** ($\sigma_{max}/\sigma_{min}$), which shows how sensitive solutions are.
- **Orthonormal bases** for the column space, row space and null space.
- **Best low-rank approximation**, used in compression, PCA and pseudoinverses.

## Q16. Why does `null_space(A)` return two basis vectors?

Because the matrix's **nullity is 2**. By rank–nullity, $\text{nullity}=n-\text{rank}$, where $n$ is the number of columns. If, for example, $A$ has 4 columns and rank 2, then there are 2 independent directions $x$ with $Ax=0$, and the function returns one basis vector for each. (The specific matrix isn't included in the files, but the number of returned vectors always equals the nullity.)

## Q17. Why can the numerical basis from SciPy differ from the manual basis?

A null space is a **subspace**, not a unique set of vectors. Any set of independent vectors spanning it is a valid basis, so different bases (scaled, sign-flipped, or mixed combinations) can describe the same space. SciPy returns an **orthonormal** basis (computed via SVD), whereas hand calculation usually gives simple integer vectors. They are equivalent if each manual vector lies in the span of the SciPy basis (check by verifying $A v\approx0$).

## Q18. Why is `np.allclose()` better than exact floating-point equality?

Floating-point numbers have finite precision, so rounding errors make results like $0.1+0.2$ differ from $0.3$ by about $10^{-17}$. `==` would report these as unequal. `np.allclose(a, b)` checks equality within a small tolerance, which is the meaningful test in numerical work.

## Q19. What happens if a matrix is nearly rank deficient?

It has a very small singular value, so it is **ill-conditioned**:
- The condition number becomes huge.
- Small noise in data or rounding causes huge changes in the solution.
- Inverses and solutions are unreliable, and the numerically computed rank depends on the tolerance chosen.
- In robotics, this happens near singular configurations, producing very large joint velocities.

Remedies: pseudoinverse with a truncated SVD, damped least squares or regularization.

## Q20. Why might the null space be useful for obstacle avoidance?

For a redundant robot, null-space joint motions produce **no change in end-effector velocity**. The robot can therefore add a null-space term, $\dot q=J^+\dot x+(I-J^+J)\,\dot q_0$, where $\dot q_0$ moves the elbow or links away from obstacles. The main task (the end-effector path) is unaffected while the body avoids collisions. The same trick works for joint limits and singularity avoidance.

## Q21. Four joint variables, three independent velocity constraints, Jacobian rank 3

1. **Nullity:** $\text{nullity}=n-\text{rank}=4-3=\mathbf{1}$.
2. **Independent null-space directions:** **one**. The null space is a line, and every null-space motion is a multiple of one vector.
3. **What the robot can use it for:** secondary objectives that don't disturb the task, such as
   - avoiding obstacles,
   - staying away from joint limits,
   - avoiding singular configurations,
   - minimizing energy or keeping a preferred posture.
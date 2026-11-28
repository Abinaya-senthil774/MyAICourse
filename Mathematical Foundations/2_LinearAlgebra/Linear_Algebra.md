# Linear Algebra in Robotics and AI

Linear algebra is used in:
- Robot kinematics and dynamics.
- Computer vision and 3D reconstruction.
- Neural networks and deep learning.
- Machine-learning feature representations.
- Reinforcement learning.
- Autonomous navigation.
- Optimization algorithms.
- Simulation and physics engines.

Each joint has an angle. The robot needs to calculate the position of its end-effector based on those six angles.

How can we represent all six joint angles together? How can we calculate the resulting position? How can we transform coordinates from one reference frame to another?

Linear Algebra is particularly important in the fields of Robotics and AI. Starting off from the term that is vectors that will be commonly used in the chapter linear algebra, vector is a component that describes both magnitude and direction.

Mass, temperature, time energy, distance and speed comes under the scalar quantity because these components does not describe the direction, one cannot say that the mass of the object is pointing in the left direction of the graph. 

However components like displacement, velocity, acceleration, force, and torque can be termed as vector quantity that decribes and required both direction and magnitude. 

Representation of vector can be split into the x, y ,and z components. The magnitude of the vectors can be obtained by identifying the length of the vector using the typical distance formula, the direction can ve obtained by the atan2 formula. 

Operation like the dot product, is an operation between two vectors that produces a scalar, it is also called as the scalar product. It is used in robotic applications like 
1) Calculating the projection of one vector onto another
2) Measuring alignment between directions
3) Calculating mechanical work
4) Robot orientation calculations
5) Similarity measurments in machine learning

Cross product is the operation vector multiplication of two vectors, torque is to be calculated using the cross multiplication of applied force and position vector from the rotation axis to the force application joint. 

Now that the operations are covered, it is essential to move in to the extension of vectors, starting from the unit vectors, A unit vector is a vector whose magnitude is exactly 1.
Suppose a mobile robot needs to move towards a target.

The target direction can be represented by a vector. Normalizing that vector gives us the direction independently of the distance to the target.
We can then multiply the unit vector by the desired speed.
For example:
\[
\vec v=5\hat A
\]
This produces a velocity vector with magnitude 5 in the target direction.

Basis vectors, In a standard Cartesian coordinate system, we use three basic unit vectors They represent:
- \(\hat i\): X direction.
- \(\hat j\): Y direction.
- \(\hat k\): Z direction., Any 3D vector can be expressed as a combination of these basis vectors.

For example:
\[
\vec A=
\begin{bmatrix}
3\\4\\5
\end{bmatrix}
\]
Can also be written as:
\[
\boxed{\vec A=3\hat i+4\hat j+5\hat k}
\]
This is called a basis representation.
A robot's position, velocity and force can all be represented using components along coordinate axes.

Moving on, to understand the overlapping of vectors that is typically used in dimensionality reduction, signal processing, geometric calculations and computer vision, Projectile is calculated
A projection tells us how much of one vector lies in the direction of another.

The scalar projection of A onto B is:
\[
\boxed{\operatorname{comp}_{B}(A)=
\frac{\vec A\cdot\vec B}{|\vec B|}}
\]

The vector projection is:
\[
\boxed{
\operatorname{proj}_{B}(A)=
\frac{\vec A\cdot\vec B}{|\vec B|^2}\vec B
}
\]

Example
Suppose:
\[
\vec A=
\begin{bmatrix}
4\\3
\end{bmatrix}
\]

\[
\vec B=
\begin{bmatrix}
1\\0
\end{bmatrix}
\]

Then:
\[
\vec A\cdot\vec B=(4)(1)+(3)(0)=4
\]

Since:
\[
|\vec B|^2=1
\]

The projection is:
\[
\operatorname{proj}_{B}(A)=
4\begin{bmatrix}1\\0\end{bmatrix}
\]

\[
\boxed{
\begin{bmatrix}
4\\0
\end{bmatrix}
}
\]

This means that the component of A along the X direction is 4.

This is where the next topic is introduced, linear dependance and independance,
magine a robot that has multiple sensors measuring exactly the same information.

Having duplicate information may not improve our understanding of the environment.

Similarly, in machine learning, highly redundant features can cause problems in some models.

Linear independence helps us understand:
- Whether vectors provide unique directions.
- Whether a set spans a space.
- Whether a system of equations has unique solutions.
- Whether a matrix is invertible.
- Whether a model has redundant features.

A set of vectors is linearly independent if none of the vectors can be expressed as a linear combination of the others.

For vectors \(v_1,v_2,\ldots,v_n\):
\[
c_1v_1+c_2v_2+\cdots+c_nv_n=0
\]

The vectors are linearly independent if the only solution is:
\[
c_1=c_2=\cdots=c_n=0
\]

Vectors stacked together form the matrix, matrices are of different types, 
1. Row matrix
\[
A=\begin{bmatrix}1&2&3\end{bmatrix}
\]

One row.

2. Column matrix
\[
B=\begin{bmatrix}1\\2\\3\end{bmatrix}
\]

One column.



3. Square matrix
\[
C=\begin{bmatrix}1&2\\3&4\end{bmatrix}
\]

Equal rows and columns.

4. Zero matrix
\[
D=\begin{bmatrix}0&0\\0&0\end{bmatrix}
\]

Every element is zero.



5. Identity matrix
\[
I=\begin{bmatrix}1&0\\0&1\end{bmatrix}
\]

Ones on the main diagonal.

6. Diagonal matrix
\[
E=\begin{bmatrix}2&0\\0&5\end{bmatrix}
\]

Nonzero values only on the main diagonal.

One of the main operation of matrices is calculating the transpose of matrix that obtained by exchanging its rows and columns.
used in common least-squares expression contains:
\[
X^TX
\]

Determinants
A determinant is a single numerical value calculated from a square matrix.

It is represented as:
\[
\det(A)
\]

or:
\[
|A|
\]

Why do we need determinants?

They help us understand:
- Whether a matrix has an inverse.
- Whether a system of linear equations has a unique solution.
- Whether a transformation collapses space into a lower dimension.
- How area and volume change under a transformation.
A determinant tells us how a square matrix transformation scales area or volume.

Consider a square with an area of 1 square unit.

If a transformation matrix has:
\[
\det(A)=2
\]

Then the transformed area is multiplied by 2.

If:
\[
\det(A)=5
\]

The area is multiplied by 5.

If:
\[
\det(A)=-2
\]

The area is multiplied by 2, but the orientation is reversed.

If:
\[
\det(A)=0
\]

The transformation collapses the area into a lower-dimensional shape.

Imagine a robot manipulator reaching a particular configuration where its movement becomes constrained.

The relationship between joint velocities and end-effector velocities is represented by a Jacobian matrix.

At certain configurations, the Jacobian may lose rank.

These configurations are called robotic singularities.

At a singularity, the robot may lose the ability to move instantaneously in certain directions, or may require very large joint velocities to achieve a desired end-effector velocity.
Non-singular matrix
A square matrix is non-singular if:
\[
\boxed{\det(A)\ne0}
\]

Properties:
- It has an inverse.
- Its rows and columns are linearly independent.
- Its rank is full.
- A corresponding square system has a unique solution for every right-hand-side vector.
Example:
\[
A=
\begin{bmatrix}
2&3\\
1&4
\end{bmatrix}
\]

\[
\det(A)=2(4)-3(1)=5
\]

Since the determinant is not zero, it is non-singular.
Singular matrix
A matrix is singular if:
\[
\boxed{\det(A)=0}
\]

Properties:
- It does not have an ordinary inverse.
- Its rows or columns are linearly dependent.
- Its rank is less than its number of rows and columns.
- A corresponding linear system may have no solution or infinitely many solutions.
Example:
\[
B=
\begin{bmatrix}
2&4\\
1&2
\end{bmatrix}
\]

\[
\det(B)=0
\]

This matrix is singular.

Although inverse matrices help us understand how linear systems work, numerical algorithms generally use more efficient approaches to solve them.

One important method is Gaussian elimination.

It transforms a system of equations into a simpler form using elementary row operations.

These operations are:
1. Exchange two rows.
2. Multiply a row by a nonzero constant.
3. Add a multiple of one row to another row.
It is useful for:
- Solving systems of equations.
- Engineering simulations.
- Structural analysis.
- Circuit analysis.
- Numerical optimization.
- Robotics calculations.

Imagine a robot moving in a 2D environment. Its position is represented by a vector. A mathematical transformation changes that vector.

Usually, the transformation changes both its magnitude and direction.

But are there special directions in which the vector does not change direction, even after the transformation?

Yes. These special directions are described by eigenvectors.
Before studying eigenvalues, we need to understand vector spaces.

A vector space is a collection of vectors where we can perform vector addition and scalar multiplication while satisfying certain mathematical rules.
What makes something a vector space?
A vector space must satisfy several properties.

For vectors A, B and C, and scalars a and b:
Property	Meaning
Closure under addition	A + B remains in the space
Closure under scalar multiplication	aA remains in the space
Commutativity	A + B = B + A
Associativity	(A + B) + C = A + (B + C)
Zero vector	A + 0 = A
Additive inverse	A + (−A) = 0
Distributivity	a(A + B) = aA + aB

A robot's position in a 3D environment can be represented as:
\[
P=
\begin{bmatrix}
x\\y\\z
\end{bmatrix}
\in\mathbb R^3
\]

Its velocity can also be represented as a 3D vector:
\[
V=
\begin{bmatrix}
v_x\\v_y\\v_z
\end{bmatrix}
\]

These vectors belong to a three-dimensional vector space.

However, not every mathematical quantity used in robotics is a position vector. For example, a robot configuration may have joint angles with restrictions. Such configurations can belong to a constrained space rather than the entire \(\mathbb R^n\).

Orthogonal vectors
Two vectors are orthogonal if they are perpendicular.

Mathematically:
\[
\boxed{A\cdot B=0}
\]

Example:
\[
A=
\begin{bmatrix}
1\\0
\end{bmatrix}
,\quad
B=
\begin{bmatrix}
0\\1
\end{bmatrix}
\]

Their dot product:
\[
A\cdot B=(1)(0)+(0)(1)=0
\]

Therefore, they are orthogonal.
wo or more vectors are orthonormal when:
1. They are mutually orthogonal.
2. Each vector has magnitude 1.
For example:
\[
e_1=
\begin{bmatrix}
1\\0
\end{bmatrix}
,\quad
e_2=
\begin{bmatrix}
0\\1
\end{bmatrix}
\]

They are orthogonal and each has magnitude 1.

Therefore, they are orthonormal.
3.3 Why is orthonormality useful?
Orthonormal bases simplify many mathematical operations.

Applications include:
- Coordinate transformations.
- Rotation matrices.
- PCA.
- Signal processing.
- Computer vision.
- Numerical optimization.
A rotation matrix has orthonormal columns and satisfies:
\[
\boxed{R^TR=I}
\]

For a proper 2D or 3D rotation:
\[
\det(R)=1
\]

This explains why rotation matrices preserve vector lengths and angles.

Suppose a matrix transforms a vector.

Most vectors change direction and magnitude after transformation.

However, certain special vectors maintain their direction. They may become longer, shorter or reverse direction.

These special vectors are called eigenvectors.

The factor by which they are scaled is called the eigenvalue.
4.1 Mathematical definition
For a square matrix A:
\[
\boxed{Av=\lambda v}
\]

Where:
- A = transformation matrix.
- v = eigenvector.
- \(\lambda\) = eigenvalue.
The equation means that multiplying the matrix by an eigenvector is equivalent to multiplying that vector by a scalar.
Important properties of eigenvalues
For a square matrix, the following relationships are useful.
Property 1: Sum of eigenvalues
The sum of the eigenvalues, counting multiplicity, equals the trace of the matrix.

Trace means the sum of the main diagonal elements.
\[
\boxed{\sum\lambda_i=\operatorname{tr}(A)}
\]

For our example:
\[
4+3=7
\]

And:
\[
5+2=7
\]

Property 2: Product of eigenvalues
The product of eigenvalues, counting multiplicity, equals the determinant.
\[
\boxed{\prod\lambda_i=\det(A)}
\]

For our example:
\[
5\times2=10
\]

And:
\[
\det(A)=4(3)-1(2)=10
\]

Property 3: Eigenvalues of a triangular matrix
For an upper or lower triangular matrix, its eigenvalues are the diagonal elements, counting multiplicity.

Example:
\[
A=
\begin{bmatrix}
2&3\\
0&5
\end{bmatrix}
\]

Its eigenvalues are:
\[
2,\quad5
\]

Property 4: Zero eigenvalue
If a matrix has an eigenvalue of zero, its determinant is zero.

Therefore, it is singular.
Property 5: Symmetric matrices
A real symmetric matrix has real eigenvalues and can be diagonalized using an orthonormal basis of eigenvectors.

This property is particularly important in PCA.

Diagonalization
Diagonalization is the process of representing a matrix in a simpler diagonal form using a suitable change of basis.

If a square matrix has enough linearly independent eigenvectors, we can write:
\[
\boxed{A=PDP^{-1}}
\]

Where:
- A = original matrix.
- P = matrix whose columns are eigenvectors.
- D = diagonal matrix containing corresponding eigenvalues.
- \(P^{-1}\) = inverse of P.
Using our earlier example:
\[
A=
\begin{bmatrix}
4&1\\
2&3
\end{bmatrix}
\]

Eigenvectors:
\[
v_1=
\begin{bmatrix}
1\\1
\end{bmatrix}
,\quad
v_2=
\begin{bmatrix}
1\\-2
\end{bmatrix}
\]

Construct P:
\[
P=
\begin{bmatrix}
1&1\\
1&-2
\end{bmatrix}
\]

Construct D:
\[
D=
\begin{bmatrix}
5&0\\
0&2
\end{bmatrix}
\]

Then:
\[
\boxed{A=PDP^{-1}}
\]

The inverse is:
\[
P^{-1}=
\begin{bmatrix}
2/3&1/3\\
1/3&-1/3
\end{bmatrix}
\]

Diagonalization is useful because powers of a matrix become easier to calculate.
\[
A^n=PD^nP^{-1}
\]

Since D is diagonal:
\[
D^n=
\begin{bmatrix}
5^n&0\\
0&2^n
\end{bmatrix}
\]

Imagine you have a dataset containing thousands of features.

Some features may contain similar information.

SVD can help identify directions that capture the most important structure in the data.

Applications:
- Dimensionality reduction.
- Image compression.
- Noise reduction.
- Recommendation systems.
- Latent semantic analysis.
- Numerical solutions to least-squares problems.
- PCA.
Robotics applications
SVD is also useful in:
- Robot calibration.
- Solving inverse kinematics using pseudoinverses.
- Estimating geometric transformations.
- Analysing ill-conditioned systems.
- Identifying poorly observable directions in estimation problems.

SVD stands for Singular Value Decomposition.

It is a way of decomposing any real matrix into three matrices:
\[
\boxed{A=U\Sigma V^T}
\]

Where:
- U = left singular vectors.
- \(\Sigma\) = diagonal matrix containing singular values.
- \(V^T\) = transpose of the right singular-vector matrix.
For an m × n matrix:
- U is m × m in the full SVD.
- \(\Sigma\) is m × n.
- V is n × n.
The singular values are non-negative.
hink of a matrix transformation as three operations:
1. Rotate or change the coordinate basis.
2. Stretch or compress along certain directions.
3. Rotate or change the basis again.
SVD separates these effects mathematically.

Suppose we have a dataset containing two features:
- Robot motor current.
- Robot motor temperature.
These features may be correlated.

If both features contain similar information, we may be able to represent the dataset using fewer dimensions.

PCA is a dimensionality-reduction technique that finds directions of maximum variance in the data.
Basic PCA process
1. Collect the dataset.
2. Center each feature by subtracting its mean.
3. Calculate the covariance matrix.
4. Calculate eigenvalues and eigenvectors of the covariance matrix.
5. Sort eigenvectors by descending eigenvalues.
6. Select the most important principal components.
7. Project the data onto the selected components.
The largest eigenvalue corresponds to the direction with the greatest variance.

The corresponding eigenvector represents that direction.
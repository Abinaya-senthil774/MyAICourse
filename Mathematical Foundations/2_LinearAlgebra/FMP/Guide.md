# 2D and 3D Robot Coordinate Transformation Simulator

## Objectives

A robot arm has multiple joints, each link has it's own coordinate frame. A point measured relative to one link must be expressed relative to one another to calculate the end effector's position. 

Suppose a mobile robot has:
- A global coordinate frame \(W\).
- A robot-body frame \(B\).
- A sensor frame \(S\).
The sensor measures an object at:
\[
\mathbf p_S=
\begin{bmatrix}
2\\1
\end{bmatrix}
\]

But the navigation system needs the object's position in the global frame.

The transformation chain is:
\[
\mathbf p_W=T_{WB}T_{BS}\mathbf p_S
\]

This is the fundamental idea behind coordinate transformations in robotics.
Why do we need this?
- A camera reports object coordinates relative to its optical frame.
- A LiDAR reports points relative to its sensor frame.
- A robot arm calculates positions relative to its base frame.
- A mobile robot navigates relative to a world or map frame.
The same mathematics connects all these systems.

3. Mathematical foundation: 2D rotation
Consider a point:
\[
\mathbf p=
\begin{bmatrix}
x\\y
\end{bmatrix}
\]

Rotate it anticlockwise by angle \(\theta\).

The rotation matrix is:
\[
R(\theta)=
\begin{bmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{bmatrix}
\]

The transformed point is:
\[
\mathbf p'=R(\theta)\mathbf p
\]

Verify the rotation matrix
A valid 2D rotation matrix must satisfy:

Orthogonality
\[
R^TR=I
\]

Determinant
\[
\det(R)=1
\]

Distance preservation
\[
\|R\mathbf p\|_2=\|\mathbf p\|_2
\]

These are not just mathematical properties. They become software tests later.

4. Mathematical foundation: translation
Suppose the point is translated by:
\[
\mathbf t=
\begin{bmatrix}
t_x\\t_y
\end{bmatrix}
\]

Then:
\[
\mathbf p'=\mathbf p+\mathbf t
\]

For example:
\[
\mathbf p=
\begin{bmatrix}
2\\1
\end{bmatrix},
\qquad
\mathbf t=
\begin{bmatrix}
3\\4
\end{bmatrix}
\]

\[
\mathbf p'=
\begin{bmatrix}
5\\5
\end{bmatrix}
\]

Rotation and translation together give:
\[
\boxed{\mathbf p'=R\mathbf p+\mathbf t}
\]

But there is a problem: this expression uses two separate operations.

We can represent both operations using a single matrix.

Homogeneous coordinates
Extend a 2D point by adding a third coordinate equal to 1:
\[
\mathbf p_h=
\begin{bmatrix}
x\\y\\1
\end{bmatrix}
\]

Now define the homogeneous transformation matrix:
\[
\boxed{
T=
\begin{bmatrix}
\cos\theta&-\sin\theta&t_x\\
\sin\theta&\cos\theta&t_y\\
0&0&1
\end{bmatrix}
}
\]

Then:
\[
\mathbf p'_h=T\mathbf p_h
\]

This single matrix performs rotation and translation.
Worked example 2: Robot sensor coordinate transformation
Given:
- Sensor point: \((2,1)\)
- Sensor orientation relative to robot: \(90^\circ\)
- Sensor position relative to robot: \((3,4)\)
The transformation is:
\[
T_{BS}=
\begin{bmatrix}
0&-1&3\\
1&0&4\\
0&0&1
\end{bmatrix}
\]

The sensor measures:
\[
\mathbf p_S=
\begin{bmatrix}
2\\1\\1
\end{bmatrix}
\]

Transform it:
\[
\mathbf p_B=T_{BS}\mathbf p_S
\]

\[
=
\begin{bmatrix}
0&-1&3\\
1&0&4\\
0&0&1
\end{bmatrix}
\begin{bmatrix}
2\\1\\1
\end{bmatrix}
=
\begin{bmatrix}
2\\6\\1
\end{bmatrix}
\]

Result
The sensor point has coordinates \((2,6)\) in the robot frame.

6. A critical concept: transformation order
Matrix multiplication is not commutative.
\[
AB\neq BA
\]

### Examples

A mobile robot has a LiDAR sensor mounted at a fixed position and orientation.

The LiDAR detects an obstacle at:
\[
\mathbf p_S=
\begin{bmatrix}
4\\2\\1
\end{bmatrix}
\]

Assume the sensor is positioned relative to the robot at:
\[
(x,y)=(0.5,0.2)
\]

and rotated by \(30^\circ\).

The robot itself is located in the world at:
\[
(x,y)=(5,3)
\]

with orientation \(45^\circ\).

The task is to calculate the obstacle position in the world frame.
Step 1: Sensor-to-robot transformation
\[
T_{BS}=
\begin{bmatrix}
\cos30^\circ&-\sin30^\circ&0.5\\
\sin30^\circ&\cos30^\circ&0.2\\
0&0&1
\end{bmatrix}
\]

Step 2: Robot-to-world transformation
\[
T_{WB}=
\begin{bmatrix}
\cos45^\circ&-\sin45^\circ&5\\
\sin45^\circ&\cos45^\circ&3\\
0&0&1
\end{bmatrix}
\]

Step 3: Compose the transformations
\[
T_{WS}=T_{WB}T_{BS}
\]

Step 4: Transform the obstacle
\[
\mathbf p_W=T_{WB}T_{BS}\mathbf p_S
\]

Your implementation must calculate the result and verify that applying the transformations separately produces the same result.

Research/engineering interpretation: This is a simplified version of sensor extrinsic calibration and coordinate conversion in a mobile robot. In a real robot, inaccurate sensor mounting parameters can shift the estimated obstacle location and affect navigation.

9. Case study 2: Two-link robotic arm








medium.com


Consider a planar robot arm with two links:
\[
L_1=2,\qquad L_2=1.5
\]

Joint angles:
\[
\theta_1=30^\circ,\qquad \theta_2=45^\circ
\]

The first transformation is:
\[
T_{01}=
\begin{bmatrix}
\cos\theta_1&-\sin\theta_1&L_1\cos\theta_1\\
\sin\theta_1&\cos\theta_1&L_1\sin\theta_1\\
0&0&1
\end{bmatrix}
\]

The second transformation is:
\[
T_{12}=
\begin{bmatrix}
\cos\theta_2&-\sin\theta_2&L_2\cos\theta_2\\
\sin\theta_2&\cos\theta_2&L_2\sin\theta_2\\
0&0&1
\end{bmatrix}
\]

The end-effector transformation is:
\[
T_{02}=T_{01}T_{12}
\]

The final position is the last column of \(T_{02}\):
\[
x=L_1\cos\theta_1+
L_2\cos(\theta_1+\theta_2)
\]

\[
y=L_1\sin\theta_1+
L_2\sin(\theta_1+\theta_2)
\]

Substituting:
\[
x=2\cos30^\circ+1.5\cos75^\circ
\]

\[
y=2\sin30^\circ+1.5\sin75^\circ
\]

You should obtain approximately:
\[
\boxed{x=2.319,\qquad y=2.449}
\]

### Problems

Problem 1 – Coordinate rotation

A robot detects a point at \((3,4)\). Rotate it anticlockwise by \(60^\circ\). Calculate its new coordinates and verify distance preservation.

Problem 2 – Translation and rotation

A camera detects a point at \((1,2)\). Its position relative to the robot is \((0.5,1)\), and its orientation is \(30^\circ\). Find the point in the robot frame.

Problem 3 – Transformation composition

Given:
\[
T_{AB}=
\begin{bmatrix}
1&0&2\\
0&1&3\\
0&0&1
\end{bmatrix}
\]

\[
T_{BC}=
\begin{bmatrix}
0&-1&1\\
1&0&2\\
0&0&1
\end{bmatrix}
\]

Calculate \(T_{AC}\). Then transform point \((1,1)\) from C to A.

Problem 4 – Inverse transformation

Given a homogeneous transformation \(T\), derive its inverse and verify:
\[
T^{-1}T=I
\]

Problem 5 – Robot arm

For a two-link arm with \(L_1=1.5\), \(L_2=1\), \(\theta_1=45^\circ\), and \(\theta_2=60^\circ\), calculate the end-effector position using both direct equations and matrix multiplication.

11. Code-writing challenges
Do not simply copy the earlier code. Write these functions independently.
Challenge	Required implementation
C1	rotation_2d(theta)
C2	translation_2d(tx, ty)
C3	transform_2d(tx, ty, theta)
C4	transform_point(T, point)
C5	compose(T_AB, T_BC)
C6	inverse_transform(T)
C7	transform_points(T, points) for a set of points
C8	forward_kinematics_2link(L1, L2, theta1, theta2)

Research-oriented code question: What happens to the accuracy of the calculated coordinates when you repeatedly multiply many transformation matrices? Design a test using a chain of 10, 50 and 100 transformations. Measure the orthogonality error of the resulting rotation matrix.
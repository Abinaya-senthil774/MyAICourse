## Problems
Problem 1 – Limit
Evaluate:
\[
\lim_{x\to3}\frac{x^2-9}{x-3}
\]

Explain why direct substitution is insufficient.
Problem 2 – One-sided limits
Given:
\[
f(x)=
\begin{cases}
2x+1,&x<1\\
x+3,&x>1
\end{cases}
\]

Calculate the left-hand and right-hand limits at \(x=1\). Does the two-sided limit exist?
Problem 3 – Continuity
Consider:
\[
f(x)=
\begin{cases}
x^2+1,&x\ne2\\
k,&x=2
\end{cases}
\]

Find the value of \(k\) that makes the function continuous at \(x=2\).
Problem 4 – First principles
Using the derivative definition, derive the derivative of:
\[
f(x)=3x^2
\]

Do not use the power rule.
Problem 5 – Robot position
A robot's position is:
\[
x(t)=t^3-2t^2+3t
\]

Find:
1. Position at \(t=2\).
2. Average velocity between \(t=1\) and \(t=2\).
3. Instantaneous velocity at \(t=2\).
4. Explain the difference between the two velocity values.
Problem 6 – Motor angular motion
A motor's angular position is:
\[
\theta(t)=2t^2+5t+1
\]

Find angular velocity and angular acceleration. Calculate both at \(t=3\).
Problem 7 – Numerical differentiation
For:
\[
f(x)=x^3
\]

calculate the numerical derivative at \(x=2\) using:
- Forward difference.
- Backward difference.
- Central difference.
Use \(h=0.01\) and compare with the exact derivative.
Problem 8 – AI loss function
A model has loss:
\[
J(w)=(w-4)^2
\]

Calculate the loss at \(w=2\), \(w=3\), \(w=4\) and \(w=5\).

Explain where the minimum occurs and how a derivative could help identify it.

Problem 1 – Robot trajectory
A robot moves along a straight line:
\[
x(t)=2t^4-3t^2+5t
\]

Find its velocity and acceleration. Calculate both at \(t=1\).
Problem 2 – Product rule
A robot's position is:
\[
x(t)=(2t+1)(t^2+3)
\]

Find its velocity and calculate it at \(t=2\).
Problem 3 – Chain rule
A robot's angular position is:
\[
\theta(t)=\sin(3t^2+2)
\]

Find angular velocity.
Problem 4 – Quotient rule
A robot's speed-related function is:
\[
f(t)=\frac{t^2+4}{2t+1}
\]

Find \(f'(t)\) and evaluate it at \(t=1\).
Problem 5 – Exponential model
A motor's response is modelled by:
\[
\omega(t)=20(1-e^{-0.5t})
\]

Find angular acceleration and calculate it at \(t=2\).
Problem 6 – AI loss
A model uses:
\[
J(w)=(5w-15)^2
\]

Find the derivative and evaluate it at \(w=2\).
Problem 7 – Combined differentiation
Given:
\[
f(x)=(x^2+1)e^{3x}
\]

Find \(f'(x)\). Identify where you used the product rule and chain rule.
Problem 8 – Research interpretation
A robot's position sensor records noisy measurements. You calculate velocity using central differences.

Explain:
- Why numerical differentiation amplifies noise.
- How step size affects the estimate.
- Why smoothing measurements may help.
- What information could be lost through smoothing.

Challenge 1: Write a function that evaluates:
\[
f(x)=3x^5-4x^3+7x-2
\]

and another function that calculates its analytical derivative.

Challenge 2: Implement the product rule for two arbitrary functions.

Challenge 3: Implement the quotient rule, including a check for division by zero.

Challenge 4: Implement a central-difference derivative calculator that accepts a function, an input value and a step size.

Challenge 5: Compare analytical and numerical derivatives for:
\[
f(x)=(x^2+2)\sin(3x)
\]

at 10 different points. Plot the absolute error against the input value.

Problem 1 – Two-variable energy function
A robot's simplified energy cost is:
\[
E(v,a)=3v^2+4a^2+2va+10
\]

Find:
1. \(\partial E/\partial v\)
2. \(\partial E/\partial a\)
3. Both derivatives at \(v=2,\ a=3\).
4. Interpret the results.
Problem 2 – Higher-order derivatives
Given:
\[
f(x,y)=2x^3+5x^2y+3xy^2
\]

Find:
1. \(f_x\)
2. \(f_y\)
3. \(f_{xx}\)
4. \(f_{yy}\)
5. \(f_{xy}\)
6. \(f_{yx}\)
Check whether the mixed derivatives are equal.
Problem 3 – Implicit differentiation
A robot is constrained by:
\[
x^2+4y^2=64
\]

Find:
1. \(dy/dx\).
2. The slope at \(x=4,\ y=\sqrt{3}\).
3. Explain the physical meaning of the slope.
Problem 4 – Robot trajectory constraint
A robot's end-effector follows:
\[
x^2+y^2=0.25
\]

At a particular instant:
\[
x=0.3,\quad y=0.4,\quad \dot{x}=0.15
\]

Calculate \(\dot y\).
Problem 5 – Multivariable AI loss
A model's loss is:
\[
J(w_1,w_2)=
(w_1+2w_2-6)^2
\]

Find:
1. \(\partial J/\partial w_1\)
2. \(\partial J/\partial w_2\)
3. Both derivatives at \(w_1=1,\ w_2=2\).
4. Explain what the two derivatives tell us about the parameters.
Problem 6 – Research interpretation
A numerical partial derivative is calculated using central differences. The estimated derivative changes significantly when the step size is reduced.

Discuss at least three possible causes and propose an experiment to identify the most likely cause.

Does the step size affect the jacoban accuracy?
For each step size, calculate:
\[
E_{\max}=
\max_{i,j}|J_{ij}^{analytic}-J_{ij}^{numeric}|
\]

import numpy as np
import matplotlib.pyplot as plt

x = np.array([2.0, 1.0])

J_true = analytical_jacobian(x)

step_sizes = [10.0**(-i) for i in range(1, 8)]
errors = []

for h in step_sizes:
    J_est = numerical_jacobian(F, x, h)
    error = np.max(np.abs(J_true - J_est))

    errors.append(error)

    print(f"h={h:.0e}, max error={error:.8e}")

plt.figure()
plt.loglog(step_sizes, errors, marker="o")
plt.xlabel("Step size h")
plt.ylabel("Maximum absolute Jacobian error")
plt.title("Numerical Jacobian accuracy")
plt.grid(True)
plt.show()

For this polynomial function, central differences may be extremely accurate over a useful range of step sizes.

However:
- Large \(h\) produces truncation error.
- Very small \(h\) can produce floating-point cancellation.
- No single step size is optimal for every function.
- Measurement noise can make numerical Jacobians unstable.

Problem 1 – Jacobian construction
Given:
\[
F(x,y)=
\begin{bmatrix}
3x^2+2y\\
xy+4y^2
\end{bmatrix}
\]

Find:
1. The Jacobian matrix.
2. Its dimensions.
3. Its value at \((x,y)=(1,2)\).
Problem 2 – Local approximation
Given:
\[
F(x,y)=
\begin{bmatrix}
x^2+y\\
2xy
\end{bmatrix}
\]

At:
\[
(x,y)=(2,1)
\]

Calculate the approximate output change when:
\[
\Delta x=0.05,\qquad\Delta y=0.1
\]

Then calculate the exact output change and compare the errors.
Problem 3 – Differential-drive robot
A robot has:
\[
v=2\text{ m/s},\quad
\omega=0.4\text{ rad/s},\quad
\theta=60^\circ
\]

Calculate:
1. The control-input Jacobian.
2. The robot's global velocity.
3. Explain why the Jacobian is \(3\times2\).
Problem 4 – Sensor transformation
A sensor point is transformed using:
\[
X=t_x+x_s\cos\theta-y_s\sin\theta
\]

\[
Y=t_y+x_s\sin\theta+y_s\cos\theta
\]

Find the Jacobian with respect to:
\[
[t_x,t_y,\theta,x_s,y_s]
\]

Explain why the orientation derivative depends on the sensor point coordinates.
Problem 5 – Uncertainty propagation
Given:
\[
J=
\begin{bmatrix}
1&2\\
3&1
\end{bmatrix}
\]

and:
\[
\Sigma_x=
\begin{bmatrix}
0.01&0\\
0&0.04
\end{bmatrix}
\]

Calculate:
\[
\Sigma_y=J\Sigma_xJ^T
\]

Interpret the diagonal and off-diagonal values.

Problem 1 – Construct the Hessian
Given:
\[
f(x,y)=4x^2+3xy+5y^2
\]

Calculate:
1. First-order partial derivatives.
2. Second-order partial derivatives.
3. Hessian matrix.
4. Eigenvalues.
5. Determine whether the Hessian is positive definite.
Problem 2 – Find and classify a stationary point
Given:
\[
f(x,y)=2x^2+y^2-8x+6y+10
\]

Find:
1. The gradient.
2. The stationary point.
3. The Hessian.
4. The determinant.
5. The classification.
6. The function value at the stationary point.
Problem 3 – Identify a saddle point
Given:
\[
f(x,y)=x^2-y^2+4x+2y
\]

Find the stationary point and use the Hessian to classify it.
Problem 4 – Robot optimization
A robot trajectory planner uses:
\[
J(a,b)=5a^2+3b^2+2ab-10a-12b
\]

Calculate:
1. The gradient.
2. The Hessian.
3. The stationary point.
4. The determinant.
5. Whether the stationary point is a minimum, maximum or saddle point.
Problem 5 – AI loss analysis
Consider:
\[
L(w_1,w_2)=
(w_1+2w_2-5)^2+3w_1^2
\]

Find:
1. The gradient.
2. The Hessian.
3. The determinant of the Hessian.
4. Whether it is positive definite.
5. Explain what this means for the curvature of the loss.
Problem 6 – Research interpretation
Suppose a numerical Hessian has the eigenvalues:
\[
\lambda_1=10.2,\qquad
\lambda_2=0.003
\]

Discuss:
- What the eigenvalues indicate.
- Why optimization may be difficult.
- How the small eigenvalue affects curvature.
- What experimental evidence you would collect before choosing an optimization method.

Problem 1 – Robot angular approximation
A robot's forward velocity is:
\[
v_x=3\cos\theta
\]

Its nominal orientation is \(45^\circ\), and the orientation changes by \(3^\circ\).

Calculate:
1. Exact velocity.
2. First-order approximation.
3. Second-order approximation.
4. Absolute error for both approximations.
Remember to convert degrees to radians before differentiation-based calculations.
Problem 2 – Manipulator-related nonlinear function
Consider:
\[
f(\theta)=\sin(\theta)+\cos(\theta)
\]

Construct the second-order Taylor approximation around:
\[
a=\frac{\pi}{4}
\]

Use it to estimate the function at:
\[
\theta=\frac{\pi}{4}+0.1
\]

Compare it against the exact result.
Problem 3 – AI model approximation
Consider:
\[
f(x)=e^{-x}
\]

Construct a third-order Maclaurin polynomial.

Estimate:
\[
f(0.4)
\]

Calculate the absolute and relative error.
Problem 4 – Multivariable approximation
Consider:
\[
f(x,y)=x^2+3xy+y^2
\]

At:
\[
(x_0,y_0)=(2,1)
\]

Use:
\[
\Delta\mathbf{x}=
\begin{bmatrix}
0.1\\0.2
\end{bmatrix}
\]

Calculate:
1. Function value at the expansion point.
2. Gradient.
3. Hessian.
4. First-order approximation.
5. Second-order approximation.
6. Exact function value at the new point.
Problem 5 – Research interpretation
A robot motion model has a first-order approximation error of 0.002 m/s for a 1-degree orientation change and 0.15 m/s for a 15-degree orientation change.

Explain:
1. Why the error increases.
2. Whether a single linear model is appropriate for the full orientation range.
3. How you would select a suitable approximation region.
4. What experiment would validate your decision.
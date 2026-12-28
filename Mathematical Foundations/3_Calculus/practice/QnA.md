1. How does the accuracy of a numerical Jacobian change when sensor noise increases?
2. Can the Jacobian identify which sensor measurement contributes most to output uncertainty?
3. How does the Jacobian change at different robot orientations?
4. Can a locally accurate Jacobian still produce a poor prediction over a long trajectory?

1. At which step size does the numerical Hessian have the lowest error?
2. Does a smaller step always improve accuracy?
3. Why are second derivatives often more sensitive to numerical errors than first derivatives?
4. What happens if the cost function contains measurement noise?
5. Would you trust a Hessian calculated near a discontinuity?
Question 1: If a Hessian is positive definite at one stationary point, does that mean the entire optimization landscape is convex?

No. It establishes local curvature around that point. Global convexity requires stronger conditions over the relevant domain.

Question 2: Why is a positive semidefinite Hessian insufficient to prove a strict minimum?

Because some directions can have zero second-order curvature. Higher-order terms may determine what happens along those directions.

Question 3: Why can two optimization algorithms behave differently even when they use the same cost function?

They may use different derivative information, step sizes, approximations, constraints and update rules. The geometry of the cost surface also affects convergence.
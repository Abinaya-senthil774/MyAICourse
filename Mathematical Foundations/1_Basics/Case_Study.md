# Case study - Basic Mathematics in Robotics 
# Case Study: Basic Mathematics in Robotics

Two worked case studies: choosing an operating point that minimizes cost, and comparing two robot motion profiles. Every question is answered with the working shown.

---

## Case study 1: Selecting an operating point for a robotic mechanism

**Scenario.** You are designing a robotic actuator. Experiments give a simplified operating-cost model

$$
J(x)=x^2-8x+20
$$

where $x$ is a controllable operating parameter. **Goal:** find the operating condition that minimizes the cost.

**Solution.**

$J$ is a quadratic with a positive leading coefficient, so its graph is an upward-opening parabola and the minimum is at the vertex.

*Method 1: complete the square.*

$$
J(x)=x^2-8x+16+4=(x-4)^2+4
$$

A squared term is never negative, so $J\ge4$, with equality when $x=4$.

*Method 2: calculus.*

$$
J'(x)=2x-8=0\;\Rightarrow\;x=4,\qquad J''(x)=2>0\;(\text{minimum})
$$

*Method 3: vertex formula.* $x^*=-\dfrac{b}{2a}=-\dfrac{-8}{2(1)}=4$.

$$
J(4)=16-32+20=4
$$

> **Answer:** the optimal operating parameter is $x=4$, giving the minimum cost $J=4$.

Reading the result: moving $x$ away from 4 in either direction increases cost, e.g. $J(3)=J(5)=5$. In practice $x$ must also stay inside the actuator's safe operating range (see Q5 in `QnA.md`); here $x=4$ would need to lie within that range.

---

## Case study 2: Comparing two robot motion profiles

**Scenario.** Two mobile robots travel along a straight 20 m path.

| Robot | Motion | Position |
|---|---|---|
| A | Constant velocity 2 m/s | $s_A(t)=2t$ |
| B | Starts from rest, accelerates at 0.4 m/s² | $s_B(t)=\tfrac12(0.4)t^2=0.2t^2$ |

Their velocities are $v_A(t)=2$ m/s and $v_B(t)=0.4t$ m/s.

**1. Which robot travels farther during the first 5 seconds?**

$$
s_A(5)=2(5)=10\ \text{m},\qquad s_B(5)=0.2(25)=5\ \text{m}
$$

> **Answer: Robot A** (10 m versus 5 m). B starts from rest, so it is slow early on.

**2. At what time do both robots reach the same position?**

Set $s_A=s_B$:

$$
2t=0.2t^2\;\Rightarrow\;0.2t(t-10)=0\;\Rightarrow\;t=0\ \text{or}\ t=10\ \text{s}
$$

$t=0$ is the shared start. At $t=10$ s: $s_A=20$ m and $s_B=0.2(100)=20$ m.

> **Answer: $t=10$ s**, at position 20 m. Both robots arrive at the end of the path at the same moment (B catches up with A exactly at the finish).

**3. Which robot has the higher velocity at 10 seconds?**

$$
v_A(10)=2\ \text{m/s},\qquad v_B(10)=0.4(10)=4\ \text{m/s}
$$

> **Answer: Robot B** (4 m/s, twice A's speed). B is slower at first but ends up faster.

**4. What happens if Robot B's acceleration is increased?**

With acceleration $a$: $s_B=\tfrac12at^2$. B meets A when $2t=\tfrac12at^2$, i.e. at $t=4/a$, and B reaches 20 m at $t=\sqrt{40/a}$ with speed $v=\sqrt{40a}$.

| $a$ (m/s²) | B meets A at (s) | B finishes 20 m at (s) | B's speed at finish (m/s) |
|---|---|---|---|
| 0.4 | 10.0 (at 20 m) | 10.00 | 4.00 |
| 0.8 | 5.0 (at 10 m) | 7.07 | 5.66 |
| 1.0 | 4.0 (at 8 m) | 6.32 | 6.32 |
| 2.0 | 2.0 (at 4 m) | 4.47 | 8.94 |

> **Answer:** B overtakes A earlier, finishes the path sooner (it beats A's 10 s whenever $a>0.4$ m/s²), and reaches a higher speed at the end. The cost is a larger inertial force on the robot and its load ($F=ma$) and a higher speed to brake from.

**5. Which motion profile is preferable for a robot carrying a fragile object?**

A fragile load is harmed by large **accelerations** and sudden changes in acceleration (jerk), not by speed itself.

- **Robot B** accelerates gently (0.4 m/s², about 0.04 g) and smoothly, but it finishes at 4 m/s and would have to brake hard to stop.
- **Robot A** has zero acceleration while cruising, but the model assumes it jumps from 0 to 2 m/s instantly, which implies an unrealistically large acceleration at the start (and again when stopping).

> **Answer:** neither is ideal on its own. B's gentle start is better than A's abrupt one, but the best choice is a **smooth, acceleration-limited profile**: ramp up gently (like B), cruise at constant velocity (like A), then ramp down gently. This is a trapezoidal or S-curve velocity profile, standard in robot motion planning.
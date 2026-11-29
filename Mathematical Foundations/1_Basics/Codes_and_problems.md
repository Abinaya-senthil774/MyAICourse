#Problems
**Contents**

- [1. Problems solved manually](#1-problems-solved-manually)
- [2. Python code](#2-python-code)

---

## 1. Problems solved manually

### Problem 1. Function evaluation

$f(x)=3x^2-4x+2$

| $x$ | Calculation | $f(x)$ |
|---|---|---|
| 0 | $3(0)-4(0)+2$ | **2** |
| 1 | $3(1)-4(1)+2=3-4+2$ | **1** |
| 2 | $3(4)-4(2)+2=12-8+2$ | **6** |
| −2 | $3(4)-4(-2)+2=12+8+2$ | **22** |

### Problem 2. Domain and range

$f(x)=x^2+4$

- **Domain:** any real number can be squared, so the domain is all real numbers, $(-\infty,\infty)$.
- **Range:** $x^2\ge0$, so $f(x)\ge4$. The range is $[4,\infty)$, with the minimum value 4 at $x=0$.

### Problem 3. Inverse function

$f(x)=5x-10$

Let $y=5x-10$ and solve for $x$: $x=\dfrac{y+10}{5}$. Swapping the variable names:

$$
\boxed{f^{-1}(x)=\frac{x+10}{5}=\frac x5+2}
$$

**Verification.**

$$
f\big(f^{-1}(x)\big)=5\cdot\frac{x+10}{5}-10=x+10-10=x\ ✓
$$

$$
f^{-1}\big(f(x)\big)=\frac{(5x-10)+10}{5}=x\ ✓
$$

### Problem 4. Composite functions

$f(x)=2x+3,\quad g(x)=x^2$

$$
f(g(x))=2x^2+3
$$

$$
g(f(x))=(2x+3)^2=4x^2+12x+9
$$

At $x=2$:

- $f(g(2))=2(4)+3=\mathbf{11}$ (check: $g(2)=4$, then $f(4)=11$)
- $g(f(2))=(7)^2=\mathbf{49}$ (check: $f(2)=7$, then $g(7)=49$)

The two results differ, so **order matters**: composition is not commutative.

### Problem 5. Quadratic optimization

$J(x)=3x^2-12x+18$

Vertex at $x=-\dfrac{b}{2a}=\dfrac{12}{6}=2$.

$$
J(2)=3(4)-12(2)+18=12-24+18=6
$$

(Check by completing the square: $3(x-2)^2+6$.)

> **Minimum value = 6, at $x=2$.**

### Problem 6. Trigonometric application

A 3 m link at 60° to the horizontal (base at the origin):

$$
x=3\cos60^\circ=3(0.5)=\mathbf{1.5\ m}
$$

$$
y=3\sin60^\circ=3\cdot\frac{\sqrt3}{2}\approx\mathbf{2.598\ m}
$$

### Problem 7. Multivariable function

$E(m,v)=\tfrac12mv^2$

- $m=15$ kg, $v=4$ m/s: $E=\tfrac12(15)(16)=\mathbf{120\ J}$.
- $v=8$ m/s (mass unchanged): $E=\tfrac12(15)(64)=\mathbf{480\ J}$.

Velocity doubled and energy became **four times** larger ($480/120=4$), because energy depends on $v^2$. Doubling a robot's speed therefore quadruples the energy it must dissipate when stopping.

### Problem 8. Coordinate geometry

$P=(2,3)$ to $Q=(8,11)$:

- Change in X: $\Delta x=8-2=\mathbf{6}$
- Change in Y: $\Delta y=11-3=\mathbf{8}$
- Straight-line displacement: $d=\sqrt{6^2+8^2}=\sqrt{100}=\mathbf{10}$ units

### Problem 9. Slope (average velocity)

The robot goes from 10 m to 50 m in 5 s:

$$
v_{avg}=\frac{\Delta s}{\Delta t}=\frac{50-10}{5}=\mathbf{8\ m/s}
$$

This is the slope of the position-time graph (see Q7).

### Problem 10. Intercepts

$y=3x-12$

- **Y-intercept** ($x=0$): $y=-12$, the point $(0,-12)$.
- **X-intercept** ($y=0$): $3x=12\Rightarrow x=4$, the point $(4,0)$.

The slope is 3.

### Problem 11. Optimization

$J(x)=x^2+6x+9$. Hint: factorize.

$$
J(x)=(x+3)^2
$$

A square is never negative, so the smallest value is 0, reached when $x+3=0$.

> **Minimum value = 0, at $x=-3$.**

### Problem 12. Robotics trajectory

$x(t)=2t,\quad y(t)=t^2$. At $t=3$ s:

$$
x(3)=6,\qquad y(3)=9\;\Rightarrow\;\boxed{(6,\,9)}
$$

Eliminating $t$ ($t=x/2$) gives the path $y=x^2/4$, a parabola.

### Problem 13. Angle conversion

$$
135^\circ\times\frac{\pi}{180^\circ}=\frac{3\pi}{4}\ \text{rad}\approx2.356\ \text{rad}
$$

### Problem 14. Trigonometry

Opposite = 6 cm, adjacent = 8 cm.

- Hypotenuse: $\sqrt{6^2+8^2}=\sqrt{100}=\mathbf{10\ cm}$
- $\sin\theta=\dfrac{6}{10}=\mathbf{0.6}$
- $\cos\theta=\dfrac{8}{10}=\mathbf{0.8}$
- $\tan\theta=\dfrac{6}{8}=\mathbf{0.75}$

(Check: $\sin^2\theta+\cos^2\theta=0.36+0.64=1$.) The angle is $\theta=\tan^{-1}(0.75)\approx36.87^\circ$.

### Problem 15. Single-link robot

Link length 10 cm at 60° (measured from the $+x$ axis, base at the origin):

$$
x=10\cos60^\circ=\mathbf{5\ cm},\qquad y=10\sin60^\circ=5\sqrt3\approx\mathbf{8.66\ cm}
$$

### Problem 16. Two-link robot

$L_1=5,\;L_2=4,\;\theta_1=0^\circ,\;\theta_2=90^\circ$, with $\theta_2$ measured relative to link 1 (standard convention). Forward kinematics:

$$
x=L_1\cos\theta_1+L_2\cos(\theta_1+\theta_2)=5(1)+4\cos90^\circ=5
$$

$$
y=L_1\sin\theta_1+L_2\sin(\theta_1+\theta_2)=5(0)+4\sin90^\circ=4
$$

> **End-effector position: $(5,\,4)$.** The first link lies along the $x$-axis, and the second points straight up from its tip. (Because $\theta_1=0$, the answer is the same even if $\theta_2$ were an absolute angle.)

---

## 2. Python code

All scripts need `numpy` and `matplotlib` (`pip install numpy matplotlib`). Each one was run and gives the outputs shown. The plotting scripts also save a PNG next to the script.

### 2.1 Function calculator

**File:** `function_calculator.py`. Reads $x$ from the user (re-asking if the input is not a number), then evaluates a linear function $f(x)=2x+3$, a quadratic $g(x)=x^2-4x+3$, an exponential $h(x)=2^x$ and a trigonometric function $p(x)=\sin x$. The user chooses whether $x$ is in radians or degrees for the sine.

```python
"""function_calculator.py: evaluate linear, quadratic, exponential and
trigonometric functions for a value of x supplied by the user."""
import math


def linear(x, m=2, c=3):                 # f(x) = 2x + 3
    return m * x + c


def quadratic(x, a=1, b=-4, c=3):        # g(x) = x^2 - 4x + 3
    return a * x**2 + b * x + c


def exponential(x, base=2):              # h(x) = 2^x
    try:
        return base ** x
    except OverflowError:
        return float("inf")


def trigonometric(angle_rad):            # p(x) = sin(x)
    return math.sin(angle_rad)


def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a valid number.")


def main():
    x = read_number("Enter a value for x: ")
    unit = ""
    while unit not in ("r", "d"):
        unit = input("Is x (used in sin) in radians or degrees? [r/d]: ").strip().lower()
    angle = math.radians(x) if unit == "d" else x

    print("\n--- Results ---")
    print(f"Linear       f(x) = 2x + 3      -> {linear(x):.4f}")
    print(f"Quadratic    g(x) = x^2 - 4x + 3 -> {quadratic(x):.4f}")
    print(f"Exponential  h(x) = 2^x          -> {exponential(x):.4f}")
    print(f"Trigonometric p(x) = sin(x)      -> {trigonometric(angle):.4f}")


if __name__ == "__main__":
    main()
```

**Sample run** (input `3`, radians):

```text
Enter a value for x: 3
Is x (used in sin) in radians or degrees? [r/d]: r

--- Results ---
Linear       f(x) = 2x + 3      -> 9.0000
Quadratic    g(x) = x^2 - 4x + 3 -> 0.0000
Exponential  h(x) = 2^x          -> 8.0000
Trigonometric p(x) = sin(x)      -> 0.1411
```

With input `90` in degrees, the sine result is `1.0000`. Typing text such as `abc` prints a message and asks again.

### 2.2 Function visualizer

**File:** `function_visualizer.py`. Draws the four functions on separate subplots (each with its own appropriate x-range and y-scale, so the fast-growing $2^x$ does not flatten the others). Every subplot has a title, axis labels, a legend, grid lines and clearly drawn x and y axes (black lines through the origin).

```python
"""function_visualizer.py: plot four functions in separate subplots."""
import numpy as np
import matplotlib.pyplot as plt

functions = [
    # (title, label, function, x-range)
    ("Linear function",       "f(x) = 2x + 3",    lambda x: 2 * x + 3,       (-5, 5)),
    ("Quadratic function",    "g(x) = x² - 4x + 3", lambda x: x**2 - 4 * x + 3, (-1, 5)),
    ("Exponential function",  "h(x) = 2^x",       lambda x: 2.0**x,          (-3, 5)),
    ("Trigonometric function", "p(x) = sin(x)",   np.sin,                    (-2 * np.pi, 2 * np.pi)),
]

fig, axes = plt.subplots(2, 2, figsize=(11, 8))
for ax, (title, label, f, (x0, x1)) in zip(axes.ravel(), functions):
    x = np.linspace(x0, x1, 400)
    ax.plot(x, f(x), linewidth=2, label=label)
    ax.axhline(0, color="black", linewidth=1)      # clearly visible x-axis
    ax.axvline(0, color="black", linewidth=1)      # clearly visible y-axis
    ax.set_title(title)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend()

fig.tight_layout()
fig.savefig("function_visualizer.png", dpi=150)
plt.show()
```

What to expect: a straight line with slope 2 and y-intercept 3; an upward parabola with roots at $x=1$ and $x=3$ and vertex $(2,-1)$; an exponential curve through $(0,1)$ that approaches the x-axis on the left; and a sine wave with amplitude 1.

### 2.3 Robotics application: motion model

**File:** `robot_motion_model.py`. For $s(t)=2t^2+3t$, the analytical velocity is the derivative:

$$
v(t)=\frac{ds}{dt}=4t+3
$$

The script generates time values from 0 to 10 s, computes position and velocity, plots both against time and prints the values at 5 s.

```python
"""robot_motion_model.py: position and velocity of a robot with s(t) = 2t^2 + 3t."""
import numpy as np
import matplotlib.pyplot as plt


def position(t):
    return 2 * t**2 + 3 * t


def velocity(t):          # analytical derivative: ds/dt = 4t + 3
    return 4 * t + 3


t = np.linspace(0, 10, 101)          # 1. time values, 0-10 s
s = position(t)                      # 2. position
v = velocity(t)                      # 3. analytical velocity

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 8), sharex=True)
ax1.plot(t, s, linewidth=2, label="s(t) = 2t² + 3t")          # 4. position plot
ax1.set_ylabel("Position (m)")
ax1.set_title("Robot position vs time")
ax2.plot(t, v, color="tab:red", linewidth=2, label="v(t) = 4t + 3")  # 5. velocity plot
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Velocity (m/s)")
ax2.set_title("Robot velocity vs time")
for ax in (ax1, ax2):
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend()
fig.tight_layout()
fig.savefig("robot_motion_model.png", dpi=150)

# 6. values at t = 5 s
print(f"At t = 5 s: position = {position(5):.1f} m, velocity = {velocity(5):.1f} m/s")
plt.show()
```

**Output:**

```text
At t = 5 s: position = 65.0 m, velocity = 23.0 m/s
```

Hand check: $s(5)=2(25)+15=65$ and $v(5)=4(5)+3=23$ ✓. The position plot is a parabola (velocity keeps increasing), and the velocity plot is a straight line with slope 4 m/s², the constant acceleration.

### 2.4 Python for coordinates, slope, intercepts and graphs

Question numbers such as Q6 refer to `QnA.md`. The course lists these skills under the task "calculate the distance between two points". The script below covers all of them; the table maps each skill to what the script does.

| # | Skill | How it is covered |
|---|---|---|
| 1 | Coordinate frames in robotics | Points are $(x,y)$ in a Cartesian frame; `distance()` uses $\sqrt{\Delta x^2+\Delta y^2}$. See Q6 and Q12 |
| 2 | Calculate and interpret slope | `slope()` = $\Delta y/\Delta x$; for a position-time graph it is velocity (Q7, Q8) |
| 3 | Intercepts and asymptotes | $y=3x-12$ has intercepts $(4,0)$ and $(0,-12)$; $f(x)=\frac1{x-2}+1$ has asymptotes $x=2$ and $y=1$ |
| 4 | Increasing, decreasing, constant | Sign of `np.diff(g)`: $g(x)=x^2-4x+3$ decreases for $x<2$ and increases for $x>2$ |
| 5 | Maximum and minimum points | `g.min()` / `g.argmin()` finds the minimum $-1$ at $x=2$ |
| 6 | Selecting graph types | Line plots for functions of time, histograms for noise (Q11), contours and surfaces for two-variable costs (Q10) |
| 7 | 3D surfaces and contour plots | Surface and contour of $J(a,b)=a^2+2b^2$ |
| 8 | NumPy and Matplotlib for robot movement | `linspace`, vectorized math and subplots here and in sections 2.3 and 2.5 |

**File:** `graph_concepts_demo.py`

```python
"""graph_concepts_demo.py: distance, slope, intercepts, asymptotes,
monotonicity, extrema and 3D / contour plots with NumPy and Matplotlib."""
import numpy as np
import matplotlib.pyplot as plt


def distance(p, q):
    return float(np.hypot(q[0] - p[0], q[1] - p[1]))


def slope(p, q):
    return (q[1] - p[1]) / (q[0] - p[0])


P, Q = (2, 3), (8, 11)
print("Distance P->Q      :", distance(P, Q))                  # 10.0
print("Slope of line PQ   :", round(slope(P, Q), 4))           # 1.3333

# Intercepts of y = 3x - 12
m, c = 3, -12
print(f"y = {m}x {c:+d}: y-intercept = {c}, x-intercept = {-c / m}")

# Asymptotes of f(x) = 1/(x-2) + 1  -> vertical x = 2, horizontal y = 1
print("f(x) = 1/(x-2) + 1 has vertical asymptote x = 2 and horizontal asymptote y = 1")

# Increasing / decreasing / constant, and extrema, of g(x) = x^2 - 4x + 3
x = np.linspace(-1, 5, 601)
g = x**2 - 4 * x + 3
dg = np.diff(g)
print("g decreasing on x < 2:", bool(np.all(dg[x[:-1] < 2] < 0)),
      "| increasing on x > 2:", bool(np.all(dg[x[:-1] > 2] > 0)))
print(f"g minimum: value {g.min():.2f} at x = {x[g.argmin()]:.2f}")

# 3D surface and contour plot of the cost J(a, b) = a^2 + 2 b^2
a, b = np.meshgrid(np.linspace(-3, 3, 100), np.linspace(-3, 3, 100))
J = a**2 + 2 * b**2
fig = plt.figure(figsize=(12, 5))
ax1 = fig.add_subplot(1, 2, 1, projection="3d")
ax1.plot_surface(a, b, J, cmap="viridis")
ax1.set_title("Surface of J(a, b)")
ax1.set_xlabel("a"); ax1.set_ylabel("b"); ax1.set_zlabel("J")
ax2 = fig.add_subplot(1, 2, 2)
cs = ax2.contour(a, b, J, levels=10)
ax2.clabel(cs)
ax2.set_title("Contour plot of J(a, b)")
ax2.set_xlabel("a"); ax2.set_ylabel("b"); ax2.set_aspect("equal")
fig.tight_layout()
fig.savefig("surface_and_contour.png", dpi=150)
plt.show()
```

**Output:**

```text
Distance P->Q      : 10.0
Slope of line PQ   : 1.3333
y = 3x -12: y-intercept = -12, x-intercept = 4.0
f(x) = 1/(x-2) + 1 has vertical asymptote x = 2 and horizontal asymptote y = 1
g decreasing on x < 2: True | increasing on x > 2: True
g minimum: value -1.00 at x = 2.00
```

### 2.5 Python for robot forward kinematics

**File:** `robot_kinematics.py`. It computes the end-effector position of a single-link arm, implements forward kinematics for a two-link arm, and draws the two-link arm ($L_1=5$, $L_2=4$) in five joint configurations.

For a two-link arm, with $\theta_2$ measured relative to link 1:

$$
x=L_1\cos\theta_1+L_2\cos(\theta_1+\theta_2),\qquad
y=L_1\sin\theta_1+L_2\sin(\theta_1+\theta_2)
$$

```python
"""robot_kinematics.py: forward kinematics of single-link and two-link arms,
and a plot of a two-link arm in five joint configurations."""
import numpy as np
import matplotlib.pyplot as plt


def single_link_fk(L, theta_deg):
    """End-effector (x, y) of one link of length L at angle theta (from +x axis)."""
    th = np.radians(theta_deg)
    return L * np.cos(th), L * np.sin(th)


def two_link_fk(L1, L2, theta1_deg, theta2_deg):
    """Return elbow and end-effector positions. theta2 is measured relative to link 1."""
    t1 = np.radians(theta1_deg)
    t12 = np.radians(theta1_deg + theta2_deg)
    elbow = (L1 * np.cos(t1), L1 * np.sin(t1))
    end = (elbow[0] + L2 * np.cos(t12), elbow[1] + L2 * np.sin(t12))
    return elbow, end


# --- Single link ---
x, y = single_link_fk(10, 60)
print(f"Single link (L=10, 60 deg): x = {x:.3f}, y = {y:.3f}")

# --- Two link, five configurations ---
L1, L2 = 5, 4
configs = [(0, 0), (0, 90), (45, 45), (90, -90), (120, 30)]

fig, axes = plt.subplots(2, 3, figsize=(14, 9))
axes = axes.ravel()
for ax, (t1, t2) in zip(axes, configs):
    elbow, end = two_link_fk(L1, L2, t1, t2)
    print(f"theta1={t1:4d}, theta2={t2:4d} -> end-effector = ({end[0]:.3f}, {end[1]:.3f})")
    ax.plot([0, elbow[0], end[0]], [0, elbow[1], end[1]], "o-", linewidth=3, markersize=8)
    ax.plot(*end, "r*", markersize=15, label="end-effector")
    ax.set_title(f"θ1 = {t1}°, θ2 = {t2}°")
    ax.set_xlim(-10, 10); ax.set_ylim(-10, 10); ax.set_aspect("equal")
    ax.set_xlabel("x"); ax.set_ylabel("y")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.axhline(0, color="black", linewidth=0.8); ax.axvline(0, color="black", linewidth=0.8)
    ax.legend(loc="lower left")
axes[-1].axis("off")          # sixth panel unused
fig.suptitle("Two-link arm (L1 = 5, L2 = 4) in five configurations")
fig.tight_layout()
fig.savefig("two_link_configurations.png", dpi=150)
plt.show()
```

**Output:**

```text
Single link (L=10, 60 deg): x = 5.000, y = 8.660
theta1=   0, theta2=   0 -> end-effector = (9.000, 0.000)
theta1=   0, theta2=  90 -> end-effector = (5.000, 4.000)
theta1=  45, theta2=  45 -> end-effector = (3.536, 7.536)
theta1=  90, theta2= -90 -> end-effector = (4.000, 5.000)
theta1= 120, theta2=  30 -> end-effector = (-5.964, 6.330)
```

| Configuration | Meaning | End-effector |
|---|---|---|
| $(0^\circ,0^\circ)$ | Fully stretched along $x$ | $(9,\,0)$ |
| $(0^\circ,90^\circ)$ | Same as Problem 16 | $(5,\,4)$ |
| $(45^\circ,45^\circ)$ | Link 2 points straight up | $(3.54,\,7.54)$ |
| $(90^\circ,-90^\circ)$ | "Elbow" configuration | $(4,\,5)$ |
| $(120^\circ,30^\circ)$ | Reaching into the left half-plane | $(-5.96,\,6.33)$ |

The single-link result matches Problem 15, and the second configuration matches Problem 16.
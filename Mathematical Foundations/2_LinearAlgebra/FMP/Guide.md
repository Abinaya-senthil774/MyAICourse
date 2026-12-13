# Robot Coordinate Transformations: Worked Solutions

Answers to every open problem, code challenge, experiment and research question in *Guide.md* (2D/3D robot coordinate transformation simulator). All numbers below were computed and checked with NumPy (float64). The code is included so you can re-run anything.

## Contents

1. [Conventions](#conventions)
2. [Answer cheat sheet](#answer-cheat-sheet)
3. [Part 1: 2D transformations](#part-1-2d-transformations)
4. [Part 2: 3D transformations](#part-2-3d-transformations)
5. [Part 3: DH parameters and forward kinematics](#part-3-dh-parameters-and-forward-kinematics)
6. [Part 4: Experiments A–D](#part-4-experiments-ad)
7. [Part 5: Conceptual and research questions](#part-5-conceptual-and-research-questions)
8. [Part 6: Case-study questions](#part-6-case-study-questions)
9. [Part 7: Practice.py, full annotated code](#part-7-practicepy-full-annotated-code)

---

## Conventions

- `T_AB` maps coordinates **from frame B into frame A**: `p_A = T_AB · p_B`.
- Points are column vectors; homogeneous points have a trailing `1`.
- Chains read right to left: `p_W = T_WB · T_BS · p_S` applies `T_BS` first.
- Angles are anticlockwise-positive, converted from degrees to radians in code.
- 3D rotations: `R = Rz(ψ) · Ry(θ) · Rx(φ)` (X applied first).
- Inverse of a rigid transform: `T⁻¹ = [ Rᵀ | −Rᵀt ; 0 | 1 ]`. Never use a general matrix inverse.

---

## Answer cheat sheet

| ID | Question | Answer |
|---|---|---|
| Ex. 1 | LiDAR obstacle in world frame | **(4.3156, 7.8763)** |
| 2D-P1 | Rotate (3,4) by 60° | **(−1.9641, 4.5981)**, norm stays 5 |
| 2D-P2 | Camera point (1,2) in robot frame | **(0.3660, 3.2321)** |
| 2D-P3 | T_AC and point (1,1) | T_AC = [[0,−1,3],[1,0,5],[0,0,1]], point → **(2, 6)** |
| 2D-P4 | Inverse | `T⁻¹ = [Rᵀ \| −Rᵀt]`, verified `T⁻¹T = I` |
| 2D-P5 | Arm L₁=1.5, L₂=1, 45°, 60° | **(0.8018, 2.0266)** |
| 3D-P1 | (2,3,4) about X by 60° | **(2, −1.9641, 4.5981)** |
| 3D-P2 | (2,1,3) about Y by 90° | **(3, 1, −2)** |
| 3D-P3 | R·(1,2,3) | **(1.4247, 2.9318, 1.8371)** |
| 3D-P4 | (2,1,4) into parent frame | **(0, 4, 7)** |
| 3D-P5 | Inverse recovers original | **(2, 1, 4)** |
| 3D-P6 | Camera point to world | **(0.6340, 3.3660, 4.0000)** |
| DH-P2 | End-effector, θ₂ = 90° then 60° | (0.7071, 2.1213) → (1.1554, 2.3801), moved **0.5176 m** |
| DH-P3 | T₀₂ position | **(0, 0, 3)** |
| DH-P5 | Frame-tree world point | **(2, 4, 3)** |
| Camera case | World point | **(0.8, 0.3, 0.5)** m |
| Inspection case | World point | **(0.8, 0.6, 0.5)** m |
| Null-space | Jacobian size / max rank / null dim | **2×3 / 2 / 1** |

---

# Part 1: 2D transformations

## 1.1 Worked example check: LiDAR on a mobile robot

Given: p_S = (4, 2); sensor at (0.5, 0.2) rotated 30° relative to the robot; robot at (5, 3) rotated 45° in the world.

```
T_BS = [[0.8660, -0.5000, 0.5],      T_WB = [[0.7071, -0.7071, 5],
        [0.5000,  0.8660, 0.2],              [0.7071,  0.7071, 3],
        [0,       0,      1  ]]              [0,       0,      1]]

T_WS = T_WB · T_BS = [[0.2588, -0.9659, 5.2121],
                      [0.9659,  0.2588, 3.4950],
                      [0,       0,      1     ]]
```

| Method | Result |
|---|---|
| Step by step: `p_B = T_BS·p_S` | (2.9641, 3.9321) |
| Then `p_W = T_WB·p_B` | **(4.3156, 7.8763)** |
| Composed: `p_W = T_WS·p_S` | **(4.3156, 7.8763)** |

Both routes agree, as required. The combined angle is 30° + 45° = 75°, so the 2×2 block of `T_WS` is a 75° rotation (cos 75° = 0.2588).

## 1.2 Problems

### 2D-P1: Coordinate rotation

Rotate (3, 4) anticlockwise by 60°.

```
R(60°) = [[0.5, -0.8660],
          [0.8660, 0.5 ]]

x' = 0.5·3 − 0.8660·4 = −1.9641
y' = 0.8660·3 + 0.5·4 =  4.5981
```

**Result: (−1.9641, 4.5981).**

Distance check: ‖p‖ = √(9+16) = 5, and ‖p'‖ = √(1.9641² + 4.5981²) = √(3.858 + 21.142) = √25 = **5**. Distance is preserved.

### 2D-P2: Translation and rotation

Camera point (1, 2); camera is at (0.5, 1) in the robot frame, rotated 30°.

```
T_BC = [[0.8660, -0.5, 0.5],
        [0.5,     0.8660, 1],
        [0,       0,      1]]

x_B = 0.8660·1 − 0.5·2 + 0.5 = 0.3660
y_B = 0.5·1 + 0.8660·2 + 1   = 3.2321
```

**Result: (0.3660, 3.2321) in the robot frame.**

### 2D-P3: Transformation composition

```
T_AC = T_AB · T_BC = [[0, -1, 3],
                      [1,  0, 5],
                      [0,  0, 1]]
```

Derivation: the rotation block is I·R = R = [[0,−1],[1,0]]. The translation is R_AB·t_BC + t_AB = (1,2) + (2,3) = (3,5).

Point (1,1) from C to A: `(0·1 − 1·1 + 3, 1·1 + 0·1 + 5) = (2, 6)`.

Check: C→B gives (−1+1, 1+2) = (0, 3). B→A gives (0+2, 3+3) = (2, 6). ✔

### 2D-P4: Inverse transformation

For `T = [[R, t],[0, 1]]`, look for `T⁻¹ = [[R', t'],[0, 1]]` such that `T⁻¹T = I`:

```
T⁻¹T = [[R'R, R't + t'],[0, 1]]  =  I
  ⇒  R'R = I   →  R' = R⁻¹ = Rᵀ        (R is orthogonal)
  ⇒  R't + t' = 0  →  t' = −Rᵀ t
```

So `T⁻¹ = [[Rᵀ, −Rᵀt],[0, 1]]`.

Numerical verification with T = (θ = 90°, t = (3, 4)):

```
T    = [[0, -1, 3],        T⁻¹ = [[ 0, 1, -4],        T⁻¹·T = [[1,0,0],
        [1,  0, 4],                [-1, 0,  3],                 [0,1,0],
        [0,  0, 1]]                [ 0, 0,  1]]                 [0,0,1]]  ✔
```

Why not `np.linalg.inv`? The structured formula is cheaper and exact, and it preserves orthogonality instead of inheriting general-inverse rounding.

### 2D-P5: Two-link arm (L₁ = 1.5, L₂ = 1, θ₁ = 45°, θ₂ = 60°)

**Direct equations**

```
x = 1.5·cos45° + 1·cos105° = 1.0607 − 0.2588 = 0.8018
y = 1.5·sin45° + 1·sin105° = 1.0607 + 0.9659 = 2.0266
```

**Matrix multiplication** (`T₀₂ = T₀₁·T₁₂`, using the guide's form):

```
T₀₂ = [[-0.2588, -0.9659, 0.8018],
       [ 0.9659, -0.2588, 2.0266],
       [ 0,       0,      1     ]]
```

The last column gives **(0.8018, 2.0266)**, identical to the direct result. The rotation block is 105° = θ₁ + θ₂.

## 1.3 Code-writing challenges C1–C8

Written independently of `Practice.py`. Saved as `challenges.py`; all assertions pass.

```python
import numpy as np

def rotation_2d(theta):                                   # C1
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s],
                     [s,  c]])

def translation_2d(tx, ty):                               # C2
    T = np.eye(3)
    T[:2, 2] = [tx, ty]
    return T

def transform_2d(tx, ty, theta):                          # C3
    T = np.eye(3)
    T[:2, :2] = rotation_2d(theta)
    T[:2, 2] = [tx, ty]
    return T

def transform_point(T, point):                            # C4
    p = np.array([point[0], point[1], 1.0])
    return (T @ p)[:2]

def compose(T_AB, T_BC):                                  # C5
    return T_AB @ T_BC

def inverse_transform(T):                                 # C6
    R, t = T[:2, :2], T[:2, 2]
    T_inv = np.eye(3)
    T_inv[:2, :2] = R.T
    T_inv[:2, 2] = -R.T @ t
    return T_inv

def transform_points(T, points):                          # C7
    P = np.asarray(points, dtype=float)                   # (N, 2)
    P_h = np.hstack([P, np.ones((len(P), 1))])            # (N, 3)
    return (P_h @ T.T)[:, :2]                             # one matmul for all points

def forward_kinematics_2link(L1, L2, theta1, theta2):     # C8
    T02 = (transform_2d(L1*np.cos(theta1), L1*np.sin(theta1), theta1)
           @ transform_2d(L2*np.cos(theta2), L2*np.sin(theta2), theta2))
    return T02[:2, 2]
```

Tests that passed:

```python
assert np.allclose(rotation_2d(np.pi/2) @ [1, 0], [0, 1])
T = transform_2d(3, 4, np.pi/2)
assert np.allclose(transform_point(T, (2, 1)), [2, 6])             # guide's worked example 2
A, B = transform_2d(1, 2, .3), transform_2d(-1, .5, 1.1)
assert np.allclose(compose(A, B) @ [1, 1, 1], A @ (B @ [1, 1, 1]))
assert np.allclose(inverse_transform(T) @ T, np.eye(3))
pts = np.random.rand(5, 2)
assert np.allclose(transform_points(T, pts), [transform_point(T, p) for p in pts])
print(forward_kinematics_2link(2, 1.5, np.deg2rad(30), np.deg2rad(45)))   # [2.1203 2.4489]
```

## 1.4 Research question: error accumulation over long transformation chains

**Question:** what happens to accuracy when many transformation matrices are multiplied? Test chains of 10, 50 and 100.

**Design:** build a chain of `n` random 2D rotations (θ uniform in [−π, π]), multiply them, and compute the orthogonality error `‖RᵀR − I‖_F`. Repeat 20 times per chain length and report mean and max. Run in float64 and float32. A 10,000-step chain shows the longer-term trend.

```python
rng = np.random.default_rng(42)
for dt in (np.float64, np.float32):
    for n in (10, 50, 100, 10000):
        errs = []
        for _ in range(20):
            R = np.eye(2, dtype=dt)
            for th in rng.uniform(-np.pi, np.pi, n):
                R = R @ rotation_2d(th).astype(dt)
            errs.append(np.linalg.norm(R.T @ R - np.eye(2)))
        print(dt.__name__, n, np.mean(errs), np.max(errs))
```

**Results** (orthogonality error ‖RᵀR − I‖):

| Chain length | float64 mean | float64 max | float32 mean | float32 max |
|---:|---:|---:|---:|---:|
| 10 | 3.6e-16 | 8.1e-16 | 2.1e-07 | 3.0e-07 |
| 50 | 1.0e-15 | 2.2e-15 | 5.8e-07 | 1.1e-06 |
| 100 | 1.3e-15 | 2.7e-15 | 6.5e-07 | 1.6e-06 |
| 10,000 | 1.2e-14 | 2.1e-14 | 7.1e-06 | 1.2e-05 |

Repeating one fixed 0.01 rad rotation 100 times gave 4.1e-15 (float64) and 2.7e-06 (float32).

**Interpretation**

- Errors stay tiny. At 100 transformations in float64 the error is about 1e-15, many orders of magnitude below any sensor noise.
- Growth is **sub-linear**. Going from 100 to 10,000 steps (×100) raised the error only about ×9, which is consistent with a random walk of rounding errors (roughly √n) rather than systematic drift.
- Precision matters more than chain length. float32 is about 10⁹ times worse than float64 at the same length.
- The error only matters for very long accumulations (odometry, SLAM, integration over thousands of steps) or low-precision hardware. In those cases re-orthonormalise periodically (SVD/QR, or `R ← R(RᵀR)^(-1/2)`), or use quaternions and normalise them.

---

# Part 2: 3D transformations

Elementary rotations used: `Rx`, `Ry`, `Rz` as in `Practice.py` (right-handed, anticlockwise-positive).

### 3D-P1: Rotation about X by 60°

```
Rx(60°)·(2,3,4):
x' = 2
y' = 3·cos60° − 4·sin60° = 1.5 − 3.4641 = −1.9641
z' = 3·sin60° + 4·cos60° = 2.5981 + 2 = 4.5981
```

**Result: (2, −1.9641, 4.5981).** The x-coordinate is unchanged because the rotation axis is X.

### 3D-P2: Rotation about Y by 90°

```
Ry(90°) = [[ 0, 0, 1],      ·(2,1,3) = (3, 1, −2)
           [ 0, 1, 0],
           [-1, 0, 0]]
```

**Result: (3, 1, −2).**

### 3D-P3: Combined rotation

φ = 30° (X), θ = 45° (Y), ψ = 60° (Z):

```
R = Rz(60°) · Ry(45°) · Rx(30°)
  = [[ 0.3536, -0.5732,  0.7392],
     [ 0.6124,  0.7392,  0.2803],
     [-0.7071,  0.3536,  0.6124]]

R · (1,2,3) = (1.4247, 2.9318, 1.8371)
```

Checks: det(R) = 1.0000 and ‖Rp‖ = ‖p‖ = √14 = 3.7417. The bottom-left entry −sin(45°) = −0.7071 is the standard pitch signature for this ZYX convention.

### 3D-P4: 3D homogeneous transformation

Rz(90°) with translation (1, 2, 3):

```
T = [[0, -1, 0, 1],
     [1,  0, 0, 2],
     [0,  0, 1, 3],
     [0,  0, 0, 1]]

p_parent = Rz(90°)·(2,1,4) + (1,2,3) = (−1, 2, 4) + (1, 2, 3) = (0, 4, 7)
```

**Result: (0, 4, 7).**

### 3D-P5: Inverse of the 3D-P4 transformation

Same derivation as 2D-P4: `T⁻¹ = [[Rᵀ, −Rᵀt],[0, 1]]`.

```
Rᵀ = [[ 0, 1, 0],         −Rᵀt = −(2, −1, 3) = (−2, 1, −3)
      [-1, 0, 0],
      [ 0, 0, 1]]

T⁻¹ = [[ 0, 1, 0, -2],
       [-1, 0, 0,  1],
       [ 0, 0, 1, -3],
       [ 0, 0, 0,  1]]
```

Apply to (0, 4, 7): `(0·0 + 1·4 − 2, −0 + 0 + 1, 7 − 3) = (2, 1, 4)`. The original point is recovered. ✔

### 3D-P6: Multi-frame transformation

```
T_WC = T_WB · T_BC
R_WC = Rz(30°)·Rz(90°) = Rz(120°) = [[-0.5, -0.8660, 0],
                                      [ 0.8660, -0.5, 0],
                                      [ 0, 0, 1]]
t_WC = R_WB·t_BC + t_WB = Rz(30°)·(1,0,0) + (2,3,1) = (0.8660, 0.5, 0) + (2,3,1) = (2.8660, 3.5, 1)
```

```
p_W = R_WC·(1,2,3) + t_WC
    = (−0.5 − 1.7321, 0.8660 − 1, 3) + (2.8660, 3.5, 1)
    = (0.6340, 3.3660, 4.0)
```

**Result: (0.6340, 3.3660, 4.0000).** Rotations about the same axis simply add (30° + 90° = 120°).

---

# Part 3: DH parameters and forward kinematics

Standard DH transform (matches `dh_transform` in `Practice.py`):

```
T_i = [[cosθ, -sinθ·cosα,  sinθ·sinα, a·cosθ],
       [sinθ,  cosθ·cosα, -cosθ·sinα, a·sinθ],
       [0,     sinα,       cosα,      d      ],
       [0,     0,          0,         1      ]]
```

### DH-P1: DH parameter identification (planar 2R, L₁ = 1.2 m, L₂ = 0.8 m)

**1. Standard DH table** (both joints rotate about parallel z-axes perpendicular to the plane):

| Joint | a (m) | α | d | θ |
|:-:|:-:|:-:|:-:|:-:|
| 1 | 1.2 | 0° | 0 | θ₁ (variable) |
| 2 | 0.8 | 0° | 0 | θ₂ (variable) |

**2. T₀₁**

```
T₀₁ = [[cosθ₁, -sinθ₁, 0, 1.2·cosθ₁],
       [sinθ₁,  cosθ₁, 0, 1.2·sinθ₁],
       [0,      0,     1, 0         ],
       [0,      0,     0, 1         ]]
```

**3. T₁₂**

```
T₁₂ = [[cosθ₂, -sinθ₂, 0, 0.8·cosθ₂],
       [sinθ₂,  cosθ₂, 0, 0.8·sinθ₂],
       [0,      0,     1, 0         ],
       [0,      0,     0, 1         ]]
```

**4. T₀₂ = T₀₁·T₁₂** (using the angle-addition identities):

```
T₀₂ = [[cos(θ₁+θ₂), -sin(θ₁+θ₂), 0, 1.2·cosθ₁ + 0.8·cos(θ₁+θ₂)],
       [sin(θ₁+θ₂),  cos(θ₁+θ₂), 0, 1.2·sinθ₁ + 0.8·sin(θ₁+θ₂)],
       [0,           0,          1, 0                          ],
       [0,           0,          0, 1                          ]]
```

Numerical check at θ₁ = 30°, θ₂ = 45°: position = **(1.2463, 1.3727, 0)**.

**5. What changes when joint 2 rotates?** Only the **θ parameter of row 2**, so only `T₁₂` changes. Consequently:

- The elbow (frame 1 origin) does **not** move.
- Frame 2's orientation changes (its angle is θ₁ + θ₂).
- The end-effector position moves along a circle of radius L₂ = 0.8 m centred on the elbow.

### DH-P2: Joint space to Cartesian space (L₁ = 2, L₂ = 1)

```
θ₁ = 45°, θ₂ = 90°:  x = 2cos45° + 1cos135° = 1.4142 − 0.7071 = 0.7071
                     y = 2sin45° + 1sin135° = 1.4142 + 0.7071 = 2.1213

θ₁ = 45°, θ₂ = 60°:  x = 1.4142 + cos105° = 1.4142 − 0.2588 = 1.1554
                     y = 1.4142 + sin105° = 1.4142 + 0.9659 = 2.3801
```

**Movement: Δ = (0.4483, 0.2588), ‖Δ‖ = 0.5176 m.**

A closed-form check confirms it. Only link 2 rotated, by Δθ = 30°, so the tip moved along a chord of a circle of radius L₂: `2·L₂·sin(Δθ/2) = 2·1·sin 15° = 0.5176 m`. ✔

### DH-P3: 3D transformation chain

| Joint | a | α | d | θ |
|:-:|:-:|:-:|:-:|:-:|
| 1 | 0 | 90° | 1 | 0° |
| 2 | 2 | 0° | 0 | 90° |

```
T₀₁ = [[1, 0,  0, 0],        T₁₂ = [[0, -1, 0, 0],
       [0, 0, -1, 0],               [1,  0, 0, 2],
       [0, 1,  0, 1],               [0,  0, 1, 0],
       [0, 0,  0, 1]]               [0,  0, 0, 1]]

T₀₂ = T₀₁·T₁₂ = [[0, -1,  0, 0],
                 [0,  0, -1, 0],
                 [1,  0,  0, 3],
                 [0,  0,  0, 1]]
```

**Position:** (0, 0, 3).

**Orientation:** `R₀₂ = [[0,−1,0],[0,0,−1],[1,0,0]]`, whose columns are the frame-2 axes expressed in the base frame:

- x₂ = (0, 0, 1) points up
- y₂ = (−1, 0, 0)
- z₂ = (0, −1, 0)

Intuition: joint 1 lifts the arm 1 m along z and twists by 90° so the next link lies along the base y-axis. Link 2 of length 2 along x₁ then points up (base z), giving 1 + 2 = 3 m of height.

### DH-P4: Revolute versus prismatic joints

1. **Revolute joint:** the variable is **θ**. The others (a, α, d) stay fixed.
2. **Prismatic joint:** the variable is **d**. The others (a, α, θ) stay fixed.
3. **Example: planar R-P ("polar") arm.** Joint 1 is revolute about z; joint 2 slides along the direction the first link points.

   | Joint | Type | a | α | d | θ |
   |:-:|:-:|:-:|:-:|:-:|:-:|
   | 1 | Revolute | 0 | 90° | 0 | θ₁ + 90° (variable θ₁) |
   | 2 | Prismatic | 0 | 0° | d₂ (variable) | 0 |

   The +90° is a constant joint offset. It makes the sliding axis (z₁) point along `(cosθ₁, sinθ₁, 0)`, so the tip is at `p = d₂·(cosθ₁, sinθ₁, 0)`.

4. **Two prismatic displacements** at θ₁ = 30°:

   | d₂ | End-effector position |
   |:-:|:-:|
   | 1.0 m | (0.8660, 0.5000, 0) |
   | 2.0 m | (1.7321, 1.0000, 0) |

   The tip moves 1 m along a fixed ray, while a revolute change would swing it along an arc.

### DH-P5: Frame-tree application

```
T_WC = T_WB · T_BC
     = [[0, -1, 0, 3],
        [1,  0, 0, 3],
        [0,  0, 1, 2],
        [0,  0, 0, 1]]

p_W = R·(1,1,1) + t = (−1, 1, 1) + (3, 3, 2) = (2, 4, 3)
```

Step-by-step check: in B, `p_B = Rz(90°)(1,1,1) + (1,0,2) = (0, 1, 3)`. Then `p_W = p_B + (2,3,0) = (2, 4, 3)`. ✔

**Result: (2, 4, 3).**

---

# Part 4: Experiments A–D

All experiments use the planar two-link arm with **L₁ = 2, L₂ = 1.5** and a fixed random seed (42). Timings depend on the machine.

## Experiment A: analytical vs DH

1,000 random configurations (θ₁, θ₂ ∈ [−π, π]); position from (1) direct trigonometry and (2) DH matrix multiplication; `Eᵢ = ‖p_DH,i − p_direct,i‖₂`.

| Statistic | Value |
|---|---:|
| Mean error | 1.7e-16 m |
| Maximum error | 9.2e-16 m |
| Standard deviation | 1.9e-16 m |
| Time, direct (1,000 configs) | 1.6 ms |
| Time, DH (1,000 configs) | 8.9 ms |

**Conclusion:** the two methods agree to machine precision (about 10⁻¹⁶ m, which is roundoff). DH is about 5× slower here only because it builds and multiplies two 4×4 matrices per configuration in interpreted Python. Its advantage is generality: the same code handles any serial chain, whereas the closed form is specific to this arm.

## Experiment B: joint sensitivity (Δθ = 0.01 rad)

| θ₁ | θ₂ | ‖Δp‖ from joint 1 | ‖Δp‖ from joint 2 | Reach r = ‖p‖ |
|---:|---:|---:|---:|---:|
| 0° | 0° | 0.03500 | 0.01500 | 3.500 |
| 30° | 45° | 0.03239 | 0.01500 | 3.239 |
| 45° | 90° | 0.02500 | 0.01500 | 2.500 |
| 0° | 162° | 0.00737 | 0.01500 | 0.737 |
| 90° | 180° | 0.00500 | 0.01500 | 0.500 |
| 60° | −60° | 0.03041 | 0.01500 | 3.041 |

Link-length influence at (30°, 45°):

| L₁ | L₂ | Joint-1 effect | Joint-2 effect |
|:-:|:-:|---:|---:|
| 2 | 1.5 | 0.03239 | 0.01500 |
| 4 | 1.5 | 0.05171 | 0.01500 |
| 2 | 3 | 0.04635 | 0.03000 |

**Findings**

- **Which joint moves the tip most?** Usually joint 1. A joint rotation moves the tip by about `Δθ × (distance from that joint's axis to the tip)`. For joint 1 that distance is the reach r; for joint 2 it is L₂. So joint 1 dominates whenever r > L₂. The exception is the folded-back pose (r = 0.5 < 1.5), where joint 2 is more influential.
- **Does it depend on configuration?** Yes for joint 1, since its effect is `Δθ·r` and r changes with θ₂ (3.5 → 0.5 above). No for joint 2 in this planar arm: it is always `Δθ·L₂ = 0.015`.
- **Link length:** sensitivity scales with the lever arm. Doubling L₁ raises joint-1 sensitivity from 0.032 to 0.052. Doubling L₂ doubles joint-2 sensitivity (0.015 → 0.030).

These are the magnitudes of the Jacobian columns, which is the bridge to velocity kinematics.

## Experiment C: numerical stability for longer chains

Planar chains of n revolute joints (a = 0.5 each, random angles). "Sequential vs combined" compares transforming a point through each frame one at a time against using the pre-multiplied matrix. One random draw per n.

| Joints n | Chain time | Orthogonality error | \|det R − 1\| | Sequential vs combined position diff |
|---:|---:|---:|---:|---:|
| 2 | 0.03 ms | 1.8e-16 | 0 | 2.8e-17 |
| 6 | 0.05 ms | 7.9e-18 | 2.2e-16 | 3.9e-16 |
| 10 | 0.07 ms | 3.2e-16 | 3.3e-16 | 1.7e-16 |
| 50 | 0.27 ms | 6.4e-16 | 0 | 6.7e-16 |
| 100 | 0.44 ms | 3.2e-15 | 1.8e-15 | 1.6e-15 |
| 500 | 2.30 ms | 3.9e-15 | 2.2e-15 | 2.4e-14 |

**Explanation**

- **Time grows linearly**, about 4.6 µs per joint, because each joint adds exactly one 4×4 multiplication.
- **Errors stay near machine epsilon** (≈2.2e-16). Even at 500 joints the worst deviation is about 2e-14, far smaller than real sensor, encoder or calibration error (typically 10⁻⁴ to 10⁻³).
- Rotation matrices are *well-conditioned* operations: each factor has condition number 1 and preserves length, so rounding errors add up slowly instead of amplifying.
- The result supports the guide's warning: *do not assume* long chains are numerically dangerous. Mechanical and calibration error dominates long before floating-point error does.

## Experiment D: sensitivity to joint-measurement error

Gaussian encoder noise ε ~ N(0, σ²) on both joints, 2,000 trials per case. Tip-position error `‖p(θ+ε) − p(θ)‖`.

| Configuration | σ (rad) | Mean error (m) | RMS (m) | 95th pct (m) | Max (m) |
|---|---:|---:|---:|---:|---:|
| θ = (30°, 45°) | 0.001 | 0.0030 | 0.0036 | 0.0069 | 0.0134 |
| | 0.005 | 0.0146 | 0.0179 | 0.0341 | 0.0669 |
| | 0.010 | 0.0300 | 0.0363 | 0.0695 | 0.1284 |
| θ = (45°, 90°) | 0.001 | 0.0025 | 0.0029 | 0.0055 | 0.0104 |
| | 0.005 | 0.0123 | 0.0144 | 0.0271 | 0.0471 |
| | 0.010 | 0.0246 | 0.0290 | 0.0537 | 0.1110 |
| θ ≈ (11°, 171°), nearly folded | 0.001 | 0.0013 | 0.0016 | 0.0031 | 0.0060 |
| | 0.005 | 0.0067 | 0.0081 | 0.0156 | 0.0253 |
| | 0.010 | 0.0136 | 0.0165 | 0.0308 | 0.0612 |

**Findings**

- Error scales **linearly with σ** (10× the noise gives about 10× the error).
- The first-order prediction `RMS ≈ σ·‖J‖_F` matches the Monte-Carlo result closely (0.00357 predicted vs 0.00363 measured at σ = 0.001 for the (30°, 45°) pose).
- The stretched-out pose has about twice the error of the folded pose (≈3.6 mm vs 1.6 mm at σ = 0.001) because its Jacobian is larger. For comparison, a 0.01 rad (≈0.57°) encoder error gives ≈3.6 cm RMS and a 12.8 cm worst case in the extended pose.

---

# Part 5: Conceptual and research questions

### Q1. How does robot geometry affect end-effector positioning accuracy?

Joint errors are amplified by the **lever arm**: a joint error δθ moves the tip by about `δθ × (distance from that joint axis to the tip)`. Hence:

- Longer links and longer reach mean larger position error for the same angular error (Experiment B: doubling L₁ increased sensitivity by 60%).
- In a serial chain, errors from every joint add, and the first joints have the longest lever arms.
- Link-length, offset and axis-alignment errors (manufacturing and assembly) add geometric error even with perfect encoders.
- The link-length *ratio* and joint arrangement shape the Jacobian and hence where accuracy is good (high manipulability) or poor (near singularities).

### Q2. Why can a small joint-angle error produce a larger position error in some configurations?

Because the map from joint space to Cartesian space is **configuration-dependent**: `δp ≈ J(q)·δq`. The Jacobian's magnitude and direction change with pose.

- **Stretched-out poses**: the lever arm is longest, so ‖J‖ is largest and a given δq moves the tip the most (Exp D: 3.6 mm vs 1.6 mm).
- **Near singularities** (for the 2R arm, θ₂ ≈ 0° or 180°, where det J = L₁L₂ sinθ₂ → 0): the forward map loses a direction. The tip can barely move radially, so the *inverse* problem becomes ill-conditioned. Small Cartesian errors then demand huge joint corrections, and noisy joint estimates map to large position uncertainty in the remaining directions.
- Error is also **anisotropic**: the uncertainty ellipse `J Σ_q Jᵀ` is long in some directions and short in others.

### Q3. What are the limitations of the standard DH convention?

- **Only four parameters per link.** It is minimal, but cannot represent every possible joint-axis arrangement without special cases.
- **Singular for (nearly) parallel consecutive axes in calibration.** Tiny axis perturbations cause large jumps in the DH parameters (a, d, θ become ill-defined). Modified DH (Hayati–Mirmirani), the product-of-exponentials (screw) formulation, or the CPC/MCPC models fix this.
- **Awkward for branched trees and closed loops** (parallel manipulators, humanoids, grippers). DH assumes a single serial chain; trees need frame graphs like ROS/URDF.
- **Frame assignment is not unique**, and the standard and modified conventions differ, so published tables are easy to misinterpret.
- **Purely geometric**: no joint limits, dynamics, compliance, backlash or thermal effects.
- **Fixed tool or sensor transforms** still need extra constant transforms outside the DH chain.

### Q4. What difficulties arise when assigning coordinate frames to complex mechanisms?

- Choosing the common normal when consecutive axes are parallel (any normal works) or intersecting (the normal is undefined), and where along an axis to place each origin.
- Arbitrary frame 0 and frame n: designers can place them anywhere, so different engineers get different tables.
- Joint zero offsets, which must be added to θ so that "zero" matches the real encoder.
- Maintaining right-handedness and consistent axis directions across many links.
- Offsets, wrists and spherical or coupled joints, where several axes meet.
- Parallel or closed-chain mechanisms and branching structures, which have no single chain.
- Mismatch between conventions in different tools (DH, modified DH, URDF, vendor manuals).

### Q5. How can kinematic-model accuracy be improved using calibration?

1. **Measure** actual tip poses at many (30–100+) well-spread configurations using a laser tracker, CMM, touch probe, camera or fixed-point constraint.
2. **Parametrise** the model with errors in the geometric parameters: link lengths, offsets, joint zero offsets and axis misalignments.
3. **Estimate** the parameters by non-linear least squares (e.g. Levenberg–Marquardt) on the residual between measured and predicted poses, using the identification Jacobian.
4. **Check identifiability**: drop or merge parameters that cannot be separated, and choose configurations that excite all of them.
5. **Validate on held-out poses**, not on the training set.
6. Optionally add non-geometric terms (gear/link compliance, thermal growth, backlash). For sensors, do **hand-eye / extrinsic calibration** to find T_BS or T_BC.

### Q6. How can joint-angle uncertainty be propagated to end-effector uncertainty?

- **First-order (linearised):** `Σ_p = J(q) Σ_q Jᵀ`. For independent joint noise, `Σ_q = diag(σᵢ²)`. Experiment D confirms this to within a few percent for σ ≤ 0.01 rad.
- **Monte Carlo**: sample q ~ N(q̂, Σ_q), push each sample through FK and compute the covariance. This works for large noise and strong non-linearity.
- **Unscented transform**: sigma points give second-order accuracy without sampling thousands of points.
- **Rigid-body poses:** propagate on SE(3) using Lie-algebra covariances and the adjoint map to include orientation uncertainty.
- Extend `q` with geometric parameters (link lengths, offsets) so calibration uncertainty is included too.

---

# Part 6: Case-study questions

## 6.1 Null-space obstacle avoidance: planar 3R arm

**1. Jacobian dimension?** Task space is 2D (x, y) and there are 3 joints, so **J is 2 × 3**.

**2. Maximum rank?** `min(2, 3) =` **2**.

**3. Null-space dimension at full row rank?** `n − rank = 3 − 2 =` **1**. Exactly one direction of joint motion (the "elbow self-motion") leaves the tip velocity unchanged to first order.

**4. Using null-space motion to avoid an obstacle.** With `q̇ = J⁺ẋ + (I − J⁺J) z`, the first term achieves the task and the second adds motion that is invisible to the tip. Choose `z = k∇_q d(q)`, the gradient of a clearance measure (e.g. the distance between the obstacle and the nearest link), so the arm reconfigures *away* from the obstacle while the gripper stays put. A real implementation must also consider the whole arm geometry, joint limits and collision checking.

**Simulation** (follows the guide's experimental plan): 3 links of length 1, obstacle at (1, 1), start q = (0.9, −0.4, −0.6) rad, `q̇ = (I − J⁺J)·k∇d`, Euler step 0.01 s, 1,000 steps.

| Metric | Start | End |
|---|---:|---:|
| Obstacle clearance (nearest distance to any link) | 0.009 m | **0.917 m** |
| Tip drift from target (2.4942, 1.1629) | | **2.8e-5 m** |

The tip stayed essentially fixed while the elbow moved 0.9 m clear of the obstacle. A small proportional task-space correction (`J⁺·5·(p_target − p)`) was added to cancel the second-order drift that finite Euler steps introduce. Pure projection alone drifts slowly in discrete time.

## 6.2 Surface-following task: advanced questions

**1. How can singularity avoidance be integrated into motion planning?**
Use a manipulability measure `w = √det(JJᵀ)` or the smallest singular value σ_min as a cost or constraint. Options: plan paths that keep σ_min above a threshold; add a null-space term `z = k∇w` (for redundant arms); choose among IK branches or base placements that keep the path away from singular sets; and slow the Cartesian speed as σ_min drops.

**2. How should damping be chosen dynamically?**
Use damped least squares `q̇ = Jᵀ(JJᵀ + λ²I)⁻¹ẋ` with λ computed from the current conditioning: `λ = 0` when σ_min ≥ ε, and `λ² = (1 − (σ_min/ε)²)·λ_max²` below it (Nakamura–Hanafusa / Chiaverini). Alternatively optimise λ to trade tracking error against joint-velocity magnitude, or use SVD-based filtering of small singular values.

**3. Can an AI model predict approach to singularity?**
Yes, in principle. It is a supervised learning problem on features such as q, q̇, σ_min and the planned path, with σ_min or the time-to-singularity as the target. In practice, σ_min is cheap and exact to compute from J, so a model adds value mainly for *look-ahead* over a planned trajectory or for robots whose kinematics are only partly known. It should supplement, not replace, the analytic check.

**4. How can a redundant manipulator optimise obstacle clearance without sacrificing tip accuracy?**
Put clearance in the null space: `q̇ = J⁺ẋ + (I − J⁺J)z`, with a task-priority formulation (the task is exact, clearance is best-effort). Add inequality constraints (joint limits, minimum distance) via QP or control-barrier-function methods, and a drift-correction term for the tip. This is shown in the simulation above (0.009 m → 0.917 m clearance, 2.8e-5 m drift).

**5. How does encoder noise affect numerical Jacobian estimation?**
A finite-difference Jacobian divides a noisy position difference by a small step h, so the noise is amplified by about σ/h while truncation error shrinks with h. Measured on the 2R arm at (30°, 45°):

| σ | h = 1e-6 | h = 1e-4 | h = 1e-2 | h = 1e-1 |
|---|---:|---:|---:|---:|
| 0 (noise-free) | 3.3e-10 | 5.9e-09 | 5.9e-05 | 5.9e-03 |
| 0.001 rad | 3.3e+03 | 32 | 0.33 | 0.033 |
| 0.01 rad | 3.1e+04 | 329 | 3.2 | 0.32 |

(Mean ‖J_numeric − J_true‖, 500 trials; noise is independent for each FK evaluation.) Without noise, smaller h is better. With realistic encoder noise, tiny steps are catastrophic and the best h is much larger. The error is minimised near `h ≈ (σ-scale)^(1/3)` for central differences. For real robots prefer the **analytic or DH-derived Jacobian**, filter the measurements, or use larger steps.

**6. Can a learned Jacobian approximate a complex robot's kinematic mapping?**
Yes, within the sampled region. Neural nets or Gaussian processes can learn FK and obtain J by differentiation, or learn J(q) directly, which is useful when the kinematics are unknown, flexible or poorly calibrated. Limitations: accuracy outside the training data is unreliable, errors near singularities are amplified, the learned J must be consistent with FK (a conservative field), and it rarely reaches the precision of an exact analytic model. A good approach is a physics-based model plus a learned *residual*.

## 6.3 Camera-to-world application

**Base case.** With `^AT_B = [Rz(90°) | (1,0,0)]` and `^Bp = (0.3, 0.2, 0.5)`:

```
^Ap = Rz(90°)·(0.3, 0.2, 0.5) + (1, 0, 0) = (−0.2, 0.3, 0.5) + (1, 0, 0) = (0.8, 0.3, 0.5) m   ✔ (matches the guide)
```

**If the camera is moved or rotated:** `p_A = R·p_B + t` shifts and rotates the output.

- A translation change Δt moves *every* world point by exactly Δt (1:1).
- A rotation change turns the camera-frame vector about the camera origin, so the world point moves along an arc whose size depends on the point's **distance from the rotation axis**.

**If the translation is correct but the rotation is wrong:** the error is a *rotation about the camera origin*, so it grows with distance. For this point (0.36 m from the Z axis):

| Rotation error (about Z) | World-point error |
|---:|---:|
| 1° | 6.3 mm |
| 5° | 31.5 mm |
| 10° | 62.8 mm |

(`error ≈ θ_rad × r_perp`, with r_perp = √(0.3² + 0.2²) = 0.361 m.) The same 1° error on an object 2 m away would be about 3.5 cm. A translation error of 1 cm gives a 1 cm world error regardless of distance. This is why camera extrinsic (hand–eye) calibration needs accurate **rotation**, since rotation errors scale with working distance.

## 6.4 Multi-frame inspection system

**Verification of the guide's result.**

```
^AT_C = ^AT_B · ^BT_C = [[0,-1,0, 1  ],        t_AC = (1,0,0) + Rz(90°)(0.5,0,0.2) = (1, 0.5, 0.2)
                         [1, 0,0, 0.5],
                         [0, 0,1, 0.2],
                         [0, 0,0, 1  ]]

^Ap = Rz(90°)·(0.1, 0.2, 0.3) + (1, 0.5, 0.2) = (−0.2, 0.1, 0.3) + (1, 0.5, 0.2) = (0.8, 0.6, 0.5) m   ✔
```

**Research question: how does an error in the sensor-to-fixture transformation (^BT_C) affect the machine-frame measurement?**

Because `^Ap = ^AT_B ( ^BT_C · ^Cp )`, an error in ^BT_C passes through the *rigid* transform ^AT_B unchanged in magnitude (it only rotates the error vector). Numerical results for this setup:

| Error in ^BT_C | Effect on ^Ap |
|---|---:|
| Translation error 1 mm | 1.0 mm (1:1) |
| Translation error 5 mm | 5.0 mm (1:1) |
| Rotation error 0.5° about Z | 1.95 mm |
| Rotation error 1° about Z | 3.90 mm |
| Rotation error 2° about Z | 7.80 mm |

- **Translation errors** add 1:1 to the measurement error, regardless of where the point is.
- **Rotation errors** scale with the point's distance from the rotation axis, `error ≈ θ_rad × r_perp`. Here r_perp = √(0.1² + 0.2²) = 0.224 m, so 1° → 3.9 mm. For parts further from the sensor origin the error grows proportionally.
- Errors in the frame chain **accumulate**: for a longer chain, the total is dominated by whichever link has the biggest rotation error times its downstream lever arm. Specify tolerances accordingly and calibrate the rotation with the highest priority.

---

# Part 7: Practice.py, full annotated code

This part reproduces **everything** in `Practice.py`, including the sections that are commented out with `'''…'''`. The code is unchanged. Each section has a short explanation, the real output when run, and a link back to the guide problems it supports.

To run a commented-out section, delete the opening and closing `'''` around it. To see plots when running locally, leave `plt.show()` in place; the outputs below were produced headlessly, so only printed values are shown.

| # | Section | What it builds | Supports |
|:-:|---|---|---|
| 7.1 | 2D | `rotation_2d`, `transform_2d`, `transform_point`, plot of a point before and after | [Part 1](#part-1-2d-transformations) |
| 7.2 | 3D | `Rx/Ry/Rz`, `rotation_rpy`, `transform_3d`, `inverse_transform_3d`, `plot_frame` | [Part 2](#part-2-3d-transformations) |
| 7.3 | DH | `dh_transform`, `forward_kinematics`, 2-link arm check, `FrameTree`, `plot_2link` | [Part 3](#part-3-dh-parameters-and-forward-kinematics), [Experiment A](#experiment-a-analytical-vs-dh) |
| 7.4 | Visualization | frame composition C→B→A, inverse check, `draw_frame`, frame and point plots | [6.3](#63-camera-to-world-application), [6.4](#64-multi-frame-inspection-system) |
| 7.5 | Combining all | `CoordinateTransform3D` simulator class | everything above |

---

## 7.1 2D: homogeneous transforms and a point plot

**What it does.** Builds the 3×3 transform `[[c,−s,x],[s,c,y],[0,0,1]]`, applies it to a point by appending a homogeneous `1`, then plots the original and transformed points with dashed lines from the origin.

**Key idea.** `transform_point` returns only `result[:2]`, dropping the homogeneous coordinate. This reproduces the guide's *Worked example 2*.

```python
import numpy as np
from matplotlib import pyplot as plt

def rotation_2d(theta):
    c = np.cos(theta)
    s = np.sin(theta)
    return np.array([
        [c, -s], 
        [s, c]
    ])

def transform_2d(x, y, theta):
    c = np.cos(theta)
    s = np.sin(theta)
    return np.array([
        [c, -s, x], 
        [s, c, y], 
        [0, 0, 1]
    ])
def transform_point(T, point):
    point_h = np.array([
        point[0], 
        point[1],
        1.0
    ])
    result = T @ point_h
    return result[:2] # return only the x and y coordinates of the transformation

#testing
T = transform_2d(x = 3, y = 4, theta = np.pi/2)
point = (2, 1)
result = transform_point(T, point)
print("transformation matrix: \n", T)
print("Transformed point: ", result)

point = np.array([2, 1])
transformed = transform_point(T, point) # transform the point using the transformation matrix
plt.figure(figsize = (7, 7)) 
plt.axhline(0) 
plt.axvline(0) # draw the x and y axes
plt.scatter(*point , label = "Original point")
plt.scatter(*transformed, label = "Transformed point")

plt.plot(
    [0, point[0]],
    [0, point[1]],
    linestyle="--"
)

plt.plot(
    [0, transformed[0]],
    [0, transformed[1]],
    linestyle="--"
)

plt.xlabel("X")
plt.ylabel("Y")
plt.title("2D Homogeneous Coordinate Transformation")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.show()
```

**Output**

```
transformation matrix: 
 [[ 6.123234e-17 -1.000000e+00  3.000000e+00]
 [ 1.000000e+00  6.123234e-17  4.000000e+00]
 [ 0.000000e+00  0.000000e+00  1.000000e+00]]
Transformed point:  [2. 6.]
```

**Notes**

- The matrix shows `6.123234e-17` where the exact value is 0. That is floating-point rounding in `cos(π/2)`. It is harmless and is why tests should use `np.allclose` rather than `==`.
- The result `(2, 6)` matches the guide's worked answer ([see 1.3 tests](#13-code-writing-challenges-c1c8)).
- `point` is defined twice (first a tuple, then a NumPy array). The second definition is the one used in the plot.

---

## 7.2 3D: rotations, 4×4 transforms, inverse and frame plots

**What it does.** Defines the three elementary rotations, composes them into `rotation_rpy = Rz(yaw)·Ry(pitch)·Rx(roll)`, builds a 4×4 homogeneous transform, applies it, inverts it with `[Rᵀ | −Rᵀt]`, and draws coordinate frames with `quiver`.

**Convention.** `rotation_rpy` is the same ZYX order the guide uses in *3D-P3*: X is applied first. Here yaw = 90°, translation = (2, 3, 4), point = (1, 2, 3).

```python
import numpy as np

def Rx(angle):
    c = np.cos(angle)
    s = np.sin(angle)

    return np.array([
        [1, 0, 0],
        [0, c, -s],
        [0, s, c]
    ])


def Ry(angle):
    c = np.cos(angle)
    s = np.sin(angle)

    return np.array([
        [c, 0, s],
        [0, 1, 0],
        [-s, 0, c]
    ])


def Rz(angle):
    c = np.cos(angle)
    s = np.sin(angle)

    return np.array([
        [c, -s, 0],
        [s, c, 0],
        [0, 0, 1]
    ])
def rotation_rpy(roll, pitch, yaw):
    """
    Convention:
    R = Rz(yaw) @ Ry(pitch) @ Rx(roll)

    Column vectors; rightmost rotation acts first.
    """

    return (
        Rz(yaw)
        @ Ry(pitch)
        @ Rx(roll)
    )
def transform_3d(tx, ty, tz, R):
    """
    Build a 4x4 homogeneous transformation.
    """

    T = np.eye(4)

    T[:3, :3] = R

    T[:3, 3] = [
        tx,
        ty,
        tz
    ]

    return T
def transform_point_3d(T, point):
    point_h = np.array([
        point[0],
        point[1],
        point[2],
        1.0
    ])

    result = T @ point_h

    return result[:3]
def inverse_transform_3d(T):
    R = T[:3, :3]
    t = T[:3, 3]

    T_inv = np.eye(4)

    T_inv[:3, :3] = R.T
    T_inv[:3, 3] = -R.T @ t

    return T_inv
roll = np.deg2rad(0)
pitch = np.deg2rad(0)
yaw = np.deg2rad(90)

R = rotation_rpy(roll, pitch, yaw)

T = transform_3d(
    tx=2,
    ty=3,
    tz=4,
    R=R
)

point = [1, 2, 3]

transformed = transform_point_3d(T, point)

T_inv = inverse_transform_3d(T)

recovered = transform_point_3d(
    T_inv,
    transformed
)

print("Rotation matrix:")
print(R)

print("\nTransformation matrix:")
print(T)

print("\nTransformed point:")
print(transformed)

print("\nRecovered point:")
print(recovered)

print("\nInverse error:")
print(np.linalg.norm(T_inv @ T - np.eye(4)))
import matplotlib.pyplot as plt

def plot_frame(ax, T, label, length=1.0):
    """
    Plot the origin and three axes of a transformed frame.
    """

    origin = T[:3, 3]
    R = T[:3, :3]

    axis_names = ["X", "Y", "Z"]

    for i, name in enumerate(axis_names):
        direction = R[:, i] * length

        ax.quiver(
            origin[0], origin[1], origin[2],
            direction[0], direction[1], direction[2]
        )

        endpoint = origin + direction

        ax.text(
            endpoint[0],
            endpoint[1],
            endpoint[2],
            f"{label}-{name}"
        )


fig = plt.figure(figsize=(8, 7))
ax = fig.add_subplot(111, projection="3d")

T_world = np.eye(4)

R_robot = Rz(np.deg2rad(45)) @ Ry(np.deg2rad(20))

T_robot = transform_3d(2, 1, 0.5, R_robot)

plot_frame(ax, T_world, "World")
plot_frame(ax, T_robot, "Robot")

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("3D Coordinate Frame Visualization")

plt.show()
```

**Output**

```
Rotation matrix:
[[ 6.123234e-17 -1.000000e+00  0.000000e+00]
 [ 1.000000e+00  6.123234e-17  0.000000e+00]
 [ 0.000000e+00  0.000000e+00  1.000000e+00]]

Transformation matrix:
[[ 6.123234e-17 -1.000000e+00  0.000000e+00  2.000000e+00]
 [ 1.000000e+00  6.123234e-17  0.000000e+00  3.000000e+00]
 [ 0.000000e+00  0.000000e+00  1.000000e+00  4.000000e+00]
 [ 0.000000e+00  0.000000e+00  0.000000e+00  1.000000e+00]]

Transformed point:
[6.123234e-17 4.000000e+00 7.000000e+00]

Recovered point:
[1. 2. 3.]

Inverse error:
0.0
```

**Checks against the guide**

- Transformed point `(≈0, 4, 7)`: by hand, `Rz(90°)·(1,2,3) = (−2, 1, 3)`, and adding `(2,3,4)` gives `(0, 4, 7)`. ✔
- The recovered point is exactly `(1, 2, 3)` and the inverse error is `0.0`, which confirms `T⁻¹T = I` ([3D-P5](#3d-p5-inverse-of-the-3d-p4-transformation)).
- `plot_frame` draws the world frame and a robot frame rotated `Rz(45°)·Ry(20°)` at (2, 1, 0.5).

---

## 7.3 DH: forward kinematics, frame tree and arm plot

**What it does.**

1. `dh_transform(a, alpha, d, theta)` implements the standard DH matrix from [Part 3](#part-3-dh-parameters-and-forward-kinematics).
2. `forward_kinematics(dh_table)` multiplies the link transforms and also returns every intermediate frame (useful for drawing the arm).
3. The two-link example (L₁ = 2, L₂ = 1.5, 30°, 45°) is solved by DH and by the direct equations, then compared.
4. `FrameTree` stores each frame as `(parent, T_parent_child)` and walks up to the root to get a frame's pose in the world.
5. `plot_2link` draws the arm in the XY plane.

```python
import numpy as np

def dh_transform(a, alpha, d, theta):
    """
    Standard Denavit-Hartenberg transformation.

    Parameters:
        a     : Link length
        alpha : Link twist (radians)
        d     : Link offset
        theta : Joint angle (radians)

    Returns:
        4x4 homogeneous transformation matrix
    """

    ca = np.cos(alpha)
    sa = np.sin(alpha)

    ct = np.cos(theta)
    st = np.sin(theta)

    T = np.array([
        [ct, -st * ca,  st * sa, a * ct],
        [st,  ct * ca, -ct * sa, a * st],
        [0,   sa,       ca,      d],
        [0,   0,        0,       1]
    ], dtype=float)

    return T
def forward_kinematics(dh_table):
    """
    Calculate the transformation from the base
    frame to the end-effector frame.

    Each row:
    [a, alpha, d, theta]
    """

    T = np.eye(4)

    transformations = [T.copy()]

    for a, alpha, d, theta in dh_table:

        T_i = dh_transform(
            a,
            alpha,
            d,
            theta
        )

        T = T @ T_i

        transformations.append(T.copy())

    return T, transformations
L1 = 2.0
L2 = 1.5

theta1 = np.deg2rad(30)
theta2 = np.deg2rad(45)

dh_table = [
    [L1, 0, 0, theta1],
    [L2, 0, 0, theta2]
]

T_end, frames = forward_kinematics(dh_table)

position = T_end[:3, 3]
orientation = T_end[:3, :3]

print("End-effector position:")
print(position)

print("\nEnd-effector orientation:")
print(orientation)
x_direct = (
    L1 * np.cos(theta1)
    + L2 * np.cos(theta1 + theta2)
)

y_direct = (
    L1 * np.sin(theta1)
    + L2 * np.sin(theta1 + theta2)
)

direct_position = np.array([
    x_direct,
    y_direct,
    0
])

error = np.linalg.norm(
    position - direct_position
)

print("Direct position:", direct_position)
print("DH position:", position)
print("Position error:", error)

import numpy as np

class FrameTree:

    def __init__(self):
        self.frames = {}

    def add_frame(self, name, parent, T_parent_child):

        self.frames[name] = {
            "parent": parent,
            "transform": T_parent_child
        }

    def get_transform(self, frame):

        if frame not in self.frames:
            raise ValueError(f"Unknown frame: {frame}")

        T = np.eye(4)
        current = frame

        while current is not None:

            node = self.frames[current]

            T = node["transform"] @ T

            current = node["parent"]

        return T

tree = FrameTree()

tree.add_frame(
    "world",
    None,
    np.eye(4)
)

T_world_base = np.eye(4)
T_world_base[:3, 3] = [2, 1, 0]

tree.add_frame(
    "base",
    "world",
    T_world_base
)

T_base_camera = np.eye(4)
T_base_camera[:3, 3] = [0.5, 0, 1]

tree.add_frame(
    "camera",
    "base",
    T_base_camera
)

T_world_camera = tree.get_transform("camera")

print(T_world_camera)

import matplotlib.pyplot as plt

def plot_2link(L1, L2, theta1, theta2):

    x0, y0 = 0, 0

    x1 = L1 * np.cos(theta1)
    y1 = L1 * np.sin(theta1)

    x2 = x1 + L2 * np.cos(theta1 + theta2)
    y2 = y1 + L2 * np.sin(theta1 + theta2)

    plt.figure(figsize=(7, 7))

    plt.plot(
        [x0, x1, x2],
        [y0, y1, y2],
        marker="o",
        linewidth=3
    )

    plt.scatter(x2, y2, label="End Effector")

    plt.xlabel("X position (m)")
    plt.ylabel("Y position (m)")

    plt.title("Two-Link Robot Forward Kinematics")

    plt.grid(True)
    plt.axis("equal")
    plt.legend()

    plt.show()


plot_2link(
    L1=2,
    L2=1.5,
    theta1=np.deg2rad(30),
    theta2=np.deg2rad(45)
)
```

**Output**

```
End-effector position:
[2.12027938 2.44888874 0.        ]

End-effector orientation:
[[ 0.25881905 -0.96592583  0.        ]
 [ 0.96592583  0.25881905  0.        ]
 [ 0.          0.          1.        ]]
Direct position: [2.12027938 2.44888874 0.        ]
DH position: [2.12027938 2.44888874 0.        ]
Position error: 0.0
[[1.  0.  0.  2.5]
 [0.  1.  0.  1. ]
 [0.  0.  1.  1. ]
 [0.  0.  0.  1. ]]
```

**Notes**

- DH and direct results are identical (`2.1203, 2.4489`), with position error `0.0`. This confirms the guide's x should be **2.120**, not 2.319 (see [Corrections](#corrections-to-the-guide)).
- The orientation block is a 75° rotation (`cos 75° = 0.2588`), i.e. θ₁ + θ₂.
- Frame-tree result: base at (2, 1, 0) plus camera at (0.5, 0, 1) gives a camera at **(2.5, 1, 1)** in the world. This is the same chaining idea as [DH-P5](#dh-p5-frame-tree-application).
- `get_transform` computes `T = T_node @ T` while walking *up* the tree, so the transforms are multiplied in the correct root-to-leaf order. The root `"world"` has parent `None`, which ends the loop.

---

## 7.4 Visualization: composing frames, inverse check and plots

**What it does.**

1. Defines `T_AB` (B in A: 90° about Z, translation (1,0,0)) and `T_BC` (C in B: translation (0,2,0)).
2. Composes `T_AC = T_AB @ T_BC` and checks that transforming a point step by step equals transforming it with the composed matrix (`assert np.allclose`).
3. Adds `homogeneous_transform(R, t)` and `inverse_transform(T)` helpers with an assertion that `T @ T_inv = I`.
4. `draw_frame`, `visualize_frames` and a point-transform plot show the frames and a displaced point in 3D.

```python
import numpy as np

# Transformation from B to A
T_AB = np.array([
    [0, -1, 0, 1],
    [1,  0, 0, 0],
    [0,  0, 1, 0],
    [0,  0, 0, 1]
], dtype=float)

# Transformation from C to B
T_BC = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 2],
    [0, 0, 1, 0],
    [0, 0, 0, 1]
], dtype=float)

# Transform directly from C to A
T_AC = T_AB @ T_BC

print("Transformation from C to A:")
print(T_AC)

# Test a point represented in C
p_C = np.array([1, 0, 0, 1])

# First transform C -> B -> A
p_B = T_BC @ p_C
p_A_sequential = T_AB @ p_B

# Direct transformation C -> A
p_A_direct = T_AC @ p_C

print("Sequential result:", p_A_sequential)
print("Direct result:", p_A_direct)

assert np.allclose(p_A_sequential, p_A_direct)

def homogeneous_transform(R, t):
    """
    Create a 4x4 homogeneous transformation matrix from a rotation matrix and translation vector.
    """
    T = np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = t
    return T

import numpy as np

def inverse_transform(T):
    R = T[:3, :3]
    t = T[:3, 3]

    T_inv = np.eye(4)
    T_inv[:3, :3] = R.T
    T_inv[:3, 3] = -R.T @ t

    return T_inv


T = np.array([
    [0, -1, 0, 1],
    [1,  0, 0, 2],
    [0,  0, 1, 3],
    [0,  0, 0, 1]
], dtype=float)

T_inv = inverse_transform(T)

print("Inverse transformation:")
print(T_inv)

print("T multiplied by inverse:")
print(T @ T_inv)

assert np.allclose(T @ T_inv, np.eye(4))

import numpy as np
import matplotlib.pyplot as plt

def draw_frame(ax, T, name, length=1.0):
    origin = T[:3, 3]
    R = T[:3, :3]

    colors = ["red", "green", "blue"]
    labels = ["X", "Y", "Z"]

    for i in range(3):
        direction = R[:, i] * length

        ax.quiver(
            origin[0], origin[1], origin[2],
            direction[0], direction[1], direction[2],
            color=colors[i],
            arrow_length_ratio=0.15
        )

        endpoint = origin + direction

        ax.text(
            endpoint[0],
            endpoint[1],
            endpoint[2],
            f"{name}-{labels[i]}"
        )

    ax.scatter(
        origin[0], origin[1], origin[2],
        marker="o"
    )

    ax.text(
        origin[0], origin[1], origin[2],
        f" {name}"
    )

def rotation_z(theta):
    c = np.cos(theta)
    s = np.sin(theta)

    return np.array([
        [c, -s, 0],
        [s,  c, 0],
        [0,  0, 1]
    ])
def transform_point(T, point):
    point_h = np.array([
        point[0],
        point[1],
        point[2],
        1.0
    ])

    result = T @ point_h

    return result[:3]
def visualize_frames(frames):
    fig = plt.figure(figsize=(9, 7))
    ax = fig.add_subplot(111, projection="3d")

    for name, T in frames.items():
        draw_frame(ax, T, name)

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_title("3D Coordinate Transformation Simulator")

    ax.set_box_aspect([1, 1, 1])
    ax.grid(True)

    plt.show()


# Frame A: world/reference frame
T_A = np.eye(4)

# Frame B: translated and rotated relative to A
R_AB = rotation_z(np.radians(90))
T_AB = homogeneous_transform(R_AB, [1, 0, 0])

# Frame C: translated relative to B
T_BC = homogeneous_transform(np.eye(3), [0, 2, 0])

# Convert C into A coordinates
T_AC = T_AB @ T_BC

frames = {
    "A": T_A,
    "B": T_AB,
    "C": T_AC
}

visualize_frames(frames)

import numpy as np
import matplotlib.pyplot as plt

T = homogeneous_transform(
    rotation_z(np.radians(90)),
    [1, 3, 2]
)

point_original = np.array([2, 1, 0])
point_transformed = transform_point(T, point_original)

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection="3d")

ax.scatter(*point_original, label="Original point")
ax.scatter(*point_transformed, label="Transformed point")

ax.plot(
    [point_original[0], point_transformed[0]],
    [point_original[1], point_transformed[1]],
    [point_original[2], point_transformed[2]],
    linestyle="--",
    label="Displacement"
)

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("Point Transformation in 3D")
ax.legend()
ax.set_box_aspect([1, 1, 1])

plt.show()
```

**Output**

```
Transformation from C to A:
[[ 0. -1.  0. -1.]
 [ 1.  0.  0.  0.]
 [ 0.  0.  1.  0.]
 [ 0.  0.  0.  1.]]
Sequential result: [-1.  1.  0.  1.]
Direct result: [-1.  1.  0.  1.]
Inverse transformation:
[[ 0.  1.  0. -2.]
 [-1.  0.  0.  1.]
 [ 0.  0.  1. -3.]
 [ 0.  0.  0.  1.]]
T multiplied by inverse:
[[1. 0. 0. 0.]
 [0. 1. 0. 0.]
 [0. 0. 1. 0.]
 [0. 0. 0. 1.]]
```

**Notes**

- `T_AC` translation is `(−1, 0, 0)`: `Rz(90°)·(0, 2, 0) + (1, 0, 0) = (−2, 0, 0) + (1, 0, 0)`. ✔
- Sequential and direct results match: `p_C = (1, 0, 0)` becomes `(−1, 1, 0)` in frame A.
- Both `assert`s pass, so the composition and inverse are consistent.
- This section **redefines `transform_point`** with the 3D (4×4) version. If you paste every section into one file, this overrides the 2D `transform_point` from [7.1](#71-2d-homogeneous-transforms-and-a-point-plot). Rename one (e.g. `transform_point_2d`) to avoid confusion. Section 7.2 already uses the name `transform_point_3d`.
- The 3D point plot uses `T = Rz(90°), t = (1, 3, 2)` and the point (2, 1, 0), which maps to (0, 5, 2). This is the same kind of calculation as [3D-P4](#3d-p4-3d-homogeneous-transformation).

---

## 7.5 Combining all: the `CoordinateTransform3D` simulator

**What it does.** Wraps the earlier pieces into a class: rotation builders (`Rx`, `Ry`, `Rz`, `rotation`), `make_transform`, `transform_point`, `compose`, `inverse`, a frame registry (`add_frame`), `transform_between` and a 3D `visualize`.

**Key idea.** Every frame is stored relative to the world. The transform between two frames is then

```
T_target←source = inverse(T_world←target) · T_world←source
```

In the example, B is `Rz(90°)` at (1,0,0), C is `Ry(30°)` at (1, 0.5, 0.2), and a point is converted from C to B. This is the only section that is active (not commented out) in `Practice.py`.

```python
#------------------combining all----------------

import numpy as np
import matplotlib.pyplot as plt


class CoordinateTransform3D:

    def __init__(self):
        self.frames = {}

    @staticmethod
    def Rx(angle):
        c, s = np.cos(angle), np.sin(angle)
        return np.array([
            [1, 0, 0],
            [0, c, -s],
            [0, s, c]
        ], dtype=float)

    @staticmethod
    def Ry(angle):
        c, s = np.cos(angle), np.sin(angle)
        return np.array([
            [c, 0, s],
            [0, 1, 0],
            [-s, 0, c]
        ], dtype=float)

    @staticmethod
    def Rz(angle):
        c, s = np.cos(angle), np.sin(angle)
        return np.array([
            [c, -s, 0],
            [s, c, 0],
            [0, 0, 1]
        ], dtype=float)

    @classmethod
    def rotation(cls, rx=0, ry=0, rz=0):
        # X first, then Y, then Z
        return cls.Rz(rz) @ cls.Ry(ry) @ cls.Rx(rx)

    @staticmethod
    def make_transform(R, t):
        T = np.eye(4)
        T[:3, :3] = R
        T[:3, 3] = np.asarray(t, dtype=float)
        return T

    @staticmethod
    def transform_point(T, point):
        p_h = np.append(np.asarray(point, dtype=float), 1.0)
        return (T @ p_h)[:3]

    @staticmethod
    def compose(T_AB, T_BC):
        return T_AB @ T_BC

    @staticmethod
    def inverse(T):
        R = T[:3, :3]
        t = T[:3, 3]

        T_inv = np.eye(4)
        T_inv[:3, :3] = R.T
        T_inv[:3, 3] = -R.T @ t
        return T_inv

    def add_frame(self, name, T):
        self.frames[name] = np.array(T, dtype=float)

    def transform_between(self, target, source):
        """
        Return T_target_source.

        Each stored frame is represented relative to
        the common world frame.
        """
        T_world_target = self.frames[target]
        T_world_source = self.frames[source]

        return (
            self.inverse(T_world_target)
            @ T_world_source
        )

    @staticmethod
    def draw_frame(ax, T, name, length=1.0):
        origin = T[:3, 3]
        R = T[:3, :3]

        colors = ["red", "green", "blue"]

        for i, color in enumerate(colors):
            direction = R[:, i] * length

            ax.quiver(
                *origin,
                *direction,
                color=color,
                arrow_length_ratio=0.15
            )

        ax.text(*origin, name)

    def visualize(self):
        fig = plt.figure(figsize=(9, 7))
        ax = fig.add_subplot(111, projection="3d")

        for name, T in self.frames.items():
            self.draw_frame(ax, T, name)

        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_zlabel("Z")
        ax.set_title("3D Coordinate Transformation Simulator")
        ax.set_box_aspect([1, 1, 1])
        ax.grid(True)
        plt.show()


# -------------------------------
# Create simulator
# -------------------------------

sim = CoordinateTransform3D()

# World frame
T_WA = np.eye(4)

# Frame B relative to world
T_WB = sim.make_transform(
    sim.rotation(rz=np.radians(90)),
    [1, 0, 0]
)

# Frame C relative to world
T_WC = sim.make_transform(
    sim.rotation(ry=np.radians(30)),
    [1, 0.5, 0.2]
)

sim.add_frame("World", T_WA)
sim.add_frame("B", T_WB)
sim.add_frame("C", T_WC)

# Transform a point from C coordinates to B coordinates
T_BC = sim.transform_between("B", "C")

point_C = np.array([0.1, 0.2, 0.3])
point_B = sim.transform_point(T_BC, point_C)

print("T_BC:\n", T_BC)
print("Point in C:", point_C)
print("Same point in B:", point_B)

# Visualize the frames relative to world
sim.visualize()
```

**Output**

```
T_BC:
 [[ 5.30287619e-17  1.00000000e+00  3.06161700e-17  5.00000000e-01]
 [-8.66025404e-01  6.12323400e-17 -5.00000000e-01  0.00000000e+00]
 [-5.00000000e-01  0.00000000e+00  8.66025404e-01  2.00000000e-01]
 [ 0.00000000e+00  0.00000000e+00  0.00000000e+00  1.00000000e+00]]
Point in C: [0.1 0.2 0.3]
Same point in B: [ 0.7        -0.23660254  0.40980762]
```

**Notes**

- `T_BC` here is the transform that takes C-coordinates into B-coordinates, computed via the world frame. The point `(0.1, 0.2, 0.3)` in C becomes `(0.7, −0.2366, 0.4098)` in B.
- Hand check: `p_W = Ry(30°)·p_C + (1, 0.5, 0.2) = (1.2366, 0.7, 0.4098)`. Expressing it in B with `Rz(90°)ᵀ·(p_W − (1, 0, 0))` gives `(0.7, −0.2366, 0.4098)`, the same as the program. This confirms the `inverse(T_WB)·T_WC` rule.
- Unlike the `FrameTree` in 7.3 (a parent/child chain), this class keeps *flat* world-relative frames. It is simpler for two-frame conversion but does not model a hierarchy of attached links.
- Rotation order in `rotation(rx, ry, rz)` is again `Rz·Ry·Rx` (X first), consistent with the rest of the file.

---

## 7.6 Which code supports which guide task

| Guide task | Code in `Practice.py` | Section |
|---|---|---|
| 2D rotation, translation, homogeneous matrix | `rotation_2d`, `transform_2d`, `transform_point` | 7.1 |
| 3D rotations about X, Y, Z; combined rotation | `Rx`, `Ry`, `Rz`, `rotation_rpy` | 7.2 |
| 3D homogeneous transform and its inverse | `transform_3d`, `inverse_transform_3d` | 7.2 |
| DH matrix and forward kinematics | `dh_transform`, `forward_kinematics` | 7.3 |
| Analytical vs DH comparison (Experiment A) | direct vs DH block with `Position error` | 7.3 |
| Frame-tree application (DH-P5) | `FrameTree` | 7.3 |
| Transformation composition and verification | `T_AC = T_AB @ T_BC`, `assert allclose` | 7.4 |
| Camera and inspection chain (case studies) | `homogeneous_transform`, `visualize_frames` | 7.4 |
| Full simulator for sensor-to-frame conversion | `CoordinateTransform3D` | 7.5 |
| Not in `Practice.py` (written in this file) | C1–C8 functions, Experiments A–D, chain-error test | [1.3](#13-code-writing-challenges-c1c8), [Part 4](#part-4-experiments-ad) |

---
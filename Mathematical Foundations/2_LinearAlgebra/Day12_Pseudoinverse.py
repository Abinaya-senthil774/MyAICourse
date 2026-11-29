#Day 12 - Least squares and pseudoinverse
import numpy as np
import matplotlib.pyplot as plt

#PseudoInverse
A = np.array([
    [1, 0, 1],
    [0, 1, 1]
], dtype=float)

b = np.array([2, 3], dtype=float)

A_pinv = np.linalg.pinv(A)

x = A_pinv @ b

print("Pseudoinverse:\n", A_pinv)
print("Minimum norm solution:", x)
print("Verification:", A @ x)
print("Solution norm:", np.linalg.norm(x))

#Least square
A = np.array([
    [0, 1],
    [1, 1],
    [2, 1]
], dtype=float)

b = np.array([1, 2, 2], dtype=float)

# Normal equation
x_normal = np.linalg.solve(A.T @ A, A.T @ b)

# Stable least-squares solver
x_lstsq = np.linalg.lstsq(A, b, rcond=None)[0]

print("Normal equation:", x_normal)
print("Least squares solver:", x_lstsq)

# Generate 20+ robot position measurements along a straight line, introduce random measurement noise, and estimate velocity and initial position using least squares.

import numpy as np
import matplotlib.pyplot as plt

# Reproducibility
np.random.seed(42)

# Theoretical parameters
v_actual = 2.5
c_actual = 1.0

# Generate 30 time observations
t = np.linspace(0, 10, 30)

# Theoretical robot position
d_actual = v_actual * t + c_actual

# Add random measurement noise
noise = np.random.normal(0, 1.0, len(t))
d_measured = d_actual + noise

# Construct the design matrix
A = np.column_stack((t, np.ones(len(t))))

# Least-squares estimation
parameters, residuals, rank, singular_values = np.linalg.lstsq(
    A, d_measured, rcond=None
)

v_estimated, c_estimated = parameters

# Calculate estimation errors
velocity_error = abs(v_estimated - v_actual)
position_error = abs(c_estimated - c_actual)

# Predictions
d_predicted = A @ parameters

# Display results
print("THEORETICAL PARAMETERS")
print("Velocity:", v_actual)
print("Initial Position:", c_actual)

print("\nLEAST SQUARES ESTIMATES")
print("Estimated Velocity:", v_estimated)
print("Estimated Initial Position:", c_estimated)

print("\nESTIMATION ERRORS")
print("Velocity Error:", velocity_error)
print("Position Error:", position_error)

print("\nResidual Norm:",
      np.linalg.norm(d_measured - d_predicted))

# Plot
plt.figure(figsize=(9, 5))

plt.scatter(t, d_measured, label="Noisy Measurements")
plt.plot(t, d_actual, label="Theoretical Motion")
plt.plot(t, d_predicted, '--', label="Least Squares Fit")

plt.xlabel("Time (seconds)")
plt.ylabel("Position (meters)")
plt.title("Robot Straight-Line Motion Estimation")

plt.legend()
plt.grid()
plt.show()

#Underdetermined system

import numpy as np

# Underdetermined matrix
A = np.array([
    [1.0, 1.0, 1.0]
])

b = np.array([6.0])

# Calculate pseudoinverse
A_pinv = np.linalg.pinv(A)

# Minimum norm solution
x_pinv = A_pinv @ b

# Verify solution
b_reconstructed = A @ x_pinv

# Calculate norms
solution_norm = np.linalg.norm(x_pinv)
residual = np.linalg.norm(A @ x_pinv - b)

print("Matrix A:\n", A)
print("Vector b:", b)

print("\nPseudoinverse:\n", A_pinv)

print("\nMinimum Norm Solution:")
print(x_pinv)

print("\nSolution Norm:", solution_norm)

print("\nReconstructed b:", b_reconstructed)

print("\nResidual Error:", residual)

# Compare with other valid solutions
solutions = [
    np.array([6.0, 0.0, 0.0]),
    np.array([3.0, 3.0, 0.0]),
    np.array([2.0, 2.0, 2.0])
]

print("\nCOMPARISON OF VALID SOLUTIONS")

for x in solutions:
    print("Solution:", x)
    print("Norm:", np.linalg.norm(x))
    print("Verification:", A @ x)

# Create a matrix with linearly dependent columns, investigate its rank and singular values, and observe how measurement noise affects the pseudoinverse solution.

import numpy as np
import matplotlib.pyplot as plt

# Rank-deficient matrix
A = np.array([
    [1.0, 2.0, 3.0],
    [2.0, 4.0, 6.0],
    [3.0, 6.0, 9.0]
])

# Actual solution used to generate measurements
x_actual = np.array([1.0, 2.0, 1.0])

# Generate exact measurements
b = A @ x_actual

# Matrix properties
rank = np.linalg.matrix_rank(A)
singular_values = np.linalg.svd(A, compute_uv=False)

print("Matrix A:\n", A)
print("\nRank:", rank)
print("Singular Values:", singular_values)

# Pseudoinverse solution
x_estimated = np.linalg.pinv(A) @ b

print("\nPseudoinverse Solution:", x_estimated)
print("Reconstructed b:", A @ x_estimated)
print("Residual:", np.linalg.norm(A @ x_estimated - b))
print("Solution Norm:", np.linalg.norm(x_estimated))


# Experiment with measurement noise
noise_levels = [0, 0.001, 0.01, 0.1, 1.0]

errors = []

np.random.seed(42)

for noise_level in noise_levels:

    noise = np.random.normal(
        0, noise_level, size=b.shape
    )

    b_noisy = b + noise

    x_noisy = np.linalg.pinv(A) @ b_noisy

    error = np.linalg.norm(x_noisy - x_estimated)

    errors.append(error)

    print("\nNoise Level:", noise_level)
    print("Estimated Solution:", x_noisy)
    print("Residual:", np.linalg.norm(A @ x_noisy - b_noisy))
    print("Solution Change:", error)


# Plot noise sensitivity
plt.figure(figsize=(8, 5))

plt.plot(noise_levels, errors, marker='o')

plt.xlabel("Measurement Noise Standard Deviation")
plt.ylabel("Solution Change")
plt.title("Effect of Measurement Noise on Pseudoinverse Solution")

plt.grid()
plt.show()

# Compare three methods of solving least-squares problems under increasing condition numbers.

import numpy as np
import matplotlib.pyplot as plt

from scipy.linalg import qr, solve_triangular

np.random.seed(42)

# Matrix dimensions
m = 80
n = 10

# Reference solution
x_reference = np.ones(n)

# Generate random orthogonal matrices
U_random, _ = np.linalg.qr(np.random.randn(m, n))
V_random, _ = np.linalg.qr(np.random.randn(n, n))

# Increasing condition numbers
condition_numbers = [
    10, 100, 1000, 10000, 100000, 1000000, 1e8, 1e10, 1e12
]

normal_errors = []
qr_errors = []
svd_errors = []

normal_residuals = []
qr_residuals = []
svd_residuals = []

actual_conditions = []

for condition in condition_numbers:

    # Generate singular values
    singular_values = np.geomspace(1, 1/condition, n)

    # Construct matrix with controlled condition number
    A = U_random @ np.diag(singular_values) @ V_random.T

    # Generate exact observations
    b = A @ x_reference

    actual_conditions.append(np.linalg.cond(A))

    # --------------------------------
    # 1. NORMAL EQUATIONS
    # --------------------------------

    try:
        x_normal = np.linalg.solve(
            A.T @ A,
            A.T @ b
        )
    except np.linalg.LinAlgError:
        x_normal = np.full(n, np.nan)

    # --------------------------------
    # 2. QR METHOD
    # --------------------------------

    Q, R = qr(A, mode='economic')

    x_qr = solve_triangular(
        R,
        Q.T @ b
    )

    # --------------------------------
    # 3. SVD METHOD
    # --------------------------------

    x_svd = np.linalg.lstsq(
        A, b, rcond=None
    )[0]

    # --------------------------------
    # CALCULATE ERRORS
    # --------------------------------

    normal_errors.append(
        np.linalg.norm(x_normal - x_reference)
    )

    qr_errors.append(
        np.linalg.norm(x_qr - x_reference)
    )

    svd_errors.append(
        np.linalg.norm(x_svd - x_reference)
    )

    normal_residuals.append(
        np.linalg.norm(A @ x_normal - b)
    )

    qr_residuals.append(
        np.linalg.norm(A @ x_qr - b)
    )

    svd_residuals.append(
        np.linalg.norm(A @ x_svd - b)
    )


# --------------------------------
# DISPLAY RESULTS
# --------------------------------

print("CONDITION NUMBER EXPERIMENT")

print("\nCondition | Normal Error | QR Error | SVD Error")

for i in range(len(condition_numbers)):

    print(
        f"{actual_conditions[i]:.2e} | "
        f"{normal_errors[i]:.2e} | "
        f"{qr_errors[i]:.2e} | "
        f"{svd_errors[i]:.2e}"
    )


# --------------------------------
# PLOT SOLUTION ERRORS
# --------------------------------

plt.figure(figsize=(9, 5))

plt.loglog(actual_conditions, normal_errors,
           marker='o', label="Normal Equations")

plt.loglog(actual_conditions, qr_errors,
           marker='s', label="QR")

plt.loglog(actual_conditions, svd_errors,
           marker='^', label="SVD")

plt.xlabel("Condition Number")
plt.ylabel("Solution Error")

plt.title("Numerical Stability Comparison")
plt.legend()
plt.grid(True, which="both")

plt.show()


# --------------------------------
# PLOT RESIDUAL ERRORS
# --------------------------------

plt.figure(figsize=(9, 5))

plt.loglog(actual_conditions, normal_residuals,
           marker='o', label="Normal Equations")

plt.loglog(actual_conditions, qr_residuals,
           marker='s', label="QR")

plt.loglog(actual_conditions, svd_residuals,
           marker='^', label="SVD")

plt.xlabel("Condition Number")
plt.ylabel("Residual Error")

plt.title("Residual Error Comparison")
plt.legend()
plt.grid(True, which="both")

plt.show()

# Robotics implementation: Jacobian-based inverse kinematics

import numpy as np
import matplotlib.pyplot as plt

# --------------------------------
# 1. ROBOT PARAMETERS
# --------------------------------

L = np.array([1.0, 1.0, 1.0])

# Desired end-effector velocity
desired_velocity = np.array([0.0, 0.05])


# --------------------------------
# 2. FORWARD KINEMATICS
# --------------------------------

def forward_kinematics(q):

    angles = np.cumsum(q)

    x = np.sum(L * np.cos(angles))
    y = np.sum(L * np.sin(angles))

    return np.array([x, y])


# --------------------------------
# 3. JACOBIAN CALCULATION
# --------------------------------

def calculate_jacobian(q):

    angles = np.cumsum(q)

    J = np.zeros((2, 3))

    for i in range(3):

        J[0, i] = -np.sum(
            L[i:] * np.sin(angles[i:])
        )

        J[1, i] = np.sum(
            L[i:] * np.cos(angles[i:])
        )

    return J


# --------------------------------
# 4. PSEUDOINVERSE SOLVER
# --------------------------------

def calculate_joint_velocity(q, velocity):

    J = calculate_jacobian(q)

    J_pinv = np.linalg.pinv(J)

    q_dot = J_pinv @ velocity

    return q_dot, J


# --------------------------------
# 5. TEST CONFIGURATIONS
# --------------------------------

configurations = {

    "Redundant Configuration":
        np.array([0.5, -0.7, 0.4]),

    "Near Singular Configuration":
        np.array([0.03, -0.02, 0.01]),

    "Exactly Singular Configuration":
        np.array([0.0, 0.0, 0.0])
}


# --------------------------------
# 6. CALCULATE JOINT VELOCITIES
# --------------------------------

for name, q in configurations.items():

    q_dot, J = calculate_joint_velocity(
        q, desired_velocity
    )

    singular_values = np.linalg.svd(
        J, compute_uv=False
    )

    actual_velocity = J @ q_dot

    print("\n", "=" * 50)
    print(name)

    print("\nJacobian:\n", J)

    print("\nSingular Values:")
    print(singular_values)

    print("\nMatrix Rank:")
    print(np.linalg.matrix_rank(J))

    print("\nJoint Velocities:")
    print(q_dot)

    print("\nJoint Velocity Norm:")
    print(np.linalg.norm(q_dot))

    print("\nDesired End Effector Velocity:")
    print(desired_velocity)

    print("\nActual End Effector Velocity:")
    print(actual_velocity)

    print("\nVelocity Tracking Error:")
    print(np.linalg.norm(
        actual_velocity - desired_velocity
    ))


# --------------------------------
# 7. SIMULATE END EFFECTOR MOTION
# --------------------------------

dt = 0.002
simulation_time = 1.0

steps = int(simulation_time / dt)

trajectories = {}

for name, initial_q in configurations.items():

    q = initial_q.copy()

    positions = []

    for step in range(steps):

        # Current end-effector position
        position = forward_kinematics(q)

        positions.append(position)

        # Calculate joint velocity
        q_dot, J = calculate_joint_velocity(
            q, desired_velocity
        )

        # Update joint positions
        q = q + q_dot * dt

    trajectories[name] = np.array(positions)


# --------------------------------
# 8. PLOT END EFFECTOR TRAJECTORIES
# --------------------------------

plt.figure(figsize=(9, 6))

for name, trajectory in trajectories.items():

    plt.plot(
        trajectory[:, 0],
        trajectory[:, 1],
        label=name
    )

# Desired trajectory from redundant configuration
start_position = forward_kinematics(
    configurations["Redundant Configuration"]
)

time = np.linspace(0, simulation_time, steps)

desired_x = (
    start_position[0]
    + desired_velocity[0] * time
)

desired_y = (
    start_position[1]
    + desired_velocity[1] * time
)

plt.plot(
    desired_x,
    desired_y,
    'k--',
    label="Desired Trajectory"
)

plt.xlabel("End Effector X Position")
plt.ylabel("End Effector Y Position")

plt.title("Jacobian-Based Inverse Kinematics")

plt.legend()
plt.grid()
plt.axis("equal")
plt.show()

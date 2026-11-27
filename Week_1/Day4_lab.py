#Day 4- Plotting and interpreting motion graphs
import numpy as np
import matplotlib.pyplot as plt

def plot_motion_graphs():
    t = np.linspace(0, 10, 100)

    position = 2*t**2 + 3*t
    velocity = 4*t + 3
    acceleration = np.full_like(t, 4)

    plt.figure(figsize=(10, 8))

    plt.subplot(3, 1, 1)
    plt.plot(t, position)
    plt.ylabel("Position (m)")
    plt.title("Robot Motion Analysis")
    plt.grid()

    plt.subplot(3, 1, 2)
    plt.plot(t, velocity)
    plt.ylabel("Velocity (m/s)")
    plt.grid()

    plt.subplot(3, 1, 3)
    plt.plot(t, acceleration)
    plt.xlabel("Time (s)")
    plt.ylabel("Acceleration (m/s²)")
    plt.grid()

    plt.tight_layout()
    plt.show()

#plot a robot's 2D trajectory
def plot_robot_trajectory():
    t = np.linspace(0, 10, 100)
    x = t
    y = t**2

    plt.figure(figsize=(8, 6))
    plt.plot(x, y)
    plt.title("Robot 2D Trajectory")
    plt.scatter(x[0], y[0], color='green', label='Start')
    plt.scatter(x[-1], y[-1], color='red', label='End')
    plt.xlabel("X Position (m)")
    plt.ylabel("Y Position (m)")
    plt.grid()
    plt.axis('equal')
    plt.show() 

#plot_robot_trajectory()

#visualizing the robot's motion in 3D space
def plot_robot_3D_motion():
    from mpl_toolkits.mplot3d import Axes3D

    t = np.linspace(0, 10, 100)
    x = t
    y = t**2
    z = 3+ 6*t**2+t**3

    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    ax.plot(x, y, z)
    ax.set_title("Robot 3D Motion")
    ax.set_xlabel("X Position (m)")
    ax.set_ylabel("Y Position (m)")
    ax.set_zlabel("Z Position (m)")
    plt.show()
#plot_robot_3D_motion()

#visualize an optimization problem in 3D space
def plot_optimization_surface():
    from mpl_toolkits.mplot3d import Axes3D

    x = np.linspace(-5, 5, 100)
    y = np.linspace(-5, 5, 100)
    X, Y = np.meshgrid(x, y)
    Z = 5*X**2 + 6*Y**2

    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
    ax.set_title("Optimization Surface")
    ax.set_xlabel("X-axis")
    ax.set_ylabel("Y-axis")
    ax.set_zlabel("Z-axis (Objective Function Value)")
    plt.show()
#plot_optimization_surface()

import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 10, 100)

robot_A = 2*t
robot_B = 0.2*t**2

plt.plot(t, robot_A, label="Robot A: Constant velocity")
plt.plot(t, robot_B, label="Robot B: Constant acceleration")

plt.xlabel("Time (s)")
plt.ylabel("Distance (m)")
plt.title("Comparison of Robot Motion")

plt.legend()
plt.grid()

plt.show()
# -----------2D----------------
'''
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
'''
#-----------3D----------------
'''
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
'''
#-----------DH----------------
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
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
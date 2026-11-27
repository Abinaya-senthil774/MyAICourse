#Day 6 implementing matrices and vectors in robotic arm design
from unittest import result

import numpy as np

# implement vector normalization
v = np.array([3, 4, 0])
def normalize_vector(v):
    norm = np.linalg.norm(v)
    if norm == 0:
        return v
    return v / norm
normalized_v = normalize_vector(v)
print("Original vector:", v)
print("Normalized vector:", normalized_v)

# vector projections
u = np.array([1, 0, 0])
v = np.array([3, 4, 0])
def project_vector(u, v):
    u_norm = normalize_vector(u)
    projection = np.dot(v, u_norm) * u_norm
    return projection

projected_v = project_vector(u, v)
print("Vector u:", u)
print("Vector v:", v)
print("Projection of v onto u:", projected_v)

# linear dependence and independence check
def check_linear_dependence(vectors):
    matrix = np.column_stack(vectors)
    rank = np.linalg.matrix_rank(matrix)
    print("Matrix formed by vectors:\n", matrix)
    print("Rank of the matrix:", rank)
    if rank < len(vectors):
        return True  # linearly dependent
    else:
        return False  # linearly independent
vectors = [np.array([1, 2, 3]), np.array([2, 4, 6]), np.array([3, 6, 9])]
is_dependent = check_linear_dependence(vectors)
print("Vectors:", vectors)
print("Are the vectors dependant? ", is_dependent)

#create different types of matrices
identity_matrix = np.eye(3)
zero_matrix = np.zeros((3, 3))
square_matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
transpose_matrix = square_matrix.T
print("Identity Matrix:\n", identity_matrix)
print("Zero Matrix:\n", zero_matrix)
print("Square Matrix:\n", square_matrix)
print("Transpose of Square Matrix:\n", transpose_matrix)

#Perform matrix multiplication
def matrix_multiplication(A, B):
    result = np.zeros((A.shape[0], B.shape[1]))  # Initialize result matrix with zeros
    for i in range(A.shape[0]):
        for j in range(B.shape[1]):
            sum_product = 0
            for k in range(A.shape[1]):
                sum_product += A[i, k] * B[k, j]
            result[i, j] = sum_product
    return result
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
result = matrix_multiplication(A, B)
print("Matrix A:\n", A)
print("Matrix B:\n", B)
print("Product of A and B:\n", result)

#create 2d and 3d rotational matrices
def rotation_matrix_2d(theta):
    return np.array([[np.cos(theta), -np.sin(theta)],
                     [np.sin(theta), np.cos(theta)]])
def rotation_matrix_3d(axis, theta):
    axis = normalize_vector(axis)
    a = np.cos(theta / 2.0)
    b, c, d = -axis * np.sin(theta / 2.0)
    return np.array([[a*a + b*b - c*c - d*d, 2*(b*c - a*d), 2*(b*d + a*c)],
                     [2*(b*c + a*d), a*a + c*c - b*b - d*d, 2*(c*d - a*b)],
                     [2*(b*d - a*c), 2*(c*d + a*b), a*a + d*d - b*b - c*c]])

theta_2d = np.radians(45)
rotation_2d = rotation_matrix_2d(theta_2d)
print("2D Rotation Matrix for 45 degrees:\n", rotation_2d)
rotation_axis = np.array([0, 0, 1])  # Rotate around z-axis
theta_3d = np.radians(45)
rotation_3d = rotation_matrix_3d(rotation_axis, theta_3d)
print("3D Rotation Matrix for 45 degrees around z-axis:\n", rotation_3d)

#Rotate a robot position by multiple angles
def rotate_robot_position(position, angles):
    for angle in angles:
        rotation_mat = rotation_matrix_2d(np.radians(angle))
        position = np.dot(rotation_mat, position)
    return position

#implement a simple neural network linear layer using numpy
def linear_layer(input_vector, weights, bias):
    return np.dot(weights, input_vector) + bias
input_vector = np.array([1.0, 2.0])
weights = np.array([[0.5, -0.2], [0.3, 0.8]])
bias = np.array([0.1, -0.1])
output_vector = linear_layer(input_vector, weights, bias)
print("Input Vector:", input_vector)
print("output Vector after Linear Layer:", output_vector)
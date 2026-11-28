#Day 8 - Eigenvalues and Eigenvectors, SVD, PCA, Orthogonality and Diagonalization
import numpy as np
import matplotlib.pyplot as plt

#vector spaces and orthogonality
A = np.array([1,0])
B = np.array([0,1])
def check_orthogonality(A, B):
    dot_product = np.dot(A, B)
    if dot_product == 0:
        return True  # A and B are orthogonal
    else:
        return False  # A and B are not orthogonal
are_orthogonal = check_orthogonality(A, B)
print("Are A and B orthogonal?", are_orthogonal)
def check_orthonormality(A, B):
    norm_A = np.linalg.norm(A)
    norm_B = np.linalg.norm(B)
    print("Norm of A:", norm_A)
    print("Norm of B:", norm_B)
    if norm_A == 1 and norm_B == 1:
        return True  # A and B are orthonormal
    else:
        return False  # A and B are not orthonormal
print("Are A and B orthonormal?", check_orthonormality(A, B))

#Calculate Eigenvalues and Eigenvectors
A = np.array([[4, -2], [1, 1]])
eigenvalues, eigenvectors = np.linalg.eig(A)
print("Eigenvalues of A:", eigenvalues)
print("Eigenvectors of A:\n", eigenvectors)
#verify the eigenvalue equation Av = λv
for i in range(len(eigenvalues)):
    v = eigenvectors[:, i]
    lambda_v = eigenvalues[i] *v
    Av = A @ v
    print(f"Eigenvalue {eigenvalues[i]}: Av = {Av}, λv = {lambda_v}, Av - λv = {Av - lambda_v}")
#visualize eigenvectors and eigenvalues
''' 
A = np.array([[4, -2], [1, 1]])
values, vectors = np.linalg.eig(A)
for i in range(2):
    v = vectors[:, i] # get the eigenvector
    plt.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1, color=['r','b'][i], label=f'Eigenvector {i+1}')
plt.xlim(-3, 3) 
plt.ylim(-3, 3)
plt.legend()
plt.show()
'''

#Singular Value Decomposition (SVD)
A = np.array([[3, 1], [1, 3], [1, 1]], dtype=float)
U, s, Vt = np.linalg.svd(A)
print("U:\n", U)
print("Singular values:\n", s)
print("V transpose:\n", Vt)
#reconstruct the original matrix A from its SVD components
sigma = np.zeros((U.shape[0], Vt.shape[0]))
for i in range(len(s)):
    sigma[i, i] = s[i] 
A_reconstructed = U @ sigma @ Vt
print("Reconstructed A:\n", A_reconstructed)
print("Original A:\n", A)
#Reconstructed matrix - It is a matrix that is obtained by multiplying the U, Sigma, and Vt matrices from the SVD decomposition. The reconstructed matrix should be equal to the original matrix A if the SVD decomposition was done correctly.

#Principal Component Analysis (PCA) using scikit-learn
from sklearn.decomposition import PCA

np.random.seed(42)
x = np.random.rand(100, 3)  # 100 samples, 3 features
y= 2*x+ np.random.rand(100, 3) * 0.1  # Add some noise
data = np.hstack((x, y))  # Combine x and y into a single dataset
pca = PCA(n_components = 2)
transformed = pca.fit_transform(data)
print("explained variance ratio")
print(pca.explained_variance_ratio_)
plt.scatter(data[:,0], data[:,-1])
plt.xlabel("principal component 1")
plt.ylabel("principal component 2")
plt.title("PCA transformed data")
plt.grid()
plt.show()

A = np.array([[2,1], [3,1]])
diagnol = np.linalg.diagonal(A)
print(diagnol)

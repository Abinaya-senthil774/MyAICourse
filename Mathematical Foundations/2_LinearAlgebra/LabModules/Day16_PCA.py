# Day 16 - PCA (Principal Component Analysis)

# PCA from scratch using eigenvalue decomposition
import numpy as np

def pca_from_scratch(X, n_components):
    """
    X: observations x features
    """
    X = np.asarray(X, dtype=float)

    if X.ndim != 2:
        raise ValueError("X must be a 2D matrix")

    n, d = X.shape

    if not 1 <= n_components <= min(n, d):
        raise ValueError("Invalid number of components")

    # 1. Mean-centre the data
    mean = X.mean(axis=0)
    X_centered = X - mean

    # 2. Covariance matrix
    covariance = (
        X_centered.T @ X_centered
    ) / (n - 1)

    # 3. Eigenvalue decomposition
    eigenvalues, eigenvectors = np.linalg.eigh(covariance)

    # 4. Sort in descending order
    order = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[order]
    eigenvectors = eigenvectors[:, order]

    # 5. Select principal directions
    W = eigenvectors[:, :n_components] # [:, n_components] means we are taking the first n_components columns of the eigenvectors matrix, which correspond to the principal components with the largest eigenvalues. This is because the eigenvalues represents the amount of variance captured by each principal component.
    
    # 6. Project data
    scores = X_centered @ W

    # 7. Explained variance ratio
    total = eigenvalues.sum()
    explained_ratio = eigenvalues / total

    # 8. Reconstruct data
    reconstructed = scores @ W.T + mean

    return {
        "mean": mean,
        "covariance": covariance,
        "eigenvalues": eigenvalues,
        "components": W,
        "scores": scores,
        "explained_variance_ratio": explained_ratio,
        "reconstructed": reconstructed
    }


X = np.array([
    [2, 1],
    [3, 2],
    [4, 3],
    [5, 4]
], dtype=float)

result = pca_from_scratch(X, n_components=1)

print("Eigenvalues:", result["eigenvalues"])
print("Components:\n", result["components"])
print("Scores:\n", result["scores"])
print("Explained variance:", result["explained_variance_ratio"])
print("Reconstruction:\n", result["reconstructed"])

# Implement PCA using SVD
import numpy as np

def pca_using_svd(X, n_components):
    X = np.asarray(X, dtype=float)

    mean = X.mean(axis=0)
    Xc = X - mean

    U, s, VT = np.linalg.svd(
        Xc,
        full_matrices=False
    )

    components = VT[:n_components].T
    scores = Xc @ components

    eigenvalues = (s ** 2) / (X.shape[0] - 1)
    explained_ratio = eigenvalues / eigenvalues.sum()

    reconstructed = scores @ components.T + mean

    return (
        components,
        scores,
        eigenvalues,
        explained_ratio,
        reconstructed
    )
#Comparing PCA from eigenvalue decomposition and PCA from SVD
X = np.random.default_rng(42).normal(size=(100, 5))

a = pca_from_scratch(X, 3)
b = pca_using_svd(X, 3)

print("Eigenvalue method variance:")
print(a["explained_variance_ratio"][:3])

print("SVD method variance:")
print(b[3][:3])

print("Eigenvalue reconstruction error:")
print(np.linalg.norm(
    X - a["reconstructed"], ord="fro"
))

print("SVD reconstruction error:")
print(np.linalg.norm(
    X - b[4], ord="fro"
))

#PCA usinf Scikit-learn
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(10)
X = rng.normal(size = (1000, 10))
X_train, X_test = train_test_split(
    X,
    test_size=0.2,
    random_state=42
)

model1 = make_pipeline(
    StandardScaler(),
    PCA(n_components=0.95)
)

model2 = make_pipeline(
    StandardScaler(),
    PCA(n_components=0.90)
)

model3 = make_pipeline(
    StandardScaler(),
    PCA(n_components=0.85)
)

X_train_reduced1 = model1.fit_transform(X_train)
X_test_reduced1 = model1.transform(X_test)
X_train_reduced2 = model2.fit_transform(X_train)
X_test_reduced2 = model2.transform(X_test)
X_train_reduced3 = model3.fit_transform(X_train)
X_test_reduced3 = model3.transform(X_test)

pca1 = model1.named_steps["pca"]
pca2 = model2.named_steps["pca"]
pca3 = model3.named_steps["pca"]

print("Original features:", X.shape[1])
print("Reduced features for 0.95 variance:", X_train_reduced1.shape[1])
print("Reduced features for 0.90 variance:", X_train_reduced2.shape[1])
print("Reduced features for 0.85 variance:", X_train_reduced3.shape[1])

print("Explained variance for 0.95 variance:", pca1.explained_variance_ratio_)
print("Explained variance for 0.90 variance:", pca2.explained_variance_ratio_)
print("Explained variance for 0.85 variance:", pca3.explained_variance_ratio_)

print("Cumulative variance for 0.95 variance:", pca1.explained_variance_ratio_.sum())
print("Cumulative variance for 0.90 variance:", pca2.explained_variance_ratio_.sum())
print("Cumulative variance for 0.85 variance:", pca3.explained_variance_ratio_.sum())

#PCA on syntetic robotics data
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

rng = np.random.default_rng(42)

# Generate correlated 2D observations
t = np.linspace(-5, 5, 300)

X = np.column_stack([
    t + rng.normal(0, 0.5, 300),
    2 * t + rng.normal(0, 0.5, 300)
])

# Centre data
Xc = X - X.mean(axis=0)

# PCA
pca = PCA(n_components=2)
Z = pca.fit_transform(X)

# Plot original data
plt.figure()
plt.scatter(X[:, 0], X[:, 1], alpha=0.5)
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.title("Original correlated dataset")
plt.axis("equal")
plt.show()

# Plot transformed data
plt.figure()
plt.scatter(Z[:, 0], Z[:, 1], alpha=0.5)
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("PCA-transformed dataset")
plt.axis("equal")
plt.show()

print("Explained variance ratio:",
      pca.explained_variance_ratio_)
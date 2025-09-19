import numpy as np

# Création d'un tableau 2D (matrice)
A = np.array([[1, 2, 3],
              [4, 5, 6]])

B = np.array([[7, 8, 9],
              [10, 11, 12]])

# Addition élément par élément
C = A + B
print("Addition :\n", C)

# Multiplication élément par élément
D = A * B
print("Multiplication élément par élément :\n", D)

# Produit matriciel
E = np.dot(A, B.T)  # ou A @ B.T
print("Produit matriciel :\n", E)

# Moyenne des éléments
print("Moyenne de A :", np.mean(A))


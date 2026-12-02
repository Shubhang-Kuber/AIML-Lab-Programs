import numpy as np, pandas as pd, matplotlib.pyplot as plt
df = pd.read_csv("../Dataset/iris_csv (1).csv")
X = df.iloc[:, 2:4].values
k = int(input("Enter k: "))
C = X[::len(X) // k][:k]
for i in range(100):
    labels = np.argmin(((X[:, None] - C)**2).sum(2), axis=1)
    C = np.array([X[labels == j].mean(0) for j in range(k)])
print("Centroids:\n", C)
plt.scatter(X[:, 0], X[:, 1], c=labels)
plt.scatter(C[:, 0], C[:, 1], marker="x", c="black")
plt.show()

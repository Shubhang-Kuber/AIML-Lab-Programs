import numpy as np, pandas as pd
df = pd.read_csv("../Dataset/iris_csv (1).csv")
X, y = df.iloc[:, :4].values.astype(float), (df.iloc[:, 4] == "Iris-virginica").values
sig = lambda z: 1 / (1 + np.exp(-z))
w, b = np.zeros(4), 0
for i in range(1000):
    p = sig(X @ w + b)
    w -= 0.1 * X.T @ (p - y) / len(X)
    b -= 0.1 * np.mean(p - y)
x = np.array(input("Enter 4 features: ").split(), float)
p = sig(x @ w + b)
print("Probability:", p)
print("Predicted:", "Virginica" if p > 0.5 else "Not Virginica")

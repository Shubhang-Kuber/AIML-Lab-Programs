import numpy as np, pandas as pd
df = pd.read_csv("../Dataset/iris_csv (1).csv")
X, y = df.iloc[:, :4].values.astype(float), df.iloc[:, 4].values
x = np.array(input("Enter 4 features: ").split(), float)
scores = {}
for c in np.unique(y):
    Xc = X[y == c]
    m, v = Xc.mean(0), Xc.var(0)
    scores[c] = np.log(len(Xc) / len(X)) - np.sum(np.log(v) / 2 + (x - m)**2 / (2 * v))
print("Predicted:", max(scores, key=scores.get))

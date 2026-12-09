import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data = pd.read_csv("dataset.csv")
print("Columns:", data.columns.tolist())

# Last column eh Result, First column eh Index - peru tho pani ledhu
X = data.iloc[:, 1:-1]
y = data.iloc[:, -1]

model = RandomForestClassifier(n_estimators=100)
model.fit(X, y)
pickle.dump(model, open("model.pkl", "wb"))
print("Model Trained! Accuracy:", model.score(X, y))

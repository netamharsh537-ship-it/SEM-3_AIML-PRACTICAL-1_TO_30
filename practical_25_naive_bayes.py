# Practical 25: Naive Bayes classifier
from sklearn.naive_bayes import GaussianNB

# [study hours, attendance]
X = [[1, 50], [2, 55], [3, 60], [4, 65], [5, 75], [6, 80], [7, 85], [8, 90]]
y = ["Fail"] * 4 + ["Pass"] * 4

model = GaussianNB().fit(X, y)
print("Prediction:", model.predict([[6, 70]])[0])

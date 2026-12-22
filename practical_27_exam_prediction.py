# Practical 27: Predict exam result from attendance and internal marks
from sklearn.linear_model import LogisticRegression

X = [[40, 8], [50, 10], [55, 12], [60, 11], [70, 18], [75, 20], [85, 24], [90, 27]]
y = [0, 0, 0, 0, 1, 1, 1, 1]
model = LogisticRegression(max_iter=1000).fit(X, y)

att = float(input("Attendance %: "))
marks = float(input("Internal marks (out of 30): "))
print("Result:", "Pass" if model.predict([[att, marks]])[0] else "Fail")

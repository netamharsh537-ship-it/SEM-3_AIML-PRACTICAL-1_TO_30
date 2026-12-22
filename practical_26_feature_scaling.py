# Practical 26: Min-Max Scaling and Standardization
from sklearn.preprocessing import MinMaxScaler, StandardScaler

data = [[18, 15000], [22, 25000], [30, 40000], [45, 70000], [60, 90000]]
print("Min-Max:\n", MinMaxScaler().fit_transform(data).round(3))
print("Standardized:\n", StandardScaler().fit_transform(data).round(3))

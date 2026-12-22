# Practical 30: Distance-based loan classifier
from math import dist

# (income in thousands, credit score, decision)
data = [(20, 500, "Rejected"), (25, 550, "Rejected"), (30, 580, "Rejected"),
        (50, 700, "Approved"), (60, 720, "Approved"), (80, 780, "Approved")]

def scale(income, credit):
    return (income / 100, (credit - 300) / 600)

income = float(input("Income (thousands): "))
credit = float(input("Credit score: "))
point = scale(income, credit)
near = sorted(data, key=lambda r: dist(point, scale(r[0], r[1])))[:3]
labels = [r[2] for r in near]
print("Loan", max(set(labels), key=labels.count))

# Practical 28: Bias-Variance tradeoff
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_classification(n_samples=300, flip_y=0.15, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=1)

for depth in [1, 3, 5, 10, None]:
    m = DecisionTreeClassifier(max_depth=depth, random_state=1).fit(Xtr, ytr)
    print(f"Depth {depth}: train={m.score(Xtr, ytr):.2f} test={m.score(Xte, yte):.2f}")

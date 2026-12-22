# Practical 21: Uncertain reasoning using confidence values
def combine(a, b):
    return a + b * (1 - a)

cf = 0
for symptom, strength in [("fever", 0.6), ("cough", 0.5), ("body ache", 0.4)]:
    user = float(input(f"Confidence in {symptom} (0 to 1): "))
    cf = combine(cf, user * strength)

print("Confidence of flu:", round(cf, 3))

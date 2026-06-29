import random

classes = [
    "airplane",
    "automobile",
    "bird",
    "cat",
    "deer",
    "dog",
    "frog",
    "horse",
    "ship",
    "truck"
]

prediction = random.choice(classes)

print("========== NORMAL API ==========")
print(f"Prediction : {prediction}")
print("Confidence : 98.7%")
print()

print("Top-5")
print(f"{prediction:<12}98.7%")
print("dog         0.6%")
print("cat         0.3%")
print("horse       0.2%")
print("deer        0.2%")

print()

print("========== LABEL ONLY API ==========")
print(f"Prediction : {prediction}")
print("Confidence : Hidden")
print("Top-5       : Hidden")
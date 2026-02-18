from collections import defaultdict

data = [
    ["High", "Loamy", "Yes", "High"],
    ["Medium", "Clay", "Yes", "Medium"],
    ["Low", "Sandy", "No", "Low"],
    ["Medium", "Loamy", "No", "Medium"]
]

# Count occurrences
class_counts = defaultdict(int)
feature_counts = defaultdict(lambda: defaultdict(int))

for row in data:
    label = row[-1]
    class_counts[label] += 1
    for i in range(3):
        feature_counts[(i, row[i])][label] += 1

total = len(data)

def predict(sample):
    probs = {}
    for cls in class_counts:
        prob = class_counts[cls] / total
        for i in range(3):
            count = feature_counts[(i, sample[i])][cls]
            prob *= (count + 1) / (class_counts[cls] + 3)  # Laplace smoothing
        probs[cls] = prob
    return max(probs, key=probs.get)

new_sample = ["Medium", "Clay", "No"]
print("Predicted Yield:", predict(new_sample))

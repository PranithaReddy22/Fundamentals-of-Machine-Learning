import math
from collections import Counter

data = [
    ["High", "Loamy", "Yes", "High"],
    ["Medium", "Clay", "Yes", "Medium"],
    ["Low", "Sandy", "No", "Low"],
    ["Medium", "Loamy", "No", "Medium"]
]

features = ["Rainfall", "SoilType", "Fertilizer"]

def entropy(labels):
    total = len(labels)
    counts = Counter(labels)
    ent = 0
    for c in counts.values():
        p = c / total
        ent -= p * math.log2(p)
    return ent

def information_gain(data, feature_index):
    total_entropy = entropy([row[-1] for row in data])
    values = set(row[feature_index] for row in data)
    weighted_entropy = 0

    for v in values:
        subset = [row for row in data if row[feature_index] == v]
        labels = [row[-1] for row in subset]
        weighted_entropy += (len(subset) / len(data)) * entropy(labels)

    return total_entropy - weighted_entropy

# Compute information gain
for i in range(len(features)):
    ig = information_gain(data, i)
    print(f"Information Gain for {features[i]}: {ig:.3f}")

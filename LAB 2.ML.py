import math

data = [
    ["High", "Loamy", "Yes", "High"],
    ["Medium", "Clay", "Yes", "Medium"],
    ["Low", "Sandy", "No", "Low"],
    ["Medium", "Loamy", "No", "Medium"]
]

# Encoding
rainfall = {"Low":1, "Medium":2, "High":3}
soil = {"Sandy":1, "Clay":2, "Loamy":3}
fert = {"No":0, "Yes":1}

def encode(row):
    return [
        rainfall[row[0]],
        soil[row[1]],
        fert[row[2]],
        row[3]
    ]

encoded_data = [encode(row) for row in data]

def distance(a, b):
    return math.sqrt(sum((a[i] - b[i])**2 for i in range(3)))

# New input
new = ["Medium", "Clay", "No"]
new_encoded = [rainfall[new[0]], soil[new[1]], fert[new[2]]]

distances = []
for row in encoded_data:
    d = distance(row, new_encoded)
    distances.append((d, row[3]))

# Sort and pick k=3
distances.sort()
k = 3
neighbors = distances[:k]

# Majority vote
votes = {}
for _, label in neighbors:
    votes[label] = votes.get(label, 0) + 1

prediction = max(votes, key=votes.get)
print("Predicted Yield:", prediction)

from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression

data = [
    ["High", "Loamy", "Yes", "High"],
    ["Medium", "Clay", "Yes", "Medium"],
    ["Low", "Sandy", "No", "Low"],
    ["Medium", "Loamy", "No", "Medium"]
]

X = [row[:-1] for row in data]
y = [row[-1] for row in data]

# Encode features
encoders = [LabelEncoder() for _ in range(3)]
X_encoded = []

for i in range(3):
    column = [row[i] for row in X]
    enc = encoders[i]
    X_encoded.append(enc.fit_transform(column))

X_encoded = list(zip(*X_encoded))

# Encode labels
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Train model
model = LogisticRegression()
model.fit(X_encoded, y_encoded)

# Predict new sample
new = ["Medium", "Clay", "No"]
new_encoded = [encoders[i].transform([new[i]])[0] for i in range(3)]

prediction = model.predict([new_encoded])
print("Predicted Yield:", label_encoder.inverse_transform(prediction)[0])

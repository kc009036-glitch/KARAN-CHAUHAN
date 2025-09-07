# Pollution Hotspot Detection (60% Version)
# Author: Your Name
# ------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

# 1. Create Sample Data (for demo)
data = {
    'city': ['Delhi','Mumbai','Chennai','Kolkata','Bengaluru','Lucknow','Patna','Kanpur'],
    'lat': [28.6, 19.0, 13.0, 22.5, 12.9, 26.8, 25.6, 26.5],
    'lon': [77.2, 72.8, 80.2, 88.3, 77.6, 80.9, 85.1, 80.3],
    'PM2.5': [180, 95, 60, 130, 85, 200, 250, 170],
    'PM10': [250, 150, 110, 180, 140, 280, 300, 200],
    'AQI': [220, 140, 90, 160, 120, 250, 310, 200]
}

df = pd.DataFrame(data)

# 2. Define Hotspots (AQI > 150)
df['hotspot'] = (df['AQI'] > 150).astype(int)

print("Dataset:")
print(df)

# 3. Visualization (Scatter Plot of Hotspots)
plt.figure(figsize=(8,6))
colors = df['hotspot'].map({1:'red', 0:'green'})

plt.scatter(df['lon'], df['lat'], c=colors, s=200, alpha=0.6, edgecolors="black")
for i, row in df.iterrows():
    plt.text(row['lon']+0.1, row['lat']+0.1, row['city'], fontsize=9)

plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("Pollution Hotspot Detection (Scatter Plot)")
plt.show()

# 4. Train a Simple ML Model (Logistic Regression)
X = df[['PM2.5','PM10']]   # features
y = df['hotspot']          # target

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("\n🔹 ML Model Performance (Logistic Regression):")
print(classification_report(y_test, y_pred))

# 5. Extra Visualization: AQI Bar Plot
plt.figure(figsize=(8,5))
bars = plt.bar(df['city'], df['AQI'], color=df['hotspot'].map({1:'red', 0:'green'}))
plt.axhline(y=150, color='blue', linestyle='--', label="Safe Limit")
plt.title("AQI Comparison of Cities")
plt.xlabel("City")
plt.ylabel("AQI")
plt.legend()
plt.show()


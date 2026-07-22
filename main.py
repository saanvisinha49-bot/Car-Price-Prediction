
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

df = pd.read_csv("car data.csv")

print("===== First 5 Rows =====")
print(df.head())

print("\n===== Shape =====")
print(df.shape)

print("\n===== Columns =====")
print(df.columns)

print("\n===== Dataset Information =====")
print(df.info())

print("\n===== Missing Values =====")
print(df.isnull().sum())

print("\n===== Statistical Summary =====")
print(df.describe())

plt.figure(figsize=(8,5))
sns.histplot(df["Selling_Price"], bins=20, kde=True)
plt.title("Distribution of Selling Price")
plt.show()

plt.figure(figsize=(8,6))

numeric_df = df.select_dtypes(include=["number"])

sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")

plt.title("Correlation Heatmap")
plt.show()

label_encoder = LabelEncoder()

df["Fuel_Type"] = label_encoder.fit_transform(df["Fuel_Type"])
df["Selling_type"] = label_encoder.fit_transform(df["Selling_type"])
df["Transmission"] = label_encoder.fit_transform(df["Transmission"])

print("\n===== Encoded Dataset =====")
print(df.head())

X = df.drop(["Car_Name", "Selling_Price"], axis=1)

y = df["Selling_Price"]

print("\n===== Features =====")
print(X.head())

print("\n===== Target =====")
print(y.head())

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\n===== Training Data Shape =====")
print(X_train.shape)

print("\n===== Testing Data Shape =====")
print(X_test.shape)

model = LinearRegression()

model.fit(X_train, y_train)

print("\nModel trained successfully!")

predictions = model.predict(X_test)

print("\n===== Predicted Selling Prices =====")
print(predictions)

comparison = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": predictions
})

print("\n===== Actual vs Predicted =====")
print(comparison.head(10))

mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, predictions)

print("\n===== Model Evaluation =====")

print("Mean Absolute Error (MAE):", mae)
print("Mean Squared Error (MSE):", mse)
print("Root Mean Squared Error (RMSE):", rmse)
print("R² Score:", r2)

new_car = pd.DataFrame({
    "Year": [2018],
    "Present_Price": [8.5],
    "Driven_kms": [35000],
    "Fuel_Type": [2],       # Petrol
    "Selling_type": [0],    # Dealer
    "Transmission": [1],    # Manual
    "Owner": [0]
})

predicted_price = model.predict(new_car)

print("\n===== New Car Prediction =====")
print(f"Predicted Selling Price: ₹ {predicted_price[0]:.2f} lakh")

import pickle

with open("car_price_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("\nModel saved successfully as car_price_model.pkl")
# 🚗 Car Price Prediction using Machine Learning

A beginner-friendly Machine Learning project that predicts the selling price of a used car based on its features such as manufacturing year, present price, fuel type, transmission, kilometers driven, and owner history.

This project demonstrates the complete Machine Learning workflow, from data preprocessing and visualization to model training, evaluation, prediction, and model saving.

---

## 📌 Table of Contents

- Project Overview
- Problem Statement
- Dataset Information
- Technologies Used
- Project Workflow
- Exploratory Data Analysis
- Data Preprocessing
- Machine Learning Model
- Model Evaluation
- Prediction Example
- Project Structure
- How to Run the Project
- Learning Outcomes
- Future Improvements
- Author

---

# 📖 Project Overview

The goal of this project is to build a Machine Learning model that can estimate the selling price of a used car based on different vehicle characteristics.

Instead of manually estimating the price, the model learns patterns from historical car data and predicts the selling price for new cars.

This project is ideal for beginners who want to understand the end-to-end Machine Learning pipeline.

---

# ❓ Problem Statement

Buying or selling a used car often depends on many factors such as:

- Manufacturing Year
- Present Market Price
- Fuel Type
- Transmission Type
- Number of Previous Owners
- Kilometers Driven

The objective of this project is to predict the selling price of a car using these features.

---

# 📂 Dataset Information

The dataset contains information about different used cars.

### Features

- Year
- Present_Price
- Driven_kms
- Fuel_Type
- Selling_type
- Transmission
- Owner

### Target Variable

- Selling_Price

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Pickle

---

# ⚙ Project Workflow

✔ Import Libraries

✔ Load Dataset

✔ Dataset Exploration

✔ Data Visualization

✔ Handle Categorical Variables

✔ Feature Selection

✔ Train-Test Split

✔ Model Training

✔ Model Prediction

✔ Model Evaluation

✔ Predict Price of New Car

✔ Save Trained Model

---

# 📊 Exploratory Data Analysis (EDA)

The following analyses were performed:

- Displayed first five rows of the dataset
- Checked dataset dimensions
- Viewed column names
- Examined data types
- Checked missing values
- Generated statistical summary
- Created histogram for Selling Price distribution
- Generated Correlation Heatmap

These steps helped in understanding the dataset before training the model.

---

# 🔄 Data Preprocessing

The following preprocessing techniques were applied:

- Label Encoding
- Feature Selection
- Train-Test Split

Categorical columns like Fuel_Type, Selling_type and Transmission were converted into numerical values because Machine Learning algorithms require numerical input.

---

# 🤖 Machine Learning Model

Algorithm Used:

## Linear Regression

The model was trained using the training dataset and later evaluated on unseen testing data.

---

# 📈 Model Evaluation

The model performance was measured using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

These metrics help determine how accurately the model predicts selling prices.

---

# 🚘 Sample Prediction

Example Input

| Feature | Value |
|----------|-------|
| Year | 2018 |
| Present Price | 8.5 |
| Driven Kms | 35000 |
| Fuel Type | Petrol |
| Selling Type | Dealer |
| Transmission | Manual |
| Owner | 0 |

Output

```
Predicted Selling Price: ₹ X.XX Lakh
```

---

# 📁 Project Structure

```
Task2_Car_Price_Prediction
│
├── car data.csv
├── main.py
├── car_price_model.pkl
├── README.md
```

---

# ▶ How to Run

### Clone Repository

```bash
git clone https://github.com/saanvisinha49-bot/Car-Price-Prediction.git
```

### Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### Run

```bash
python main.py
```

---

# 💡 Skills Learned

During this project, I learned:

- Data Exploration
- Data Visualization
- Machine Learning Workflow
- Label Encoding
- Feature Selection
- Train-Test Split
- Linear Regression
- Model Evaluation
- Saving Models using Pickle
- Making Predictions on New Data

---

# 🚀 Future Improvements

- Hyperparameter Tuning
- Random Forest Regressor
- XGBoost Regressor
- Flask Web Application
- Streamlit Deployment
- Feature Engineering
- Cross Validation

---

# 👩‍💻 Author

**Saanvi Sinha**

B.Tech (Artificial Intelligence & Machine Learning)

GitHub:
https://github.com/saanvisinha49-bot

LinkedIn:
https://www.linkedin.com/in/saanvi-sinha-b80925332

---

⭐ If you found this project helpful, feel free to star the repository.
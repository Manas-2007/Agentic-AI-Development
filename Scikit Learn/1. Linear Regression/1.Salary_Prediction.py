
# ==========================================
# EMPLOYEE SALARY PREDICTION
# Linear Regression using Scikit-learn
# ==========================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


# ==========================================
# 1. GENERATE DATASET
# ==========================================

np.random.seed(42)

number_of_employees = 1000

experience = np.random.uniform(
    0, 20, number_of_employees
)

# Generate salary with some natural variation
salary = (
    5
    + 1.25 * experience
    + np.random.normal(0, 1.5, number_of_employees)
)

# Create DataFrame
df = pd.DataFrame({
    "Experience": experience,
    "Salary": salary
})

print("\n========== DATASET ==========")

print(df.head(10))

print("\nDataset Shape:", df.shape)

print("\nStatistical Summary:")
print(df.describe())


# ==========================================
# 2. PREPARE INPUT AND TARGET
# ==========================================

X = df[["Experience"]]
y = df["Salary"]


# ==========================================
# 3. SPLIT DATASET
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\n========== DATA SPLITTING ==========")

print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))


# ==========================================
# 4. CREATE AND TRAIN MODEL
# ==========================================

model = LinearRegression()

model.fit(X_train, y_train)

print("\n========== TRAINED MODEL ==========")

print("Slope:", model.coef_[0])

print("Intercept:", model.intercept_)

print(
    f"\nRegression Equation: "
    f"Salary = {model.intercept_:.2f} "
    f"+ ({model.coef_[0]:.2f} * Experience)"
)


# ==========================================
# 5. MAKE PREDICTIONS
# ==========================================

y_train_pred = model.predict(X_train)

y_test_pred = model.predict(X_test)


# ==========================================
# 6. COMPARE ACTUAL VS PREDICTED
# ==========================================

comparison = pd.DataFrame({
    "Experience": X_test["Experience"].to_numpy(),
    "Actual_Salary": y_test.to_numpy(),
    "Predicted_Salary": y_test_pred
})

comparison["Residual"] = (
    comparison["Actual_Salary"]
    - comparison["Predicted_Salary"]
)

print("\n========== ACTUAL VS PREDICTED ==========")

print(
    comparison.head(20).round(2).to_string(index=False)
)


# ==========================================
# 7. MODEL EVALUATION
# ==========================================

def evaluate_model(actual, predicted, dataset_name):

    mae = mean_absolute_error(actual, predicted)

    mse = mean_squared_error(actual, predicted)

    rmse = np.sqrt(mse)

    r2 = r2_score(actual, predicted)

    print(f"\n========== {dataset_name} RESULTS ==========")

    print(f"MAE  : {mae:.4f} LPA")

    print(f"MSE  : {mse:.4f}")

    print(f"RMSE : {rmse:.4f} LPA")

    print(f"R2   : {r2:.4f}")


evaluate_model(y_train, y_train_pred, "TRAINING")

evaluate_model(y_test, y_test_pred, "TESTING")


# ==========================================
# 8. PREDICT SALARY FOR A NEW EMPLOYEE
# ==========================================

new_employee = pd.DataFrame({
    "Experience": [3, 7, 12, 18]
})

new_predictions = model.predict(new_employee)

print("\n========== NEW EMPLOYEE PREDICTIONS ==========")

for years, predicted_salary in zip(
    new_employee["Experience"],
    new_predictions
):
    print(
        f"Experience: {years:.1f} years "
        f"--> Predicted Salary: {predicted_salary:.2f} LPA"
    )


# ==========================================
# 9. VISUALIZATION USING MATPLOTLIB
# ==========================================

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

fig.suptitle(
    "Employee Salary Prediction - Linear Regression",
    fontsize=16
)


# Graph 1: Actual observations and regression line

sorted_indices = np.argsort(
    X_test["Experience"].to_numpy()
)

sorted_x = X_test["Experience"].to_numpy()[sorted_indices]

sorted_predictions = y_test_pred[sorted_indices]

axes[0, 0].scatter(
    X_test["Experience"],
    y_test,
    label="Actual Salary",
    alpha=0.6
)

axes[0, 0].plot(
    sorted_x,
    sorted_predictions,
    label="Regression Line",
    linewidth=2
)

axes[0, 0].set_title("Actual Data vs Regression Line")
axes[0, 0].set_xlabel("Experience (Years)")
axes[0, 0].set_ylabel("Salary (LPA)")
axes[0, 0].legend()
axes[0, 0].grid(True)


# Graph 2: Actual vs Predicted

axes[0, 1].scatter(
    y_test,
    y_test_pred,
    alpha=0.6
)

lower = min(y_test.min(), y_test_pred.min())
upper = max(y_test.max(), y_test_pred.max())

axes[0, 1].plot(
    [lower, upper],
    [lower, upper],
    linestyle="--",
    label="Perfect Prediction"
)

axes[0, 1].set_title("Actual vs Predicted Salary")
axes[0, 1].set_xlabel("Actual Salary (LPA)")
axes[0, 1].set_ylabel("Predicted Salary (LPA)")
axes[0, 1].legend()
axes[0, 1].grid(True)


# Graph 3: Residual Plot

residuals = y_test.to_numpy() - y_test_pred

axes[1, 0].scatter(
    y_test_pred,
    residuals,
    alpha=0.6
)

axes[1, 0].axhline(
    y=0,
    linestyle="--"
)

axes[1, 0].set_title("Residual Plot")
axes[1, 0].set_xlabel("Predicted Salary (LPA)")
axes[1, 0].set_ylabel("Residual")
axes[1, 0].grid(True)


# Graph 4: Residual Distribution

axes[1, 1].hist(
    residuals,
    bins=25,
    edgecolor="black"
)

axes[1, 1].set_title("Distribution of Residuals")
axes[1, 1].set_xlabel("Residual")
axes[1, 1].set_ylabel("Frequency")
axes[1, 1].grid(True)


plt.tight_layout()

plt.show()

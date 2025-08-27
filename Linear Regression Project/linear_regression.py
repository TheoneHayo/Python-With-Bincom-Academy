import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# === 1. Load CSV File ===
csv_file = "c:/Users/HP/OneDrive/Documents/My Codes/Python with Bincom Academy/Linear Regression Project/student_scores.csv"  
df = pd.read_csv(csv_file)

# === 2. Extract Features and Target ===
X = df[['Hours']]     # independent variable
y = df['Scores']      # dependent variable

# === 3. Fit Linear Regression Model ===
model = LinearRegression()
model.fit(X, y)

# === 4. Display Results ===
print("Intercept:", model.intercept_)
print("Coefficient:", model.coef_[0])

# === 5. Predict and Plot ===
y_pred = model.predict(X)

# Plot
plt.scatter(X, y, color='blue', label='Actual')
plt.plot(X, y_pred, color='red', label='Regression Line')
plt.xlabel("Hours Studied")
plt.ylabel("Score")
plt.title("Student Scores vs Hours Studied")
plt.legend()
plt.grid(True)
plt.show()

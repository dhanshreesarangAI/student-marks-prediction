# ============================================================
# PROJECT : Student Marks Prediction using Simple Linear Regression
# AUTHOR  : Dhanshree Sarang
# TOOL    : Cursor (Python 3.13.9)
# SKILLS  : Python, NumPy, Matplotlib, Scikit-learn
# ============================================================

# Import libraries
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Dataset
# Attendance percentage
X = np.array([50, 60, 70, 80, 90]).reshape(-1, 1)

# Marks scored by students
y = np.array([40, 50, 65, 75, 90])

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Predict marks for 85% attendance
prediction = model.predict([[85]])
print("Predicted Marks:", prediction)

# Plot graph
plt.scatter(X, y)
plt.plot(X, model.predict(X))
plt.xlabel("Attendance (%)")
plt.ylabel("Marks")
plt.title("Student Marks Prediction using Linear Regression")
plt.show()

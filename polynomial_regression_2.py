# ============================================================
# PROJECT : Sales vs Advertising Budget - Polynomial Regression
# AUTHOR  : Dhanshree Sarang
# TOOL    : Cursor (Python 3.13.9)
# SKILLS  : Python, NumPy, Matplotlib, Scikit-learn
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

# Data
X = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)
y = np.array([7, 9, 12, 15, 20, 27, 35, 45])

# Linear regression
lin_reg = LinearRegression()
lin_reg.fit(X, y)
y_pred_lin = lin_reg.predict(X)

# Polynomial regression (degree 2)
poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)
poly_reg = LinearRegression()
poly_reg.fit(X_poly, y)
y_pred_poly = poly_reg.predict(X_poly)

# Plot
plt.scatter(X, y, color='blue', label='Actual data')
plt.plot(X, y_pred_lin, color='red', label='Linear fit')
plt.plot(X, y_pred_poly, color='green', label='Polynomial fit (deg=2)')
plt.xlabel("Advertising Budget ($1000s)")
plt.ylabel("Sales Revenue ($1000s)")
plt.title("Sales vs Advertising Budget - Polynomial Regression")
plt.legend()
plt.savefig('output_graph.png', dpi=150)
plt.show()

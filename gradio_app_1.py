# ============================================================
# PROJECT : Sales vs Advertising Budget - Gradio Web App
# AUTHOR  : Dhanshree Sarang
# TOOL    : Cursor (Python 3.13.9)
# SKILLS  : Python, NumPy, Scikit-learn, Gradio
# ============================================================

import gradio as gr
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

# Data in dollars ($1000s)
X = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)
y = np.array([7, 9, 12, 15, 20, 27, 35, 45])

# Train polynomial regression model (degree=2 by default)
poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)
poly_reg = LinearRegression()
poly_reg.fit(X_poly, y)

def predict_sales(budget, degree=2):
    poly = PolynomialFeatures(degree=int(degree))
    X_poly = poly.fit_transform(np.array([[budget]]))
    prediction = poly_reg.predict(X_poly)[0]
    return f"Predicted Sales for Budget {budget} ($1000s): {prediction:.2f}"

app = gr.Interface(
    fn=predict_sales,
    inputs=[
        gr.Number(label="Enter Advertising Budget ($1000s)", value=5),
        gr.Slider(1, 5, value=2, step=1, label="Polynomial Degree")
    ],
    outputs="text",
    title="Sales vs Advertising Budget - Polynomial Regression"
)

app.launch()

# 📈 Sales vs Advertising Budget — Polynomial Regression

> My **Machine Learning Project** — Predicting Sales Revenue based on Advertising Budget using Polynomial Regression with an interactive **Gradio Web App**!

---

## 🎯 Project Overview

In this project, I built a **Polynomial Regression** model that predicts sales revenue based on advertising budget.

I also built a **live interactive web app** using **Gradio** where you can:
- Enter any advertising budget
- Choose polynomial degree (1 to 5)
- Get instant sales prediction! 🚀

---

## 📊 Dataset Used

| Advertising Budget ($1000s) | Sales Revenue ($1000s) |
|:---------------------------:|:----------------------:|
| 1 | 7 |
| 2 | 9 |
| 3 | 12 |
| 4 | 15 |
| 5 | 20 |
| 6 | 27 |
| 7 | 35 |
| 8 | 45 |

---

## 📉 Output Graph

![Polynomial Regression Graph](output_graph.png)

> 🔵 **Blue dots** = Actual data  
> 🔴 **Red line** = Linear fit  
> 🟢 **Green curve** = Polynomial fit (degree=2)  
>
> The **Polynomial curve fits the data much better** than Linear Regression! ✅

---

## 🖥️ Gradio Web App

![Gradio App](gradio_app.png)

> Enter budget → Choose degree → Click Submit → Get prediction instantly! 🎯

---

## 🛠️ Technologies Used

| Tool / Library | Purpose |
|---------------|---------|
| Python 3.13.9 | Programming Language |
| NumPy | Data handling |
| Scikit-learn | Polynomial Regression model |
| Matplotlib | Data visualization |
| Gradio | Interactive web app UI |
| Cursor | Code editor used |

---

## 📁 Project Structure

```
sales-polynomial-regression/
│
├── polynomial_regression.py     # Main regression + graph code
├── gradio_app.py                # Gradio web app code
├── output_graph.png             # Regression graph output
├── gradio_app.png               # Gradio app screenshot
└── README.md                    # Project documentation
```

---

## 🧠 What is Polynomial Regression?

Polynomial Regression is an extension of Linear Regression where the relationship between X and y is modeled as an **nth degree polynomial**.

```
y = a₀ + a₁X + a₂X² + ... + aₙXⁿ
```

When data is **curved** (not a straight line), Polynomial Regression fits better than Simple Linear Regression!

---

## 🚀 How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/dhanshreesarangAI/sales-polynomial-regression.git
cd sales-polynomial-regression
```

### 2. Install Dependencies
```bash
pip install numpy matplotlib scikit-learn gradio
```

### 3. Run the Graph
```bash
python polynomial_regression.py
```

### 4. Launch the Gradio App
```bash
python gradio_app.py
```
Then open: `http://127.0.0.1:7861` in your browser 🌐

---

## 💡 Key Learnings

- ✅ Understood the difference between **Linear vs Polynomial Regression**
- ✅ Learned **PolynomialFeatures** from Scikit-learn
- ✅ Built a **real interactive web app** using Gradio
- ✅ Understood how **degree affects model fit**
- ✅ Practiced comparing two models on the same graph

---

## 🗺️ My ML Journey

| # | Project | Topic |
|---|---------|-------|
| 01 | Student Marks Prediction | Simple Linear Regression |
| 02 | Sales vs Advertising Budget | **Polynomial Regression** ← You are here |
| 03 | Coming soon... | Classification |

---

## 👩‍💻 About Me

**Dhanshree Sarang**  
🎓 Diploma in AI & ML | Aspiring Data Scientist  
📍 Pune, India  
📧 sarangdhanshree6@gmail.com  
🔗 [LinkedIn](https://www.linkedin.com/in/dhanshreesarang-432011379)  
🐙 [GitHub](https://github.com/dhanshreesarangAI)

---

> ⭐ *If this project helped you understand Polynomial Regression, give it a star! Every star motivates me to keep learning and building.* 🚀

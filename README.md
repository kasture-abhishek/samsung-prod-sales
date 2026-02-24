<<<<<<< HEAD
# samsung-prod-sales
=======
# 📊 Revenue Prediction using Linear Regression

## 📌 Overview

This project predicts **revenue (USD)** using a linear regression model based on sales data such as units sold, price, and discounts.

---

## 🎯 What this project does

* Loads sales dataset
* Trains a regression model
* Evaluates performance (R² and MSE)
* Visualizes predictions
* Checks residuals and overfitting
* Predicts revenue for new data

---

## 📂 Dataset

File:

```
samsung_global_sales_dataset.csv
```

Features used:

* units_sold
* unit_price_usd
* discounted_price_usd

Target:

* revenue_usd

---

## 🛠 Tools Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn

---

## ▶️ How to Run

1. Clone the repository
2. Install dependencies
3. Run the script or notebook

Example:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
python main.py
```

---

## 📈 Outputs

* Actual vs Predicted plot
* Residual plot
* Residual distribution
* Model evaluation scores
* Revenue prediction for new input

---

## 🔮 Example Prediction

Input:

```
[units_sold, unit_price_usd, discounted_price_usd]
[10, 12000, 1000]
```

Output:

```
Predicted revenue value
```

---

>>>>>>> ca430ae (Predicting revenue (USD) generated using linear regression)

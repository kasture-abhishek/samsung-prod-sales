import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error






df=pd.read_csv("samsung_global_sales_dataset.csv")

df.head()
df.describe()
X=df[["units_sold","unit_price_usd","discounted_price_usd"]]
y=df["revenue_usd"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)
# train
model = LinearRegression()
model.fit(X_train, y_train)

# predict
pred = model.predict(X_test)

r2 = r2_score(y_test, pred)
mse = mean_squared_error(y_test, pred)
slope=model.coef_
intercept=model.intercept_


print(f"Solpe (m):{slope}")
print(f"Intercept(b):{intercept}")
print(f"Equation of linear regression is Y={slope[0]:.2f}x1+{slope[1]:.2f}x2+{slope[2]:.2f}x3+{intercept:.2f}")
# evaluation
print(f"R2 score:", r2)
print(f"MSE",mse)

##Scattering(Plotting) Actual Marks
y_pred=model.predict(X_test)
plt.scatter(y_test,y_pred,color="black",label="Actual vs Predicted")
plt.plot(y_test,y_test,color="red",label="Ideal Fit")
plt.xlabel("Actual Revenue")
plt.ylabel("Predicted Revenue")
plt.title("Actual vs Predicted")
plt.legend()
plt.show()
#Predicting other marks by adding in it
##[["units_sold","unit_price_usd","discounted_price_usd"]]
new_data_df = pd.DataFrame(
    [[10,12000,1000]],
    columns=["units_sold","unit_price_usd","discounted_price_usd"]
)

pred_revenue = model.predict(new_data_df)[0]
plt.figure()

plt.scatter(y_test, pred, label="Model Predictions")

plt.scatter(pred_revenue, pred_revenue, marker="+", s=100)
plt.xlabel("Actual Revenue")
plt.ylabel("Predicted Revenue")
plt.title("New Prediction Highlighted")
plt.legend()
plt.show()
print(f"Predicted Revenue is:{pred_revenue}")
##plotting residual 
residual=y_test-pred
plt.scatter(pred,residual)
plt.axhline(y=0)
plt.xlabel("Predicted revenue")
plt.ylabel("Residuals")
plt.title("Plotting Residuals")
plt.show()
##Overfitting Detection
print("Train R2:", model.score(X_train, y_train))
print("Test R2:", model.score(X_test, y_test))
import seaborn as sns
sns.histplot(residual,kde=True)
plt.title("Residual Distribution")
plt.show()
print(model.coef_)
df["price_after_discount"] = df["unit_price_usd"] * (1 - df["discount_pct"]/100)

print(df["price_after_discount"])

from sklearn.preprocessing import PolynomialFeatures

poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)
print(X_poly)

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print(X_scaled)

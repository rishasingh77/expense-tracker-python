import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("expenses.csv")
print(df)

total_expense = df["Amount"].sum()
print("Total Expense:", total_expense)
category_expense = df.groupby("Category")["Amount"].sum()
print(category_expense)

category_expense.plot(kind="bar")
plt.title("Category-wise Expenses")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.show()
df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.month
monthly_expense = df.groupby("Month")["Amount"].sum()

monthly_expense.plot(kind="line")
plt.title("Monthly Expense Trend")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.show()

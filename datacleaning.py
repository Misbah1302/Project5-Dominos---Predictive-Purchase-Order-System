import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_absolute_percentage_error

# Load data
sales_df = pd.read_csv('cleaned_Pizza_Sale.csv')
ingredients_df = pd.read_csv('cleaned_Pizza_ingredients.csv')

# --- Data Cleaning ---

# Remove duplicates
sales_df = sales_df.drop_duplicates()
ingredients_df = ingredients_df.drop_duplicates()

# Handle missing values
sales_df = sales_df.dropna(subset=['pizza_name_id', 'pizza_name', 'order_date', 'quantity'])
ingredients_df = ingredients_df.dropna(subset=['pizza_name_id', 'pizza_ingredients', 'Items_Qty_In_Grams'])

# Ensure correct data types
sales_df['order_date'] = pd.to_datetime(sales_df['order_date'], errors='coerce')
sales_df['quantity'] = pd.to_numeric(sales_df['quantity'], errors='coerce')
ingredients_df['Items_Qty_In_Grams'] = pd.to_numeric(ingredients_df['Items_Qty_In_Grams'], errors='coerce')

# Remove rows with invalid dates or quantities
sales_df = sales_df.dropna(subset=['order_date', 'quantity'])
ingredients_df = ingredients_df.dropna(subset=['Items_Qty_In_Grams'])

# --- Exploratory Data Analysis (EDA) ---

print("Sales DataFrame Info:")
print(sales_df.info())
print("\nIngredients DataFrame Info:")
print(ingredients_df.info())

print("\nSales DataFrame Description:")
print(sales_df.describe())

# Plot total sales over time
plt.figure(figsize=(10, 4))
sales_by_date = sales_df.groupby('order_date')['quantity'].sum()
sales_by_date.plot()
plt.title('Total Pizza Sales Over Time')
plt.xlabel('Date')
plt.ylabel('Total Quantity Sold')
plt.tight_layout()
plt.show()

# Top 5 pizzas by total sales
top_pizzas = sales_df.groupby('pizza_name')['quantity'].sum().sort_values(ascending=False).head(5)
plt.figure(figsize=(8, 4))
sns.barplot(x=top_pizzas.values, y=top_pizzas.index)
plt.title('Top 5 Pizzas by Total Sales')
plt.xlabel('Total Quantity Sold')
plt.ylabel('Pizza Name')
plt.tight_layout()
plt.show()

# --- Forecasting and Ingredient Calculation (as before) ---

# Prepare time series for total sales
daily_sales = sales_df.groupby('order_date')['quantity'].sum().sort_index()

# ARIMA forecasting for next 7 days
split_idx = int(len(daily_sales) * 0.8)
train = daily_sales[:split_idx]
model = ARIMA(train, order=(1,1,1))
model_fit = model.fit()
future_forecast = model_fit.forecast(steps=7)
future_forecast = np.maximum(future_forecast, 0)  # No negative predictions

# Estimate pizza type proportions from historical data
pizza_proportions = sales_df.groupby('pizza_name_id')['quantity'].sum()
pizza_proportions = pizza_proportions / pizza_proportions.sum()

# Predict number of each pizza to be sold in the next week
total_predicted = future_forecast.sum()
predicted_pizza_sales = (pizza_proportions * total_predicted).round().astype(int).reset_index()
predicted_pizza_sales.columns = ['pizza_name_id', 'predicted_pizzas']

# Merge with pizza names
pizza_names_df = sales_df[['pizza_name_id', 'pizza_name']].drop_duplicates()
predicted_pizza_sales = pd.merge(predicted_pizza_sales, pizza_names_df, on='pizza_name_id', how='left')

# Merge with ingredient requirements
order = pd.merge(
    predicted_pizza_sales,
    ingredients_df[['pizza_name_id', 'pizza_ingredients', 'Items_Qty_In_Grams']],
    on='pizza_name_id',
    how='left'
)

# Calculate required grams per ingredient per pizza
order['quantity_needed_grams'] = order['predicted_pizzas'] * order['Items_Qty_In_Grams']

# Select and save the required columns
predicted_order = order[['pizza_name', 'pizza_ingredients', 'quantity_needed_grams']]
predicted_order = predicted_order[predicted_order['quantity_needed_grams'] > 0]  # Only pizzas predicted to be sold

predicted_order.to_csv('predicted_order.csv', index=False)
print("Predicted order saved as 'predicted_order.csv'.")
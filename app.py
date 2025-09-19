import streamlit as st
import pandas as pd

# Load predicted order data
predicted_order = pd.read_csv('predicted_order.csv')

st.title("Dominos Order Prediction")

# Sidebar for pizza name selection
pizza_names = predicted_order['pizza_name'].dropna().unique()
selected_pizza = st.sidebar.selectbox("Select a Pizza", pizza_names)

# Filter and display
filtered = predicted_order[predicted_order['pizza_name'] == selected_pizza]

if not filtered.empty:
    st.subheader(f"Predicted Ingredients for '{selected_pizza}' (Next Week)")
    st.write(filtered[['pizza_ingredients', 'quantity_needed_grams']])
else:
    st.write("No predicted order found for the selected pizza.")
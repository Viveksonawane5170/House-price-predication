import streamlit as st
import pandas as pd
import pickle

model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("column.pkl", "rb"))

st.title("🏠 House Price Prediction")

st.sidebar.header("Input House Features")

def user_input():
    data = {
        "OverallQual": st.sidebar.slider("Overall Quality", 1, 10, 5),
        "GrLivArea": st.sidebar.number_input("Living Area", 500, 5000, 1500),
        "GarageCars": st.sidebar.slider("Garage Cars", 0, 4, 1),
        "TotalBsmtSF": st.sidebar.number_input("Basement Area", 0, 3000, 800),
        "FullBath": st.sidebar.slider("Full Bathrooms", 0, 4, 2),
        "YearBuilt": st.sidebar.slider("Year Built", 1900, 2025, 2000),
        "Fireplaces": st.sidebar.slider("Fireplaces", 0, 3, 1),
        "LotArea": st.sidebar.number_input("Lot Area", 1000, 20000, 5000)
    }
    return pd.DataFrame([data])

input_df = user_input()

# Add missing columns
for col in columns:
    if col not in input_df.columns:
        input_df[col] = 0

input_df = input_df[columns]

if st.button("Predict Price 💰"):
    prediction = model.predict(input_df)[0]
    st.success(f"Estimated House Price: ${prediction:,.2f}")

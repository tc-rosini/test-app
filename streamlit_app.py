import streamlit as st
import pandas as pd

@st.cache_data
def load_data(filepath):
    return pd.read_csv(filepath)

st.title("Hubworld: Aidalon Obstacles") 
tab1, tab2 = st.tabs(["Chart", "Dataframe"])

df = load_data("data/obstacles.csv")

tab1.bar_chart(
    df,
    x="Card Name",
    y=["Cost", "Stage Cost", "Scrap Cost", "Cipher Value", "Refund Value", "Barrier", "Confront Value"],
    color=["#D28B3F", "#8D5C0F", "#8E589C", "#E9D4E6", "#04E9A4", "#D73825", "#F56404"],
)
tab2.dataframe(df[["Card Name", "Cost", "Barrier", "Scrap Cost"]], use_container_width=True)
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
    y=["Cost", "Stage Cost", "Refund Value", "Cipher Value", "Scrap Cost", "Barrier", "Confront Value"],
    color=["#D28B3F", "#8D5C0F", "#04E9A4", "#E9D4E6", "#8E589C", "#D73825", "#F56404"],
    sort_by=None,
)
tab2.dataframe(df[["Card Name", "Cost", "Barrier", "Scrap Cost"]], use_container_width=True)
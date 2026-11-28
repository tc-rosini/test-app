import streamlit as st
import pandas as pd

@st.cache_data
def load_data(filepath):
    return pd.read_csv(filepath)

st.title("Hubworld: Aidalon Obstacles") 
tab1, tab2 = st.tabs(["Chart", "Dataframe"])

df = load_data("data/obstacles.csv")

tab1.scatter_chart(
    df,
    x="Cost",
    y="Barrier",
    color="Unique",
    size="Scrap Cost",
    alt="col2 versus col1, sized by col3",
)
tab2.dataframe(df, columns=["Card Name", "Cost", "Barrier", "Scrap Cost"], use_container_width=True)
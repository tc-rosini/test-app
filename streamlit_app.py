import streamlit as st
import pandas as pd

@st.cache_data
def load_data(filepath):
    return pd.read_csv(filepath)

st.title("Hubwordl: Aidalon Obstacles") 
df = load_data("data/obstacles.csv")
st.dataframe(df, use_container_width=True)
import streamlit as st
import pandas as pd
from utils import charts, data

@st.cache_data
def load_data(filepath):
    return pd.read_csv(filepath)

st.title("Hubworld: Aidalon Obstacles") 
tab1, tab2 = st.tabs(["Chart", "Dataframe"])

df = load_data("data/obstacles.csv")

sc = st.scatter_chart(
    df,
    x="cost",
    y="barrier",
    color="unique",
    size="scrap cost",
    alt="col2 versus col1, sized by col3",
)


tab1.scatter_chart(sc)
tab2.dataframe(df, use_container_width=True)
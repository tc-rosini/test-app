import streamlit as st
import pandas as pd

@st.cache_data
def load_data(filepath):
    return pd.read_csv(filepath)

st.title("Hubworld: Aidalon Obstacles") 

#Grab and filter date
df = load_data("data/obstacles.csv")
df = df[["Card Name", "Image URL", "Cost", "Stage Cost", "Refund Value", "Cipher Value", "Scrap Cost", "Confront Value", "Barrier", "pip", "affiliation"]]

selected_cats = st.segmented_control("affiliations", options=df["affiliation"].unique(), default=df["affiliation"].unique(), selection_mode="multi")

# Tabs and filtered data
filtered_df = df[df["affiliation"].isin(selected_cats)]

#Dataframe 
filtered_df = st.data_editor(
        filtered_df,
        column_config={
            "Image URL": st.column_config.ImageColumn(
            "Preview Image", help="card preview"
            )
        })

# Barchart in tab 1
st.bar_chart(
    filtered_df,
    x="Card Name",
    y=["Cost", "Stage Cost", "Refund Value", "Cipher Value", "Scrap Cost", "Confront Value", "Barrier"],
    color=["#D28B3F", "#8D5C0F", "#04E9A4", "#E9D4E6", "#8E589C", "#F56404", "#D73825"],
    sort="pip",
    height="stretch",
    use_container_width=True,
)

import streamlit as st
import pandas as pd

@st.cache_data
def load_data(filepath):
    return pd.read_csv(filepath)

st.title("Hubworld: Aidalon Obstacles") 

#Grab and filter date
if "data" not in st.session_state:
    st.session_state.data = load_data("data/obstacles.csv")

selected_cats = st.segmented_control(
    "affiliations", options=st.session_state.data["affiliation"].unique(), default=st.session_state.data["affiliation"].unique(), selection_mode="multi"
)

# Tabs and filtered data
tab_chart, tab_editor = st.tabs(["Chart", "Dataframe"])
filtered_df = [st.session_state.data["affiliation"].isin(selected_cats)]
st.session_state.data = st.data_editor(filtered_df[["Card Name", "Cost", "Stage Cost", "Refund Value", "Cipher Value", "Scrap Cost", "Confront Value", "Barrier"]], use_container_width=True)

# Barchart in tab 1
with tab_chart:
    st.bar_chart(
    st.session_state.data,
    x="Card Name",
    y=["Cost", "Stage Cost", "Refund Value", "Cipher Value", "Scrap Cost", "Confront Value", "Barrier"],
    color=["#D28B3F", "#8D5C0F", "#04E9A4", "#E9D4E6", "#8E589C", "#F56404", "#D73825"],
    sort="pip",
    height="stretch",
)
    
#Dataframe in tab two
with tab_editor:
    edited_df = st.data_editor(
        st.session_state.data,
        key="editor",
        num_rows="dynamic",
    )
    st.session_state.data = edited_df
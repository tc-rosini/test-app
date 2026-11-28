import streamlit as st
from streamlit_gsheets import GSheetsConnection

# Establish connection
conn = st.connection("gsheets", type=GSheetsConnection)

# Read data (cached by default; use ttl to refresh periodically)
df = conn.read(
    worksheet="Obstacle Cards",
    ttl="10m",  # Refresh data every 10 minutes
)

#st.dataframe(df)

st.title("🎈 My new app")
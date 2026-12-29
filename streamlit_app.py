import streamlit as st
import pandas as pd

st.title("Primary Mathematics")
st.header(" Welcome to Mathematics")
st.write("In this website you are going to get your chapters according to your class in a simple way.")
st.write("Let's go ahead")

city = st.selectbox(
    "Choose a city",
    ["Delhi", "Mumbai", "Bengaluru"]
)

st.write("Selected city:", city)

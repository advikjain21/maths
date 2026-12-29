import streamlit as st
import pandas as pd

st.title("Primary Mathematics")
st.header(" Welcome to Mathematics")
st.write("In this website you are going to get your chapters according to your class in a simple way.")
st.write("Let's go ahead")

city = st.selectbox(
    "Choose a city",
    ["class1", "class2", "class3","class4","class5","class6","class7","class8"]
)

st.write("Selected class:", city)

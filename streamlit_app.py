import streamlit as st
import pandas as pd

st.title("Primary Mathematics")
st.header(" Welcome to Mathematics")
st.write("In this website you are going to get your chapters according to your class in a simple way.")
st.write("Let's go ahead")

name = st.text_input("Enter your class 1-8")

if name:
    st.write("Hello", name)

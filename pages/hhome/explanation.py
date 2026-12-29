import streamlit as st
import pandas as pd

st.write("Factors - These are the numbers that are multiplied by another number")
st.write("example - 4 x 3 = 12, 4and 3 are factors")
st.write("multiples - these are the numbers whose product is being get by factors")
st.divider(2)
 st.title("prime and composite number")
st.subheader("prime numbers")
st.write(" prime numbers are the numbers that have two factors: 1 and number itself")
st.write("examples- 1,3,5,7,9")
st.subheader("composite")
st.write("the numbers that have more than 2 factors")
st.write("examples- 6,8,10)
st.subheader("co-prime")
st.write("two natural numbers which have only 1 as their common factor ")
st.write("examples = 3 and 4 5 and 8")
st.subheader("twin-prime")
st.write("prime numbers that differ by 2 ")
st.write("examples = 3 and 5 11 and 13")
st.divider(2)
st.subhaeder("HCF and LCM")
st.write("HCF is know as highest common factor.")
st.write("1.list the common factors of the two digits and find the highest digit")
st.write("LCM is know as lowest common multiple.")
st.write("1.list the common multiples of the two digits and find the lowest digit")
st.divider(2)
st.subheader("rules of divisblity")

data = {
    "numbers": ["2", "3", "4","5","6","9","10",15"],
    "rules of divisblity": ["the last digit is:0,2,4,6,8","sum of digit is divisble by 3,"the last two digit number is divisble by 4","the last digit is 0 or 5","the digit is divsble by 2 and 3","sum of digit is divisble by 9"."the last digit is 0","the digit is divisble by 3 and 5"],
}

df = pd.DataFrame(data)

st.dataframe(df)

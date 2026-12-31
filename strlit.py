import streamlit as st
import time


marks=[]
for i in range(5):
    n=st.number_input(f"ENTER MARKS {i+1}:")
    marks.append(n)
st.write(marks)
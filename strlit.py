import streamlit as st
import time

p1,p2,p3=st.columns(3)
with p1:
    marks=[]
    for i in range(5):
        n=st.number_input(f"ENTER MARKS {i+1}:",1,100)
        marks.append(n)
    if st.button("CLICK TO VIEW GRAPH"):
        with st.spinner():
            time.sleep(0.7)
            st.line_chart(marks)
            avg=sum(marks)/len(marks)
            pr=st.progress(0)
            for i in range(int(avg)):
                time.sleep(1)
                pr.progress(i+1)


    


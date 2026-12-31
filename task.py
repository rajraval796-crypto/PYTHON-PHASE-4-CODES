import streamlit as st
p1,p2,p3=st.columns(3)

with p1:
    st.title("PYTHON")
    m=st.number_input("ENTER MARKS FOR PYTHON:",1,100)
    if st.button("CLICK TO VIEW MARKS:"):
        with st.expander("CLICK ME"):
            st.write(f"PYHTON MARKS ARE:{m}")
            st.balloons()

with p2:
    st.title("D.E")
    m1=st.number_input("ENTER MARKS:",1,100)
    if st.button("CLICK TO VIEW MARKS FOR D.E:"):
        with st.expander("CLICK ME"):
            st.write(f"D.E MARKS ARE:{m}")
            st.snow()

with p3:
    st.title("FSD")
    m3=st.number_input("ENTER MARKS FOR FSD:",  1,100)
    if st.button("CLICK TO VIEW MARKS FSD:"):
        with st.expander("CLICK ME"):
            st.write(f"FSD MARKS ARE:{m}")
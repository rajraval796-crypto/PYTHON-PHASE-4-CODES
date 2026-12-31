import streamlit as st
# st.title("BIO DATA")
# fn=st.text_input("ENTER FIRST NAME:")
# mn=st.text_input("ENTER MIDDLE NAME:")
# ln=st.text_input("ENTER LAST NAME:")
# h=st.number_input("ENTER YOUR HEIGHT:",4.0,7.0)
# dob=st.date_input("DOB")
# bt=st.time_input("ENTER BIRTH TIME")
# city=st.selectbox("CITY",["BHAVNAGAR","AHMEDABAD","SURAT","BARODA"])
# hobby=st.multiselect("HOBBIES:",["reading","sports","doomscrolling","watching series","watching movies"])
# address=st.text_area("ADDRESS")
# gender=st.radio("GENDER",["MALE","FEMALE","MENTALLY ILL"])
# exp=st.text_area("YOUR EXPECTATIONS")
# if st.button("SAVE DEATILS"):
#     st.write(f"FULL NAME :{fn} {mn} {ln}")
#     st.write(f"HEIGHT IS:{h}")
#     st.write(f"DOB IS:{dob}")
#     st.write(f"BIRTH TIME IS:{bt}")
#     st.write(f"GENDER IS:{gender}")
#     st.write(f"CITY IS:{city}")
#     st.write(f"HOBBIES ARE:{hobby}")
#     st.write(f"ADDRESS IS:{address}")
#     st.write(f"EXPECTATIONS ARE:{address}")

# st.sidebar.title("aa")
# sub=st.sidebar.selectbox("SELECT SUBJECT:",["PYTHON","D.E","FSD"])

# if sub=="PYTHON":
#     st.title("PYTHON PROJECT DETAILS:")
#     name=st.text_input("ENTER YOUR NAME:")
#     pt=st.text_input("ENTER YOUR PROJECT TITLE:")
#     case=st.selectbox("SELECT CASE:",["CASE1","CASE2","CASE3"])
#     marks=st.number_input("ENTER YOUR MARKS:")

#     if st.button("SUBMIT"):
#         st.write(f"name is: {name}")
#         st.write(f" project title is{pt}")
#         st.write(f"case is: {case}")

#         if case=="CASE1":
#             st.write(f"MARKS ARE:{marks}")
#         elif case=="CASE2":
#             st.write(f"MARKS ARE:{(marks)+(marks*0.10)}")
#         elif case=="CASE2":
#                     st.write(f"MARKS ARE:{(marks)+(marks*0.20)}")

# elif sub=="D.E":
#     st.title("D.E PROJECT DETAILS:")
#     name=st.text_input("ENTER YOUR NAME:")
#     pt=st.text_input("ENTER YOUR PROJECT TITLE:")
#     case=st.selectbox("SELECT CASE:",["CASE1","CASE2","CASE3"])
#     marks=st.number_input("ENTER YOUR MARKS:")
#     if st.button("SUBMIT"):
#         st.write(f"name is: {name}")
#         st.write(f" project title is{pt}")
#         st.write(f"case is: {case}")

#         if case=="CASE1":
#             st.write(f"MARKS ARE:{marks}")
#         elif case=="CASE2":
#             st.write(f"MARKS ARE:{(marks)+(marks*0.10)}")
#         elif case=="CASE2":
#                     st.write(f"MARKS ARE:{(marks)+(marks*0.20)}")

# if sub=="FSD":
#     st.title("FSD PROJECT DETAILS:")
#     name=st.text_input("ENTER YOUR NAME:")
#     pt=st.text_input("ENTER YOUR PROJECT TITLE:")
#     case=st.selectbox("SELECT CASE:",["CASE1","CASE2","CASE3"])
#     marks=st.number_input("ENTER YOUR MARKS:")
#     if st.button("SUBMIT"):
#         st.write(f"name is: {name}")
#         st.write(f" project title is{pt}")
#         st.write(f"case is: {case}")

#         if case=="CASE1":
#             st.write(f"MARKS ARE:{marks}")
#         elif case=="CASE2":
#             st.write(f"MARKS ARE:{(marks)+(marks*0.10)}")
#         elif case=="CASE2":
#             st.write(f"MARKS ARE:{(marks)+(marks*0.20)}")

sub1=st.number_input("ENTER MARKS FOR SUB1:",1,100)
sub2=st.number_input("ENTER MARKS FOR SUB2:",1,100)
sub3=st.number_input("ENTER MARKS FOR SUB3:",1,100)
sub4=st.number_input("ENTER MARKS FOR SUB4:",1,100)
sub5=st.number_input("ENTER MARKS FOR SUB5:",1,100)
if st.button("CALCULATE:"):
    total=sub1+sub2+sub3+sub4+sub5
    st.write(f" TOTAL MARKS ARE:{total}")
    avg=total/5
    st.write(f"AVERAGE IS :{avg}")
    if avg>90:
        st.write("FIRST DIVISION")
    elif avg>65:
        st.write("SECOND DIVISION")
    elif avg<35:
        st.write("FAIL")
    



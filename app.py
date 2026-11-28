'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''

import streamlit as st

# Main header - replace with your full name
st.header("CHRISTIAN JAMES T. BERNALES")

st.title("Student Information App")
st.write("Welcome to my first Streamlit application!")

# Sidebar
st.sidebar.title("Navigation")
st.sidebar.write("BES 212 - Streamlit Activity")

# User input
st.subheader("Student Profile")

name = st.text_input("Enter your name")
age = st.number_input("Enter your age", min_value=1, max_value=100, value=18)
course = st.selectbox("Select your course", ["BSIT", "BSCS", "Other"])
hobbies = st.multiselect(
    "Select your hobbies",
    ["Gaming", "Music", "Sports", "Reading", "Coding"]
)

# Button
if st.button("Submit Profile"):
    st.success("Your profile has been submitted!")
    st.write("Name:", name)
    st.write("Age:", age)
    st.write("Course:", course)
    st.write("Hobbies:", hobbies)

st.divider()

st.info("This application was created using Python and Streamlit.")

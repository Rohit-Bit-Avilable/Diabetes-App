import streamlit as st 
from diabeties import Predict_Diabeties
import numpy as np 

st.title("Diabeties Prediction System ")
st.write("You can check your Diabeties here ")
st.header("Enter your details")

# User input 
Age = st.number_input("Enter your age ",10,99)
glucose = st.number_input("Enter the glucose level ",30,200)
BloodPressure = st.number_input("Enter your BP",0,125) 
Insulin = st.number_input("Enter Insulin Level",0,900)
if st.button('Predict'):
    to_predict = np.array([[Age,glucose,BloodPressure,Insulin]])
    result = Predict_Diabeties(to_predict)
    if result[0] == 0:
        st.success('No chance of Diabeties')
        st.balloons()
        st.image('smile.jpg')
    else:
        st.warning('chance of diabeties ,Visit to your Doctor')
        st.image('check.jpg')
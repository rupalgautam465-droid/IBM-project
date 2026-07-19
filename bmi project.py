import streamlit as st 

# title 
st.title("BMI Calculator")

st.write("Enter your Height and Weight to calcutate BMI ")

# input fields
height = st.number_input("Enter your Height ( in meters)g",min_value=0.0,step=0.1)
Weight = st.number_input("Enter your Weight (in kg)",min_value=0.0,step=0.1)

# button
if st.button("Calcutate BMI"):
    if height > 0 and Weight > 0:
        bmi = Weight / (height ** 2)
        st.success(f"Your Bmi Is : {bmi:.2f}")
        
        #category
        if bmi < 18.5:
            st.warning("You are underweight 😔")
        elif bmi < 24.9:
            st.success("You are nornal weight ☺️")
        elif bmi < 29.9:
            st.warning("You are overweight 😞")
        else:
            st.error("You are obese 😧")

else:
    st.error("please Enter valid values ") 

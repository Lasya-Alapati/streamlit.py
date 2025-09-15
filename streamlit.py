import streamlit as st
import pandas as pd
import os

# Load existing data
data_file = 'bmi_data.csv'
if os.path.exists(data_file):
    df = pd.read_csv(data_file)
else:
    df = pd.DataFrame(columns=['Name', 'Age', 'Gender', 'Height_cm', 'Weight_kg', 'BMI', 'Category'])

st.title("BMI Calculator with Meal & Exercise Suggestions")

# User Inputs
name = st.text_input("Name")
age = st.number_input("Age", min_value=1, max_value=120)
gender = st.selectbox("Gender", ["Male", "Female", "Other"])
height_cm = st.number_input("Height (cm)", min_value=50.0, max_value=250.0)
weight_kg = st.number_input("Weight (kg)", min_value=10.0, max_value=300.0)

if st.button("Calculate BMI"):
    if height_cm > 0:
        height_m = height_cm / 100
        bmi = weight_kg / (height_m ** 2)
        bmi = round(bmi, 2)

        # Determine BMI Category
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 25:
            category = "Normal weight"
        elif 25 <= bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        st.success(f"{name}, your BMI is {bmi} ({category})")

        # Save data
        new_entry = pd.DataFrame([[name, age, gender, height_cm, weight_kg, bmi, category]],
                                 columns=df.columns)
        df = pd.concat([df, new_entry], ignore_index=True)
        df.to_csv(data_file, index=False)

        # Provide suggestions
        st.subheader("Health Recommendations")
        if category == "Underweight":
            st.write("*Meal Plan:* High-calorie, nutrient-rich foods like nuts, dried fruits, dairy, and lean meats.")
            st.write("*Exercise:* Strength training to build muscle mass.")
        elif category == "Normal weight":
            st.write("*Meal Plan:* Balanced diet with a mix of carbohydrates, proteins, and fats.")
            st.write("*Exercise:* Maintain regular physical activity, such as walking or cycling.")
        elif category == "Overweight":
            st.write("*Meal Plan:* Calorie-controlled diet focusing on vegetables, fruits, and whole grains.")
            st.write("*Exercise:* Incorporate aerobic exercises like jogging or swimming.")
        else:
            st.write("*Meal Plan:* Consult a healthcare provider for a personalized diet plan.")
            st.write("*Exercise:* Begin with low-impact activities; seek professional guidance.")

    else:
        st.error("Please enter a valid height.")
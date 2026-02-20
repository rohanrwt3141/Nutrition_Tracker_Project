import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
st.title("Nutrition ...")
weight=st.number_input("Enter your weight in Kg:",value=50.0)
height=st.number_input("Enter your height in cm:",value=100.0,step=0.5)

BMI=weight/(((height)*0.01)**2)
if(BMI<18.5):
    cond="Under Weight"
    st.write("Under weight")
elif(18.5<=BMI<24.9):
    cond = "Normal"
    st.write("Normal")
elif(24.9<=BMI<30):
    cond = "Overweight"
    st.write("Overweight")
else:
    cond = "Obese"
    st.write("Obese")
# def nutri(cond):
age=st.number_input("Enter your age:",18)
gender=st.selectbox("Select Your Gender",["Male","Female"])
if(gender=="Male"):
    BMR=(10*weight) + (6.25*height)-(5*age) +5
else:
    BMR=(10*weight) + (6.25*height)-(5*age) -161
active=st.selectbox("Enter Your Activity",["Senentar","Light exercise","Moderate exercise","Heavy exercise","Very intense exercise"])
if(active=="Senentar"):
    TDEE=BMR*1.2
elif(active=="Heavy exercise"):
    TDEE=BMR*1.725
elif(active=="Very intense exercise"):
    TDEE=BMR*1.9
elif(active=="Moderate exercise"):
    TDEE=BMR*1.55
elif(active=="Light exercise"):
    TDEE=BMR*1.375
else:
    st.error("Invalid input")
if(cond=="Under Weight"):
    calorie=TDEE+500
    protein = (0.25 * TDEE)/4
    fat = (0.3 * TDEE)/9
    carbs = (0.55 * TDEE)/4
    st.write(f"Your Goal ::")
    st.write(f"Calories : {float(calorie)} Cal")
    st.write(f"Protein :{float(protein)}")
    st.write(f"Fat : {float(fat)}")
    st.write(f"Carbs : {float(carbs)}")
elif(cond=="Over weight"):
    calorie = TDEE - 300
    protein = (0.35 * TDEE)/4
    fat = (0.3) * TDEE/9
    carbs = (0.5 * TDEE)/4
    st.write(f"Your Goal ::")
    st.write(f"Calories : {float(calorie)} Cal")
    st.write(f"Protein :{float(protein)}")
    st.write(f"Fat : {float(fat)}")
    st.write(f"Carbs : {float(carbs)}")
elif(cond=="Normal"):
    calorie=TDEE
    protein = (0.2 * TDEE)/4
    fat = (0.3 * TDEE)/9
    carbs = (0.55 * TDEE)/4
    st.write(f"Your Goal ::")
    st.write(f"Calories : {float(calorie)} Cal")
    st.write(f"Protein :{float(protein)}")
    st.write(f"Fat : {float(fat)}")
    st.write(f"Carbs : {float(carbs)}")
elif(cond=="Obese"):
    calorie=TDEE-900
    protein =(0.35*TDEE)/4
    fat=(0.3*TDEE)/9
    carbs=(0.5*TDEE)/4
    st.write(f"Your Goal ::")
    st.write(f"Calories : {float(calorie)} Cal")
    st.write(f"Protein :{float(protein)}")
    st.write(f"Fat : {float(fat)}")
    st.write(f"Carbs : {float(carbs)}")
st.write("-------------------NOTE :You have to track your calories every day.-----------------------")
st.header("Nutrition Tracker")


data_path = '/home/rohan/PyCharmMiscProject/Nutrition_Tracker_Project/indian_nutrition_tracking_dataset.csv'
df = pd.read_csv(data_path)

if "food_list" not in st.session_state:
    st.session_state.food_list = []

food = st.text_input("Enter Food Name")
amount = st.number_input("Amount (units)", min_value=1, value=1, step=1)

if st.button("Add Food"):
    nutrition_item = df[df["Food"].str.lower() == food.lower()]
    if not nutrition_item.empty:
        entry = {
            "Food": food,
            "Amount": amount,
            "Calories": nutrition_item.iloc[0]["Calories"] * amount,
            "Protein": nutrition_item.iloc[0]["Protein"] * amount,
            "Carbs": nutrition_item.iloc[0]["Carbs"] * amount,
            "Fat": nutrition_item.iloc[0]["Fat"] * amount
        }
        st.session_state.food_list.append(entry)
        st.success(f"{food} added!")
    else:
        st.error("Food not found in database!")
if st.session_state.food_list:
    df_food = pd.DataFrame(st.session_state.food_list)
    st.write("Your Food Log")
    st.dataframe(df_food)
    st.write("Total Nutrients Consumed")
    st.write(f"Calories: {round(df_food['Calories'].sum(),2)} kcal / {round(calorie,1)} goal")
    st.write(f"Protein: {round(df_food['Protein'].sum(),2)} g / {round(protein,1)} goal")
    st.write(f"Carbs: {round(df_food['Carbs'].sum(),2)} g / {round(carbs,1)} goal")
    st.write(f"Fat: {round(df_food['Fat'].sum(),2)} g / {round(fat,1)} goal")

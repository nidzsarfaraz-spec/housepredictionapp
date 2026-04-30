import streamlit as st
import pickle


reg=pickle.load(open("house_pred.pkl","rb"))

st.title("House Price Prediction app")

Area= st.number_input("Enter Area in (sqft)",min_value=100)
bedroom = st.selectbox("Select Bed rooms",options=[1,2,3,4,5,6])
bathroom =st.selectbox("Select Bathrooms",options=[1,2,3,4])
location_score=st.number_input("Enter location_score",min_value=1.0)
age=st.slider("Input age",0,50)


if st.button("Prediction Price"):
    input_data=[[Area,bedroom,bathroom,location_score,age]]
    predicted_price=reg.predict(input_data)
    st.success(f"Predicted Price: $ {predicted_price[0]}")
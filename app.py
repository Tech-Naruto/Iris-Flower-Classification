import streamlit as st
import pandas as pd
import pickle

flower = {0: "Iris-setosa", 1: "Iris-versicolor", 2: "Iris-virginica"}

dtc = pickle.load(open('artifacts/iris_classifier.pkl', 'rb'))

st.title("Iris Flower Classification")

with st.form("input_form"):
    sepal_length = st.number_input("Sepal Length (cm)", value=None)
    sepal_width = st.number_input("Sepal Width (cm)", value=None)
    petal_length = st.number_input("Petal Length (cm)", value=None)
    petal_width = st.number_input("Petal Width (cm)", value=None)
    submitted = st.form_submit_button("Predict")

    if submitted:
        input_data = pd.DataFrame([[sepal_length, sepal_width, petal_length, petal_width]],
                                  )
        prediction = dtc.predict(input_data)
        st.subheader("Prediction Result")
        st.write(f"The predicted Iris flower species is: {flower[prediction[0]]}")
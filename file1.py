import cv2
import streamlit as st

st.title("ML App")
st.write("Hello, World")

st.write("Deep Learning")

a= st.number_input("Enter a number")
b= st.text_input("Enter your name")

import cv2

st.image(r"C:\Users\aishw\Downloads\images.jpg")

img=cv2.imread(r"C:\Users\aishw\Downloads\images.jpg")

st.image(img)
st.write("Resize it")

Height=st.slider("Select the Height",100,500)
Weidth=st.slider("select the weidth",100,500)

img1 = cv2.resize(img,(Weidth,Height))

st.image(img1)



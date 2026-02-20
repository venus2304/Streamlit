import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#Displaying Text Content
st.title("My First STREAMLIT App")
st.write("Hello Venus")
st.text("Lets Start")
#Creating charts using pandas and numpy
df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)
#Sidebar,Image & Vedio
st.sidebar.title("Navigation")
st.image("https://cdn.shopify.com/s/files/1/0065/4999/5573/files/red_two_tone_dahlia_1024x1024.png?v=1663744023")
st.video("https://youtu.be/yU_tUOyDKbQ?si=-bKHUQ2hrtlylB8l")
#File Upload(csv)
upload_file=st.file_uploader("Upload CSV File",type='csv')
if upload_file:
    df=pd.read_csv(upload_file)
    st.dataframe(df)
    #Taking user input
name=st.text_input("Enter Your Name")
if st.button("Welcome"):
    st.success(f"Hello,{name}")
#Text & Markdown Formatting
st.header("This is a Header")  
st.subheader("This is a Subheader")  
st.markdown("**Bold**,*Italic*, 'Code',[Link](https://streamlit.io)")
st.code("for i in range(5):  print(i)",language='python')
st.text_input("What is your Name?")
st.text_area("write something...")
st.number_input("pick a number",min_value=0,max_value=100)
st.slider("Choose a range",0,100)
st.selectbox("Select a fruit",["Apple","Banana","Mango"])
st.multiselect("Choose Toppings",["Cheese","Tomato","Olives"])
st.radio("pick one ",["Option A","Option B"])
st.checkbox("I agree to the terms and conditions")

import matplotlib.pyplot as plt
fig,ax=plt.subplots()
ax.plot([1,2,3],[4,5,6])
st.pyplot(fig)
### Streamlit (deployment Phase)
### Our objective: the prediction of exam score 

import pandas as pd
import os
import numpy as np
import streamlit as st    ## Streamlit run app.py

#### Loading of file in streamlit 
import joblib
st.markdown("""<h2 style='color: #4CAF50; font-family: Arial; text-align: center;'> feature_eng_data
</h2>""", unsafe_allow_html=True)

df=pd.read_csv('../data/feature eng data/feature_eng_data.csv')

box_1, box_2,box_3,box_4 = st.columns(4)

gender=box_1.selectbox('Gender', options=df['gender'].unique())

course=box_2.selectbox('course', options=df['course'].unique())

class_attendance=course=box_3.selectbox('class_attendance', options=df['class_attendance'].unique())

Study_hours= box_4.slider('Study Hours',
          min_value=df['study_hours'].min(),
          max_value=df['study_hours'].max())


st.markdown("""<h2 style='color: black; font-family: Arial; text-align: center;'> Insurance data
</h2>""", unsafe_allow_html=True)

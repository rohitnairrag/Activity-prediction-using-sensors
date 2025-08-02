import streamlit as st
import numpy as np
import pandas as pd
import joblib

def main():
    st.title('ACTIVITY PREDICTION FROM SENSOR')
    st.subheader('This application will predict the on going activity of the basis of sensor data provided.Fill the respective fields it will be predicted')

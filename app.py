import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

df = pd.read_csv(r"Dataset\india.csv")

list_of_states = list(df['State'].unique())
list_of_states.insert(0, 'Overall India')

st.sidebar.title("India's Data Visulization")
selected_state = st.sidebar.selectbox('Select a State', list_of_states)
primary = st.sidebar.selectbox("Select Primary Parameter", sorted(df.columns[5:]))
secondary = st.sidebar.selectbox("Select Secondary Parameter", sorted(df.columns[5:]))



plot = st.sidebar.button("Plot Graph")
if plot:
    if selected_state == 'Overall India':

        # plot for india
        pass 

    else:
        # plot for states
        pass









import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(layout='wide')

df = pd.read_csv(r"Dataset\india.csv")



list_of_states = list(df['State'].unique())
list_of_states.insert(0, 'Overall India')

st.sidebar.title("India's Data Visulization")
selected_state = st.sidebar.selectbox('Select a State', list_of_states)
primary = st.sidebar.selectbox("Select Primary Parameter", sorted(df.columns[5:]))
secondary = st.sidebar.selectbox("Select Secondary Parameter", sorted(df.columns[5:]))



plot = st.sidebar.button("Plot Graph")
if plot:
    st.text('Size represent Primary Parameter and Color represent Secondary Parameter')
    if selected_state == 'Overall India':

        # plot for india
        fig = px.scatter_map(df, lat="Latitude", lon="Longitude", zoom=3, size = primary, color= secondary, map_style="carto-positron", size_max=30, width = 1200, height= 700,hover_name ='District' )
        st.plotly_chart(fig , use_container_width=True)
        
    else:
        # plot for states
        state_df = df[df['State'] == selected_state]
        fig = px.scatter_map(state_df, lat="Latitude", lon="Longitude", zoom=3, size = primary, color= secondary, map_style="carto-positron", size_max=30, width = 1200, height= 700,hover_name ='District' )
        st.plotly_chart(fig , use_container_width=True)

hover_name ='District'







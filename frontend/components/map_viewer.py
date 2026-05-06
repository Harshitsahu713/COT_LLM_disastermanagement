import streamlit as st
import geopandas as gpd

def show_map(file_path):
    try:
        gdf = gpd.read_file(file_path)
        st.map(gdf)
    except Exception as e:
        st.error(f"Error displaying map: {e}")

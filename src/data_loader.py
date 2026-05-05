import pandas as pd
import seaborn as sns
import streamlit as st

@st.cache_data
def get_penguin_data():
    # Loading the dataset using Seaborn
    df = sns.load_dataset("penguins")
    # Basic cleaning: dropping rows with missing values
    return df.dropna()

def apply_filters(df, species_list, island_list):
    return df[(df["species"].isin(species_list)) & (df["island"].isin(island_list))]
import streamlit as st
from src.data_loader import get_penguin_data, apply_filters
from src.plots import create_scatter_plot, create_kde_plot

st.set_page_config(page_title="Data Dashboard", layout="wide")

# Title and Description
st.title("🐧 Interactive Species Analytics")
st.markdown("Exploring physiological traits via dynamic filtering and Seaborn visualizations.")

# Load Data
df = get_penguin_data()

# Sidebar Setup
st.sidebar.header("Filter Controls")
selected_species = st.sidebar.multiselect("Species", df['species'].unique(), default=df['species'].unique())
selected_islands = st.sidebar.multiselect("Islands", df['island'].unique(), default=df['island'].unique())

# Process Data
filtered_df = apply_filters(df, selected_species, selected_islands)

# Layout: Metrics Row
m1, m2, m3 = st.columns(3)
m1.metric("Sample Size", len(filtered_df))
m2.metric("Avg Body Mass", f"{filtered_df['body_mass_g'].mean():.1f}g")
m3.metric("Avg Bill Length", f"{filtered_df['bill_length_mm'].mean():.1f}mm")

# Layout: Charts Row
col1, col2 = st.columns(2)
with col1:
    st.pyplot(create_scatter_plot(filtered_df))
with col2:
    st.pyplot(create_kde_plot(filtered_df))

# Data Table
with st.expander("View Filtered Raw Data"):
    st.write(filtered_df)
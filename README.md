# Interactive Data Dashboard 📊

A dynamic, full-stack data visualization tool built using **Streamlit**, **Pandas**, and **Seaborn**. This project demonstrates the ability to process raw data and transform it into actionable insights through an interactive user interface.

## 🚀 Features
- **Real-Time Data Filtering:** Sidebar controls allow users to dynamically filter datasets by species and location.
- **Statistical Visualizations:** High-quality plots including Scatter Plots and KDE (Kernel Density Estimate) distributions built with Seaborn.
- **Key Metric Tracking:** Instant calculation of averages and sample sizes based on active filters.
- **Modular Architecture:** Code is organized into dedicated modules for data loading, visualization logic, and UI rendering to ensure scalability.

## 🛠️ Tech Stack
- **Frontend:** Streamlit (Python-based Web Framework)
- **Data Manipulation:** Pandas
- **Data Visualization:** Seaborn & Matplotlib
- **Language:** Python 3.x

## 📁 Project Structure
```text
data_dashboard/
├── .streamlit/          # UI Configuration (theming)
├── src/
│   ├── data_loader.py   # Pandas logic & data cleaning
│   └── plots.py         # Seaborn visualization functions
├── app.py               # Main Streamlit application
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation
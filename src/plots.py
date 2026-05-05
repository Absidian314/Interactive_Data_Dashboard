import seaborn as sns
import matplotlib.pyplot as plt

def create_scatter_plot(df):
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.scatterplot(
        data=df, 
        x="flipper_length_mm", 
        y="body_mass_g", 
        hue="species", 
        style="island", 
        ax=ax
    )
    ax.set_title("Flipper Length vs Body Mass")
    return fig

def create_kde_plot(df):
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.kdeplot(data=df, x="bill_length_mm", hue="species", fill=True, ax=ax)
    ax.set_title("Bill Length Distribution by Species")
    return fig
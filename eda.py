import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def run_eda(csv_path):
    df = pd.read_csv(csv_path)

    sns.histplot(df['Age'], bins=20, kde=True)
    plt.title("Age Distribution")
    plt.show()

    sns.histplot(df['Annual Income (k$)'], bins=20, kde=True)
    plt.title("Annual Income Distribution")
    plt.show()

    sns.scatterplot(
        x=df['Age'],
        y=df['Annual Income (k$)']
    )
    plt.title("Age vs Income")
    plt.show()

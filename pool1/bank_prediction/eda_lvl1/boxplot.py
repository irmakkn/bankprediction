import seaborn as sns
import matplotlib.pyplot as plt

def plot_box(df, column):
    sns.boxplot(x=df[column])
    plt.title(f"{column} Boxplot")
    plt.show()

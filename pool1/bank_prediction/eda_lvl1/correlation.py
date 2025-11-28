import seaborn as sns
import matplotlib.pyplot as plt

def plot_correlation(df):
    corr = df.corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm')
    plt.show()
    return corr

import matplotlib.pyplot as plt

def plot_histogram(df, column):
    df[column].hist(bins=10)
    plt.title(f"{column} Histogram")
    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.show()

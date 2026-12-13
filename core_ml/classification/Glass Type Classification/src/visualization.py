import seaborn as sns
import matplotlib.pyplot as plt


def plot_univariate(df, feature):
    sns.displot(
        data=df,
        x=feature,
        kde=True,
        hue="Type",
        col="Type",
        col_wrap=3,
    )

    sns.catplot(
        data=df,
        x="Type",
        y=feature,
        hue="Type",
        kind="box",
        aspect=2,
    )
    plt.show()

import seaborn as sns
import matplotlib.pyplot as plt 

# df = sns.load_dataset('iris')
# sns.histplot(df['sepal_length'], kde=True)
# plt.show()

# df = sns.load_dataset('tips')
# sns.boxplot(x='day', y='total_bill', data=df)
# plt.show()

df = sns.load_dataset('tips')

sns.displot(df['total_bill'], bins=20, kde=True) 
plt.show()
# displot is a figure-level function that creates a histogram with a kernel density estimate (KDE) overlay. The bins parameter specifies the number of bins for the histogram, and kde=True adds the KDE curve to the plot.
sns.histplot(df['total_bill'],bins = 20,kde = True)
#histplot is an axes-level function that creates a histogram with a KDE overlay. It is similar to displot but is used for creating histograms on specific axes rather than as a figure-level function.
plt.show()


#jointplot is a function that creates a joint plot, which is a combination of a scatter plot and histograms. It is used to visualize the relationship between two variables along with their distributions. In this case, it will show the relationship between 'total_bill' and 'tip' along with their respective histograms.
sns.jointplot(x='total_bill', y='tip', data=df, kind='scatter', color='blue')
plt.show()

#pairplot is a function that creates a pair plot, which is a grid of scatter plots for all pairs of variables in the dataset. It is used to visualize the relationships between multiple variables in a dataset. In this case, it will show scatter plots for all pairs of numerical variables in the 'tips' dataset.
sns.pairplot(df)
plt.show()

#rugplot is a function that creates a rug plot, which is a plot that shows the distribution of a single variable by drawing small vertical lines (or "rugs") at each data point along the x-axis. It is used to visualize the distribution of a single variable. In this case, it will show the distribution of 'total_bill' in the 'tips' dataset.
sns.rugplot(df['total_bill'])
plt.show()



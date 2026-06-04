import seaborn as sns 
import matplotlib.pyplot as plt 


flights = sns.load_dataset('flights')
flights_pivot = flights.pivot(index='month', columns='year', values='passengers')
sns.heatmap(flights_pivot, annot=True, fmt='d', cmap='YlGnBu')
plt.title('Number of Passengers per Month and Year')        
plt.show()

# heatmaps are a great way to visualize data in a matrix format, where the color of each cell represents the value of the data point. In this example, we are using the 'flights' dataset from seaborn, which contains information about the number of passengers per month and year. We pivot the data to create a matrix format and then use sns.heatmap() to create the heatmap. The annot=True argument adds the numerical values to each cell, and fmt='d' formats these values as integers. The cmap='YlGnBu' argument specifies the color map to use for the heatmap. Finally, we set a title for the plot and display it using plt.show().

sns.clustermap(flights_pivot, annot=True, fmt='d', cmap='YlGnBu')
plt.title('Clustered Heatmap of Passengers per Month and Year')
plt.show()

sns.pairplot(data=flights, hue='year')
plt.show()
sns.pairplot(x='month', y='passengers', hue='year', data=flights)
sns.pairplot(data=flights, vars=['month', 'passengers'], hue='year', diag_kind='hist')
plt.show()

#clustermap is a type of heatmap that also includes hierarchical clustering of the rows and columns. This can help to identify patterns and relationships in the data. In this example, we use sns.clustermap() to create a clustered heatmap of the number of passengers per month and year. The annot=True argument adds the numerical values to each cell, and fmt='d' formats these values as integers. The cmap='YlGnBu' argument specifies the color map to use for the heatmap. Finally, we set a title for the plot and display it using plt.show().

#pair plot is a type of plot that shows the pairwise relationships between multiple variables in a dataset. It creates a grid of scatter plots for each pair of variables, along with histograms or density plots on the diagonal. In this example, we use sns.pairplot() to create a pair plot of the 'flights' dataset, with the hue set to 'year' to differentiate the data points by year. We also specify the variables to include in the pair plot using the vars argument and set diag_kind='hist' to display histograms on the diagonal. Finally, we display the plot using plt.show().
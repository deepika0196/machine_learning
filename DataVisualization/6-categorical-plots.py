import matplotlib.pyplot as plt 
import seaborn as sns
import numpy as np 

df = sns.load_dataset("tips")

sns.countplot(x = df['sex'],hue = df['smoker'])
plt.show()
#countplot is a function in the Seaborn library that creates a bar plot to show the count of observations in each categorical bin using bars. 


sns.barplot(x = df['sex'],y = df['total_bill'])
plt.show()
#barplot is a function in the Seaborn library that creates a bar plot to show the relationship between a categorical variable and a continuous variable. It calculates the mean of the continuous variable for each category and displays it as a bar, with error bars representing the confidence interval.


sns.barplot(x = df['sex'],y = df['tip'],estimator=np.sum)
plt.show()
#boxplot is a function in the Seaborn library that creates a box plot to show the distribution of a continuous variable for each category of a categorical variable. It displays the median, quartiles, and potential outliers for each category.

sns.boxplot(x= 'tip',y = 'day',data = df,palette = 'rainbow')
plt.show()

sns.violinplot(x = 'day',y = 'total_bill',data = df)
plt.show()
#violinplot is a function in the Seaborn library that creates a violin plot to show the distribution of a continuous variable for each category of a categorical variable. It combines aspects of a box plot and a kernel density plot, displaying the distribution of the data along with its probability density.

sns.stripplot(x = 'day',y = 'total_bill',data = df)
plt.show()
#stripplot is a function in the Seaborn library that creates a strip plot to show the distribution of a continuous variable for each category of a categorical variable. It displays individual data points as small circles, allowing you to see the distribution and potential outliers in the data.

sns.violinplot(x= 'tip',y = 'day',data = df)
sns.swarmplot(x= 'tip',y = 'day',data = df)
plt.show()
#violinplot is a function in the Seaborn library that creates a violin plot to show the distribution of a continuous variable for each category of a categorical variable. It combines aspects of a box plot and a kernel density plot, displaying the distribution of the data along with its probability density.
#swarmplot is a function in the Seaborn library that creates a swarm plot to show the distribution of a continuous variable for each category of a categorical variable. It displays individual data points as small circles, similar to a strip plot, but it adjusts the position of the points to avoid overlap, creating a more visually appealing representation of the data distribution.s
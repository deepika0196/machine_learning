import seaborn as sns
import matplotlib.pyplot as plt 

tips = sns.load_dataset("tips")
sns.lmplot(x = 'total_bill',y = 'tip',data = tips)
plt.title('Linear Regression of Total Bill vs Tip')
plt.show()

# lmplot() is a function in seaborn that allows us to create a linear regression plot. In this example, we are using the 'tips' dataset, which contains information about restaurant tips. We specify the x-axis as 'total_bill' and the y-axis as 'tip'. The lmplot() function will fit a linear regression model to the data and display the regression line along with the scatter plot of the data points. Finally, we set a title for the plot and display it using plt.show().


sns.lmplot(x = 'total_bill',y = 'tip',data = tips,hue = 'sex')
plt.show()


sns.lmplot(x = 'total_bill',y = 'tip',data = tips,hue = 'sex',palette='coolwarm',markers=['o','v'],
           scatter_kws={'s':50})
plt.show()
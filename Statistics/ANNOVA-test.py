import seaborn as sns
import pandas as pd 
from scipy.stats import f_oneway

df = sns.load_dataset('titanic')
print(df.head())

df = df[['age','pclass']].dropna()

print(df['pclass'].unique())

class_1 = df[df['pclass'] == 1]['age']
print(class_1)
class_2 = df[df['pclass'] == 2]['age']  
class_3 = df[df['pclass'] == 3]['age']

f_statistic, p_value = f_oneway(class_1, class_2, class_3)
print(f"F-statistic: {f_statistic}")
print(f"P-value: {p_value}")

alpha = 0.05
if p_value < alpha:
    print("I will reject the null hypothesis, there is a significant difference in at least one passenger class")
else:
    print("I will accept the null hypothesis ")
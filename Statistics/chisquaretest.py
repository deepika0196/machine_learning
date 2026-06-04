import numpy as np 
import seaborn as sns 
from scipy.stats import chi2_contingency
import pandas as pd 

df = sns.load_dataset('titanic')

print(df.head())
contingency_table = pd.crosstab(df['sex'],df['survived'])

print(contingency_table)
chi2, p, dof, expected = chi2_contingency(contingency_table)

print(f"Chi-square statistic: {chi2}")
print(f"P-value: {p}")  
print(f"Degrees of freedom: {dof}")
print("Expected frequencies:")
print(expected)
alpha = 0.05
if p < alpha:
    print("I will reject the null hypothesis")
else:
    print("I will accept the null hypothesis ")
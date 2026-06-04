import numpy as np 
from scipy import stats 

# Sample data for two groups
group1 = [172, 174, 168, 169, 171, 173, 175, 170, 169, 172]
group2 = [165, 167, 160, 162, 168, 166, 164, 161, 163, 167]

# Calculate means and standard deviations
mean1 = np.mean(group1) 
std1 = np.std(group1, ddof=1)
mean2 = np.mean(group2)
std2 = np.std(group2, ddof=1)


n1 = len(group1)
n2 = len(group2)

# Perform two-sample t-test
t_statistic, p_value = stats.ttest_ind(group1, group2, equal_var=False)

print(f"T-statistic: {t_statistic}")
print(f"P-value: {p_value}")

alpha = 0.05
if p_value < alpha:
    print("I will reject the null hypothesis")
else:    
    print("I will accept the null hypothesis ")

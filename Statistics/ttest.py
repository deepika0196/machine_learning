import numpy as np 
from scipy import stats 

sample = [172, 174, 168, 169, 171, 173, 175, 170, 169, 172]
sample_mean = np.mean(sample)
sample_std = np.std(sample,ddof = 1)
n = len(sample)
mean_population = 170

t_statistic = (sample_mean - mean_population) / (sample_std / np.sqrt(n))
p_value = 2 * (1 - stats.t.cdf(abs(t_statistic), df=n-1))

#t.cdf gives the cumulative distribution function for the t-distribution, which is used to calculate the p-value based on the t-statistic and degrees of freedom (n-1 in this case). The p-value is multiplied by 2 for a two-tailed test, which checks for deviations in both directions (greater than or less than the population mean).
print(f"T-statistic: {t_statistic}")
print(f"P-value: {p_value}")

alpha = 0.05

if p_value < alpha:
    print("I will reject the null hypothesis")
else:
    print("I will accept the null hypothesis ")
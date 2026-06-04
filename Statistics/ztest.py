import numpy as np 
from scipy.stats import norm 

# # Parameters for the two distributions - AI generated code
# mu1, sigma1 = 0, 1  # Mean and standard deviation for distribution 1
# mu2, sigma2 = 0.5, 1  # Mean and standard deviation for distribution 2  
# # Sample size
# n = 1000    
# # Generate samples from both distributions
# data1 = np.random.normal(mu1, sigma1, n)
# data2 = np.random.normal(mu2, sigma2, n)
# # Perform the two-sample Z-test
# z_score = (np.mean(data1) - np.mean(data2)) / np.sqrt(sigma1**2/n + sigma2**2/n)
# p_value = 2 * (1 - norm.cdf(abs(z_score)))

# print(f"Z-score: {z_score}")
# print(f"P-value: {p_value}")


sample = [172, 174, 168, 169, 171, 173, 175, 170, 169, 172]
population_mean = 170
population_std = 3
samp_mean = np.mean(sample)
n = len(sample)

z_score = (samp_mean - population_mean) / (population_std / np.sqrt(n))
print(f"Z-score: {z_score}")

p_value = 2 * (1 - norm.cdf(abs(z_score)))
print(f"P-value: {p_value}")

alpha = 0.05

if p_value < alpha:
    print("I will reject the null hypothesis")
else:
    print("I will accept the null hypothesis ")


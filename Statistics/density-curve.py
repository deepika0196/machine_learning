import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# 1. Simulate training data (e.g., normal customer spending)
np.random.seed(42)
training_data = np.random.normal(loc=50, scale=10, size=1000)

# 2. Simulate drifted production data (e.g., spending increased during holiday season)
production_data = np.random.normal(loc=58, scale=12, size=1000)

# 3. Plot the density curves (KDE) using Seaborn
plt.figure(figsize=(10, 6))

# Plot training distribution
sns.kdeplot(
    data=training_data, fill=True, color="blue", label="Training Data", alpha=0.4
)

# Plot production distribution
sns.kdeplot(
    data=production_data,
    fill=True,
    color="orange",
    label="Production Data",
    alpha=0.4,
)

# 4. Add chart details for readability
plt.title("Data Drift Detection: Training vs. Production Density", fontsize=14)
plt.xlabel("Feature Value (e.g., Transaction Amount)", fontsize=12)
plt.ylabel("Density", fontsize=12)
plt.legend(fontsize=11)
plt.grid(axis="y", linestyle="--", alpha=0.7)

# Display the plot
plt.show()
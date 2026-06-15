from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler
import numpy as np
import pandas as pd 
# Generate synthetic data
from sklearn.datasets import make_moons
import matplotlib.pyplot as plt
import seaborn as sns


X, y = make_moons(n_samples=500, noise=0.05, random_state=42)
df=pd.DataFrame(X, columns=['Feature1', 'Feature2'])

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply DBSCAN  clustering
dbscan = DBSCAN(eps=0.3, min_samples=5)

dbscan_labels = dbscan.fit_predict(X_scaled)
df['Cluster'] = dbscan_labels
print("Cluster labels for the first 5 samples:", dbscan_labels[:5])

sns.scatterplot(x='Feature1', y='Feature2', hue='Cluster', data=df, palette='tab10')
plt.title('DBSCAN Clustering')
plt.show()



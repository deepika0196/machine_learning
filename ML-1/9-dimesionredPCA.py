import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
# Generate synthetic data
X, y_true = make_blobs(n_samples=500, n_features=5,centers=3, cluster_std=1.5, random_state=0)

print(X[:5])  # Print the first 5 samples to check the data

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)
df=pd.DataFrame(X_pca, columns=['Principal Component 1', 'Principal Component 2'])
df['Cluster'] = y_true

sns.scatterplot(x='Principal Component 1', y='Principal Component 2', hue='Cluster', data=df, palette='Set2')
plt.title('PCA of Blobs Dataset')
plt.show()


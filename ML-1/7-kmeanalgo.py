import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

# Generate synthetic data
X, y_true = make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=0)

print(X[:5])  # Print the first 5 samples to check the data

df=pd.DataFrame(X, columns=['Feature1', 'Feature2'])
sns.scatterplot(x='Feature1', y='Feature2', data=df)
print("Data visualization complete.")
print("Data shape:", X.shape)
# Scale the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

inertia = []
silhouette_scores = []
K_range=range(1, 11)
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(X_scaled)
    inertia.append(kmeans.inertia_)
    #silhouette_scores.append(silhouette_score(X_scaled, kmeans.labels_))

print("Inertia values:", inertia)
#print("Silhouette scores:", silhouette_scores)

kmeans_final = KMeans(n_clusters=4, random_state=42)
cluster_labels=kmeans_final.fit_predict(X_scaled)
df['Cluster'] = cluster_labels
print("Cluster labels for the first 5 samples:", cluster_labels[:5])

sns.scatterplot(x='Feature1', y='Feature2', hue='Cluster', data=df, palette='tab10')
plt.title('K-Means Clustering')
plt.show()


# Plot the Elbow Method
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(K_range, inertia, marker='o')
plt.title('Elbow Method')
plt.xlabel('Number of clusters (k)')
plt.ylabel('Inertia')
#plt.show()

# # Plot the Silhouette Scores
# plt.subplot(1, 2, 2)
# plt.plot(K_range, silhouette_scores, marker='o')
# plt.title('Silhouette Scores')
# plt.xlabel('Number of clusters (k)')
# plt.ylabel('Silhouette Score')
# plt.tight_layout()
# plt.show()



    


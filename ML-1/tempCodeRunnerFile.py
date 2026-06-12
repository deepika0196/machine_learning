
# # Plot the Elbow Method
# plt.figure(figsize=(12, 5))
# plt.subplot(1, 2, 1)
# plt.plot(K_range, inertia, marker='o')
# plt.title('Elbow Method')
# plt.xlabel('Number of clusters (k)')
# plt.ylabel('Inertia')
# plt.show()
# # Plot the Silhouette Scores
# plt.subplot(1, 2, 2)
# plt.plot(K_range, silhouette_scores, marker='o')
# plt.title('Silhouette Scores')
# plt.xlabel('Number of clusters (k)')
# plt.ylabel('Silhouette Score')
# plt.tight_layout()
# plt.show()
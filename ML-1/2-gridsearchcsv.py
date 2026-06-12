import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import GridSearchCV
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.model_selection import GridSearchCV


# Load the dataset
df=sns.load_dataset('iris')
print(df.head())

print(df['species'].unique())

X = df.drop('species', axis=1)
y = df['species']

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model_knn = KNeighborsClassifier(n_neighbors=3)
model_rf = RandomForestClassifier()
model_svc = SVC(C=30, kernel='rbf', gamma='scale')
model_knn.fit(X_train, y_train)

model_svc.fit(X_train, y_train)



print(model_svc.score(X_test, y_test))

# Define the parameter grid for GridSearchCV
param_grid = {
    'C': [0.1, 1, 10, 30],
    'kernel': ['linear', 'rbf', 'poly'],
    'gamma': ['scale', 'auto']
}
# Create a GridSearchCV object
grid_search = GridSearchCV(model_svc, param_grid=param_grid, cv=5, return_train_score=False)

grid_search.fit(X, y)

print("Grid Search Results:")
print("Mean Test Scores:", grid_search.cv_results_['mean_test_score'])

results_df = pd.DataFrame(grid_search.cv_results_)
print(results_df[['params', 'mean_test_score']])
# Print the best parameters and the best score
print("Best Parameters:", grid_search.best_params_)
print("Best Score:", grid_search.best_score_)






import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import RandomizedSearchCV
import numpy as np
from sklearn.svm import SVC
from sklearn.model_selection import RandomizedSearchCV, train_test_split


# Load the dataset
df=sns.load_dataset('iris') 
print(df.head())

print(df['species'].unique())

X = df.drop('species', axis=1)
y = df['species']

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model_svc = SVC(C=30, kernel='rbf', gamma='scale')

model_svc.fit(X_train, y_train)

print(model_svc.score(X_test, y_test))

# Define the parameter distribution for RandomizedSearchCV
param_dist = {
    'C': [0.1, 1, 10, 30],
    'kernel': ['linear', 'rbf', 'poly'],
    'gamma': ['scale', 'auto']
}

random_search = RandomizedSearchCV(model_svc, param_distributions=param_dist, cv=5, n_iter=5, return_train_score=False)

random_search.fit(X, y)

results_df = pd.DataFrame(random_search.cv_results_)
print(results_df[['param_C', 'param_kernel', 'param_gamma', 'mean_test_score']])

print("Random Search Results:")
print("Mean Test Scores:", random_search.cv_results_['mean_test_score'])
# Print the best parameters and the best score  

print("Best Parameters:", random_search.best_params_)
print("Best Score:", random_search.best_score_)


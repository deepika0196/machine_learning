#copied code from google 
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Load the built-in titanic dataset
titanic = sns.load_dataset('titanic')

# Visualize survival count by gender
sns.countplot(x='survived', hue='sex', data=titanic)
plt.title('Survival Count by Gender')
plt.show()

# Visualize survival by passenger class
sns.countplot(x='survived', hue='class', data=titanic)
plt.title('Survival Count by Class')
plt.show()

# Clean data: fill missing age values and drop rows with missing embarkation data
titanic['age'] = titanic['age'].fillna(titanic['age'].median())
titanic.dropna(subset=['embarked'], inplace=True)

# Encode categorical variables
titanic['sex'] = titanic['sex'].map({'male': 0, 'female': 1})
titanic['embarked'] = titanic['embarked'].map({'C': 0, 'Q': 1, 'S': 2})

# Select features and target variable
features = ['pclass', 'sex', 'age', 'sibsp', 'parch', 'fare', 'embarked']
X = titanic[features]
y = titanic['survived']

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Split data into training (80%) and testing (20%) sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Initialize and train the model
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

# Make predictions and evaluate
predictions = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, predictions):.2f}")
print(classification_report(y_test, predictions))
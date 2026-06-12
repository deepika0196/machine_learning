import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.ensemble import BaggingClassifier
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report
from sklearn.svm import SVC

df=sns.load_dataset('iris')

print(df.head())

X = df.drop('species', axis=1)
y = df['species']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42,stratify=y)

rf_model=RandomForestClassifier(n_estimators=100,max_depth=None,random_state=42)
rf_model.fit(X_train, y_train)

y_pred = rf_model.predict(X_test)

accuracy=accuracy_score(y_test, y_pred)
print(" Random Forest Accuracy:", accuracy)

base_estimator = SVC(C=30, kernel='rbf', gamma='scale', probability=True)

bagging_clf = BaggingClassifier(estimator=base_estimator, n_estimators=10, random_state=42)
bagging_clf.fit(X_train, y_train)

y_pred = bagging_clf.predict(X_test)

print("Bagging Classifier Accuracy:", accuracy_score(y_test, y_pred))

print("Classification Report:\n", classification_report(y_test, y_pred))



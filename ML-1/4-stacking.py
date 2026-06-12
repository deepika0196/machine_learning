import seaborn as sns
from sklearn.calibration import LabelEncoder
from sklearn.ensemble import StackingClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
import pandas as pd     
from  sklearn.metrics import accuracy_score, classification_report

df=sns.load_dataset('iris')
print(df.head())

X = df.drop('species', axis=1)
y = df['species']

le=LabelEncoder()
y_encoded=le.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42,stratify=y_encoded)

base_learners = [
    ('knn', KNeighborsClassifier(n_neighbors=3)),   
    ('rf', RandomForestClassifier()),
    ('svc', SVC(C=30, kernel='rbf', gamma='scale', probability=True))
]

meta_learner = LogisticRegression()

stacking_clf = StackingClassifier(estimators=base_learners, final_estimator=meta_learner,cv=5, passthrough=True)
stacking_clf.fit(X_train, y_train)      

y_pred = stacking_clf.predict(X_test)

print("Stacking Classifier Accuracy:", accuracy_score(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred, target_names=le.classes_))

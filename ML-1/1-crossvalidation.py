from supportvectormachine import svm
from logistic_regres_titanic import X,y

from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, classification_report 
from sklearn.preprocessing import StandardScaler

scaler=StandardScaler()
X_scaled = scaler.fit_transform(X)
score=cross_val_score(svm, X_scaled, y, cv=5, scoring='accuracy')
print("Cross-validation scores:", score)
print("Mean cross-validation score:", score.mean())
#X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, test_size=0.2, random_state=42)

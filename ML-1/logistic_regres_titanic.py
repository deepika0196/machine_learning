#U-tube video se bnaye h - Shreyanias 

import numpy as np
import pandas as pd
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix

df=sns.load_dataset('titanic')
print(df.head())
print(df.info())
print(df.columns)

df.drop(["deck","who","adult_male","alive","alone","embark_town"],inplace=True,errors='ignore',axis=1)
print(df.columns)


df['age'] = df['age'].fillna(df['age'].median())
print(df['age'].value_counts())

df['fare'] = df['fare'].fillna(df['fare'].median())

df.dropna(subset=['embarked'],inplace=True)

print("Info of the dataset after handling missing values:")
print(df.info())

from sklearn.preprocessing import LabelEncoder
le=LabelEncoder()

df['sex']=le.fit_transform(df['sex'])
df['embarked']=le.fit_transform(df['embarked']) #S=2, C=0, Q=1
df['class']=le.fit_transform(df['class']) #First=0, Second=1, Third=2

convert_cols = ['sex', 'embarked', 'class']
df[convert_cols] = df[convert_cols].astype(int)
print(df.head())

X=df.drop('survived',axis=1)
y=df['survived']
print("Missing values per column:\n", df.isna().sum())
print("NULL values per column:\n", df.isnull().sum())


from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score, f1_score, classification_report
X_train,X_test,y_train,y_test = train_test_split(X,y,stratify=y,test_size=0.2,random_state=42)

model = LogisticRegression()
model.fit(X_train,y_train)
y_pred = model.predict(X_test)
print("Predicted values:", y_pred)
accuracy = accuracy_score(y_test,y_pred)

f1 = f1_score(y_test,y_pred)
print("Logistic Regression Accuracy:", accuracy)
print("Logistic Regression F1 Score:", f1)
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred))
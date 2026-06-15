import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

import warnings
warnings.filterwarnings('ignore')


df=pd.read_csv('ford.csv')
print("Printing the first few rows of the dataset:")
print(df.head())
print(df.info())

print(df.describe())
print("Checking for missing values in the dataset:")
print(df.isnull().sum())

print("Visualizing the distribution of the target variable:")

sns.histplot(df['price'], bins=50, kde=True)
plt.show()

# print("Visualizing the distribution of the features:")
# numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()    

# for col in numeric_columns:
#     plt.figure(figsize=(6,4))
#     sns.histplot(df[col], kde=True, bins=20)
#     plt.title(f'Distribution of {col}')
#     plt.xlabel(col) 
#     plt.ylabel('Frequency')
#     plt.show()


print("Visualizing the coorelation between features:")
plt.figure(figsize=(12,10))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Heatmap')
plt.show()

# sns.boxplot(data=df, x='year', y='price')
# plt.title('Boxplot of Price by Year')
# plt.xlabel('Year')
# plt.ylabel('Price')
# plt.xticks(rotation=90)
# plt.show()

# sns.scatterplot(data=df, x='mileage', y='price')
# plt.title('Scatter Plot of Price vs Mileage')
# plt.xlabel('Mileage')
# plt.ylabel('Price') 
# plt.show()

# sns.boxplot(data=df, x='transmission', y='price')
# plt.title('Boxplot of Price by Transmission')
# plt.xlabel('Transmission')
# plt.ylabel('Price')
# plt.show()

# sns.scatterplot(data=df, x='engineSize', y='price')
# plt.title('Scatter Plot of Price vs Engine Size')   
# plt.xlabel('Engine Size')
# plt.ylabel('Price')
# plt.show()

# sns.scatterplot(data=df, x='mpg', y='price')
# plt.title('Scatter Plot of Price vs MPG')       
# plt.xlabel('MPG')
# plt.ylabel('Price')
# plt.show()

X=df.drop('price', axis=1)
y=df['price']

X_one_encode = pd.get_dummies(X, columns=['model', 'transmission', 'fuelType'], drop_first=True)
X_one_encode = X_one_encode.astype(int)
print("Shape of the feature set after one-hot encoding:", X_one_encode.shape[1])
print("Columns in the feature set after one-hot encoding:", X_one_encode.columns.tolist())

print(X_one_encode.head())

X_label_encode = X.copy()
from sklearn.preprocessing import LabelEncoder  
label_encoder = LabelEncoder()
label_encoded_columns = ['model', 'transmission', 'fuelType']
for col in label_encoded_columns:
    X_label_encode[col] = label_encoder.fit_transform(X_label_encode[col]) 



print("Shape of the feature set after label encoding:", X_label_encode.shape[1])    
print("Columns in the feature set after label encoding:", X_label_encode.columns.tolist())
print(X_label_encode.head())

# Scaling the numerical features in the one-hot encoded dataset
numerical_cols = ['year', 'mileage', 'tax', 'mpg', 'engineSize']
scaler = StandardScaler()
X_one_encode[numerical_cols] = scaler.fit_transform(X_one_encode[numerical_cols])
X_scaled = scaler.fit_transform(X_one_encode)
print("Shape of the feature set after scaling:", X_scaled.shape)


# Scaling the numerical features in the label encoded dataset
X_label_encode[['model', 'year', 'transmission', 'mileage', 'fuelType', 'tax', 'mpg',
       'engineSize']] = scaler.fit_transform(X_label_encode[['model', 'year', 'transmission', 'mileage', 'fuelType', 'tax', 'mpg',
       'engineSize']])

# Splitting the one-hot encoded dataset into training and testing sets
X_train_one, X_test_one, y_train_one, y_test_one = train_test_split(X_one_encode, y, test_size=0.2, random_state=42)

# Splitting the label encoded dataset into training and testing sets
X_train_label, X_test_label, y_train_label, y_test_label = train_test_split(X_label_encode, y, test_size=0.2, random_state=42)  

# Training a linear regression model on the one-hot encoded dataset
model_one = LinearRegression()
model_one.fit(X_train_one, y_train_one)

# Training a linear regression model on the label encoded dataset
model_label = LinearRegression()
model_label.fit(X_train_label, y_train_label)

# Making predictions and evaluating the model on the one-hot encoded dataset
y_pred_one = model_one.predict(X_test_one)
mse_one = mean_squared_error(y_test_one, y_pred_one)
r2_one = r2_score(y_test_one, y_pred_one)
n = X_test_one.shape[0]
p = X_test_one.shape[1]
adjusted_r2 = 1 - ((1 - r2_one) * (n - 1)) / (n - p - 1)
print("Adjusted R² Score:", adjusted_r2)
print("One-Hot Encoding - Mean Squared Error:", mse_one)
print("One-Hot Encoding - R^2 Score:", r2_one)
print("One-Hot Encoding - Adjusted R^2 Score:", adjusted_r2)

# Making predictions and evaluating the model on the label encoded dataset
y_pred_label = model_label.predict(X_test_label)

mse_label = mean_squared_error(y_test_label, y_pred_label)
r2_label = r2_score(y_test_label, y_pred_label)
print("Label Encoding - Mean Squared Error:", mse_label)
print("Label Encoding - R^2 Score:", r2_label)


 









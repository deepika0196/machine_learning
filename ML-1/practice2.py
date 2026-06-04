import numpy as np 
import pandas as pd 
import seaborn as sns 
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv("heart.csv")

print("First few rows of the dataset:")
print(df.head())
print("\nSummary information of the dataset:")
print(df.info())    
print("\nStatistical summary of the dataset:")
print(df.describe())

print("\nChecking for missing values in the dataset:")
print(df.isnull().sum())        

print("\nColumns in the dataset:")
print(df.columns)

print("Duplication in the dataset:")
print(df.duplicated().sum())

df['HeartDisease'].value_counts().plot(kind = "bar")
plt.title("Distribution of Heart Disease")
plt.xlabel("Heart Disease") 
plt.ylabel("Count")
plt.show()

# def plotting(var,num):
#     plt.subplot(2,2,num)
#     sns.histplot(df[var],kde = True)

# plotting('Age',1)
# plotting('RestingBP',2)
# plotting('Cholesterol',3)
# plotting('MaxHR',4)


# plt.tight_layout()
# plt.show()

print(df['Cholesterol'].value_counts())
ch_mean = df.loc[df['Cholesterol'] != 0,'Cholesterol'].mean()

df['Cholesterol'] = df['Cholesterol'].replace(0,ch_mean)
df['Cholesterol'] = df['Cholesterol'].round(2)

resting_bp_mean = df.loc[df['RestingBP'] != 0, 'RestingBP'].mean()
df['RestingBP'] = df['RestingBP'].replace(0, resting_bp_mean)

df['RestingBP'] = df['RestingBP'].round(2)

def plotting(var,num):
    plt.subplot(2,2,num)
    sns.histplot(df[var],kde = True)

plotting('Age',1)
plotting('RestingBP',2)
plotting('Cholesterol',3)
plotting('MaxHR',4)


plt.tight_layout()
#plt.show()

sns.countplot(x = df['Sex'],hue = df['HeartDisease'])
plt.show()
sns.countplot(x = df['ChestPainType'],hue = df['HeartDisease'])
#plt.show()

sns.countplot(x = df['FastingBS'],hue = df['HeartDisease'])
#plt.show()

sns.countplot(x = df['RestingECG'],hue = df['HeartDisease'])
#plt.show()

sns.boxplot(x = 'HeartDisease', y = 'Cholesterol',data = df)
plt.title('Boxplot of Cholesterol by Heart Disease')
plt.xlabel('Heart Disease')
plt.ylabel('Cholesterol')

#plt.show()


sns.violinplot(x='HeartDisease', y='Age', data=df)
plt.title('Violin Plot of Age by Heart Disease')
#plt.show()

sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title('Correlation Heatmap')
#plt.show()

#Data Preprocessing and Cleaning
df_encode = pd.get_dummies(df,drop_first=True)
print(df_encode.head())
df_encode = df_encode.astype(int)
print(df_encode.head())

from sklearn.preprocessing import StandardScaler
numerical_cols = ['Age', 'RestingBP', 'Cholesterol', 'MaxHR', 'Oldpeak']
scaler = StandardScaler()
df_encode[numerical_cols] = scaler.fit_transform(df_encode[numerical_cols])
print("After feature scaling:")
print(df_encode.head())
print(df_encode.columns)


#Feature extraction 



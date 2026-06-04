import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

import warnings
warnings.filterwarnings('ignore')


df = pd.read_csv('insurance.csv')
print("Printing the first few rows of the dataset:")
print(df.head())
# print("Printing the summary information of the dataset:")
# print(df.info())
# print("Printing the statistical summary of the dataset:")
# print(df.describe())

# print("Checking for missing values in the dataset:")
# print(df.isnull().sum())

# print("Columns in the dataset:")
# print(df.columns)

# print("Visualizing the distribution of ages:")
# sns.histplot(df['age'], kde=True)
# plt.show()

# print("Visualizing the distribution of charges:")
# sns.histplot(df['charges'], kde=True)
# plt.show()

# print("Visualizing the distribution of age,bmi,children and charges:")
# numeric_columns = ['age', 'bmi', 'children','charges']
# for col in numeric_columns:
#     plt.figure(figsize=(6,4))
#     sns.histplot(df[col],kde = True,bins = 20)
#     plt.title(f'Distribution of {col}')
#     plt.xlabel(col) 
#     plt.ylabel('Frequency')
#     plt.show()

# print("Visualizing the distribution of children:")
# sns.countplot(x = df['children'])
# plt.title('Distribution of Children')
# plt.xlabel('Number of Children')
# plt.ylabel('Count')
# plt.show()

# sns.countplot(x = df['sex'])
# plt.show()

# numeric_columns = ['age', 'bmi', 'children','charges']
# for col in numeric_columns:
#     plt.figure(figsize= (6,4))
#     sns.boxplot(x = df[col])
#     plt.title(f'Boxplot of {col}')
#     plt.xlabel(col)
#     plt.show()  

# plt.figure(figsize=(8,6))
# sns.heatmap(df.corr(numeric_only=True),annot=True)
# plt.title('Correlation Heatmap')
# plt.show()

#Data Cleaning
df_cleaned = df.copy()

print("checking the shape of the dataset before cleaning")
print(df_cleaned.shape)

print("checking for duplicates in the dataset")
print(df_cleaned.duplicated().sum())

df_cleaned.drop_duplicates(inplace = True)
print(df_cleaned.shape)

print(df_cleaned['sex'].value_counts())
#Label encoding for sex and smoker columns
df_cleaned['sex'] = df_cleaned['sex'].map({"male" : 0,"female" : 1})
print(df_cleaned.head())

df_cleaned['smoker'] = df_cleaned['smoker'].map({"no" : 0,"yes" : 1})
print(df_cleaned.head())

df_cleaned.rename(columns={
    'sex' :'is_female',
    'smoker': 'is_smoker'
                          },inplace = True)

print(df_cleaned.head())


df['region'].value_counts()
#One-hot encoding for region column
df_encoded = pd.get_dummies(df_cleaned, columns=['region'], drop_first=True)

print(df_encoded.head())

# Converting all columns to integer type
df_encoded = df_encoded.astype(int)
print(df_encoded.head())


#Fature engineering

#categoring bmi into underweight, normal weight, overweight and obese
df_encoded['bmi_category'] = pd.cut(
    df_encoded['bmi'],
    bins=[0, 18.5, 24.9, 29.9, float('inf')],
    labels=['Underweight', 'Normal', 'Overweight', 'Obese']
)

print(df_encoded.head())

df_encoded = pd.get_dummies(df_encoded,columns = ['bmi_category'],drop_first=True)
print(df_encoded.head())

df_encoded = df_encoded.astype(int)
print(df_encoded.head())

# print("Correlation heatmap after feature engineering:")
# plt.figure(figsize=(12,10)) 
# sns.heatmap(df_encoded.corr(), annot=True, cmap='coolwarm', fmt='.2f')
# plt.title('Correlation Heatmap after Feature Engineering')  
# plt.show()

from sklearn.preprocessing import StandardScaler
cols = ['age','bmi','children']
scaler = StandardScaler()

df_encoded[cols] = scaler.fit_transform(df_encoded[cols])
print(df_encoded.head())

#Feature Extraction
# from sklearn.decomposition import PCA   
# pca = PCA(n_components=2)
# principal_components = pca.fit_transform(df_encoded.drop('charges',axis=1))
# df_pca = pd.DataFrame(data=principal_components, columns=['Principal Component 1', 'Principal Component 2'])
# print(df_pca.head())

from scipy.stats import pearsonr
correlation, p_value = pearsonr(df_encoded['age'], df_encoded['charges'])

selected_features = [
    'age', 'bmi', 'children', 'is_female', 'is_smoker',
    'region_northwest', 'region_southeast', 'region_southwest',
    'bmi_category_Normal', 'bmi_category_Overweight', 'bmi_category_Obese'
]

correlations = {
    feature: pearsonr(df_encoded[feature], df_encoded['charges'])[0]
    for feature in selected_features
}
print("Correlation of selected features with charges:")
correlation_df = pd.DataFrame(list(correlations.items()), columns=['Feature', 'Pearson Correlation'])
correlation_df = correlation_df.sort_values(by='Pearson Correlation', ascending=False)
print(correlation_df)

#categorical features
cat_features = [
    'is_female', 'is_smoker',
    'region_northwest', 'region_southeast', 'region_southwest',
    'bmi_category_Normal', 'bmi_category_Overweight', 'bmi_category_Obese'
]

from scipy.stats import chi2_contingency
import pandas as pd

alpha = 0.05

df_encoded['charges_bin'] = pd.qcut(df_encoded['charges'], q=4, labels=False)
chi2_results = {}

for col in cat_features:
    contingency = pd.crosstab(df_encoded[col], df_encoded['charges_bin'])
    chi2_stat, p_val, _, _ = chi2_contingency(contingency)
    decision = 'Reject Null (Keep Feature)' if p_val < alpha else 'Accept Null (Drop Feature)'
    chi2_results[col] = {
        'chi2_statistic': chi2_stat,
        'p_value': p_val,
        'Decision': decision
    }

chi2_df = pd.DataFrame(chi2_results).T
chi2_df = chi2_df.sort_values(by='p_value')
print("Chi-squared test results for categorical features:")
print(chi2_df)

final_df = df_encoded[['age', 'is_female', 'bmi', 'children', 'is_smoker', 'charges','region_southeast','bmi_category_Obese']]

print("Final dataset after feature selection:")
print(final_df.head())






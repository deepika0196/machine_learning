import numpy as np 
import pandas as pd 
import seaborn as sns 
import matplotlib.pyplot as plt 
import warnings 
warnings.filterwarnings("ignore")

df = pd.read_csv( 'IPL.csv')

# print(df.head())
# print(df.info())

# print(f"your rows are {df.shape[0]} and your columns are {df.shape[1]}")

print("List of teams winning the matches ",df['match_winner'].value_counts())

match_wins = df['match_winner'].value_counts()
sns.barplot(y = match_wins.index,x = match_wins.values,palette='viridis')
plt.title("Most match win by team ")
plt.show()

sns.countplot(x = df['toss_decision'],palette='rainbow')
plt.title("Toss Decision Trends ")
plt.show()


count = df[df['toss_winner'] == df['match_winner']]['match_id'].count()
percentage = (count *100)/df.shape[0]
print(f"Percentage of matches where toss winner also won the match: {percentage.round(2)}%")
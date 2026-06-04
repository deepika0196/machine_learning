import pandas as pd
import numpy as np

#Q1
# data = pd.DataFrame(np.random.randint(1, 101, size=(4,6)))
# print(data)

# modified_data = pd.DataFrame(np.random.randint(1, 11, size=(3,3)), index=['X','Y','Z'], columns=['A','B','C'])
# print(modified_data)
# print(modified_data['A']) # Accessing column 'A'
# print("Accessing cell:", modified_data.loc['Y']['B']) # Accessing row 'Y'

#  #randint() function generates random integers between the specified range (1 to 100 in this case) and creates a DataFrame of the specified size (10 rows and 4 columns in this case)

# #Q2
# df = pd.DataFrame(np.random.randint(1,11,size=(5,3)))
# print(df)

# #Row wise sum
# df['Sum'] = df.sum(axis=1) #axis=1 will sum across the columns for each row
# print(df)

# df['Mul'] = df[0] * df[1]
# print(df)

# #Column wise sum
# df.loc['Total'] = df.sum() #axis=0 will sum down the rows for each column
# print(df)

# #Q3
# df3 = pd.DataFrame(np.random.randint(1, 100, size=(6, 4)), columns=['A', 'B', 'C', 'D'])
# print("Original DataFrame:")
# print(df3)

# # Set the index to be the first column
# df3.set_index('A', inplace=True)
# print("DataFrame with new index:")
# print(df3)

#Q9
# df4 = pd.DataFrame(np.random.randint(1, 100, size=(5, 3)), columns=['A', 'B', 'C'])
# print("Original DataFrame:")
# print(df4)

# # Apply a function that doubles the values of the DataFrame
# df_doubled = df4.map(lambda x: x * 2)
# print("Doubled DataFrame:")
# print(df_doubled)

# #Q8 
# date_rng = pd.date_range(start='2026-01-01', end='2026-01-10', freq='D')
# df = pd.DataFrame({'Date': np.random.choice(date_rng, size=20), 'Category': np.random.choice(['A', 'B', 'C'], size=20), 'Value': np.random.randint(1, 100, size=20)})
# print("Original DataFrame:")
# print(df)

# # Create a pivot table to compute the sum of 'Value' for each 'Category' by 'Date'
# pivot_table = df.pivot_table(values='Value', index='Date', columns='Category', aggfunc='sum')
# print("Pivot Table:")
# print(pivot_table)

#Q7 - Multi indexing
# arrays = [['A', 'A', 'B', 'B'], ['X', 'Y', 'X', 'Y']]
# index = pd.MultiIndex.from_arrays(arrays, names=['First', 'Second'])
# df_multi = pd.DataFrame(np.random.randint(1, 100, size=(4, 2)), index=index, columns=['Value1', 'Value2'])
# print(df_multi)
# print(df_multi.loc['A'])

# arrays = [['A', 'A', 'B', 'B'], ['one', 'two', 'one', 'two']]
# index = pd.MultiIndex.from_arrays(arrays, names=('Category', 'SubCategory'))
# df = pd.DataFrame(np.random.randint(1, 100, size=(4, 3)), index=index, columns=['Value1', 'Value2', 'Value3'])
# print("MultiIndex DataFrame:")
# print(df)

# print(df.loc['A'])
# print(df.loc[('B', 'one')])

#Q6
# date_rng = pd.date_range(start='2026-01-01', end='2026-12-31', freq='D')
# df = pd.DataFrame(date_rng, columns=['date'])
# df['data'] = np.random.randint(0, 100, size=(len(date_rng)))
# df.set_index('date', inplace=True)
# print("Original DataFrame:")
# print(df)

# # Resample the DataFrame to compute the monthly mean of the values
# monthly_mean = df.resample('ME').mean() # resample() function is used to resample time-series data. 'ME' stands for month end frequency, which means that the resampling will be done at the end of each month. The mean() function is then applied to compute the average value for each month.
# print("Monthly mean DataFrame:")
# print(monthly_mean)

# date_rng = pd.date_range(start='2021-01-01', end='2021-12-31', freq='D')
# df = pd.DataFrame(date_rng, columns=['date'])
# df['data'] = np.random.randint(0, 100, size=(len(date_rng)))
# df.set_index('date', inplace=True)
# print("Original DataFrame:")
# print(df)

# # Compute the rolling mean with a window of 7 days
# rolling_mean = df.rolling(window=7).mean() # The rolling() function is used to calculate a rolling statistic (in this case, the mean) over a specified window size (7 days in this case). The mean() function is then applied to compute the average value for each rolling window.
# print("Rolling mean DataFrame:")
# print(rolling_mean)

#Q4
# Create a Pandas DataFrame with 2 columns: 'Category' and 'Value'
df = pd.DataFrame({'Category': np.random.choice(['A', 'B', 'C'], size=10), 'Value': np.random.randint(1, 100, size=10)})
print("Original DataFrame:")
print(df)

# Group the DataFrame by 'Category' and compute the sum and mean of 'Value' for each category
grouped = df.groupby('Category')['Value'].agg(['sum', 'mean'])
print("Grouped DataFrame:")
print(grouped)



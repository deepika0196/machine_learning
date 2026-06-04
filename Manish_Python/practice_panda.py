import pandas as pd

# data=[1,2,3,4,5]
# # Create a Series from the list
# series = pd.Series(data)
# print("Series:")        
# print(series)
# print("Shape of Series:", series.shape) # Output: (5,) it means 5 elements in the Series

# #Create a Series with dictionary    
# data_dict = {'a': 1, 'b': 2, 'c': 3}
# series_dict = pd.Series(data_dict)
# print("\nSeries from Dictionary:")
# print(series_dict)

# data1=[10,20,30,40,50]
# index1=['a','b','c','d','e']
# # Create a Series with custom index
# series_custom_index = pd.Series(data1, index=index1)
# print("\nSeries with Custom Index:")
# print(series_custom_index)

# # Create a DataFrame from a dictionary
# data_dict = {'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [25, 30, 35], 'City': ['New York', 'Los Angeles', 'Chicago']}
# df = pd.DataFrame(data_dict)
# print("\nDataFrame:")
# print(df)
# print("Shape of DataFrame:", df.shape) # Output: (3, 3) it means 3 rows and 3 columns

# print("\nFirst row using loc:")
# print(df.loc[0]) # Accessing the first row of the DataFrame using loc
# print("\nFirst row using iloc:")
# print(df.iloc[0]) # Accessing the first row of the DataFrame using iloc


# print("\nAccessing 'Name' column:")
# print(df['Name']) # Accessing the 'Name' column of the DataFrame

df = pd.read_csv('sales_data.csv') # Replace 'data.csv' with the path to your CSV file
print(df.head())

# print("\nDataFrame Info:")
# print(df.info())

# print(df.describe()) # Summary statistics of the DataFrame
# print(df.tail()) # Last 5 rows of the DataFrame

#Accessing specific columns
# product_name=df.loc[:, 'Product Name']
# print("\nProduct Name Column:")
# print(product_name)
# print(df.iloc[:,3:]) # Accessing columns by index range (3 to 5)
# df.loc[:,'Margin']=100 # Adding a new column 'Margin' with a constant value of 100
# print("\nDataFrame with new 'Margin' column:")
# print(df)

# print(df.iloc[:,3:])

# print("\nAccessing specific rows:")
# first_row=df.loc[0]
# print(first_row)

# print("\nAccessing specific rows and columns:")
# specific_data = df.loc[2, 'Product Name']
# print(specific_data)

# #Group by product category
# grouped_data = df.groupby('Product Category')['Total Revenue'].sum()
# print("\nTotal Sales by Product Category:") 
# print(grouped_data)

# Group by region and calculate average revenue
average_revenue_by_region = df.groupby(['Region','Product Category'])['Total Revenue'].mean()
print("\nAverage Revenue by Region:")
print(average_revenue_by_region)

# # Filter data for a specific product category
# electronics_data = df[df['Product Category'] == 'Electronics']
# print("\nData for Electronics Category:")
# print(electronics_data)

print(df.iat[1, 3]) # Accessing a specific value using iat (row index 1, column index 3)


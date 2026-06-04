import pandas as pd
import numpy as np

df1=pd.DataFrame({'Keys':['A','B','C','D','E'],'Values':np.random.randint(1,100,size=5)})
print(df1)
df2=pd.DataFrame({'Keys':['A','B','C','E','F'],'Values':np.random.randint(1,100,size=5)})
print(df2)
merged_df=pd.merge(df1,df2,on='Keys')
print("Merged DataFrame (Inner Join):\n",merged_df)

concate_df=pd.concat([df1,df2],axis=0,ignore_index=True)
print("Concatenated DataFrame:\n",concate_df)

# from io import StringIO
# Data = '{"employee_name": "James", "email": "james@gmail.com", "job_profile": [{"title1":"Team Lead", "title2":"Sr. Developer"}]}'
# df=pd.read_json(StringIO(Data))
# print(df.to_json())
# print(df.to_json(orient='records')) #orient='records' will convert the DataFrame to a list of dictionaries, where each dictionary represents a row in the DataFrame.


# #Calling the table from the website
# url="https://www.fdic.gov/resources/resolutions/bank-failures/failed-bank-list/"

# df=pd.read_html(url)
# print(df[0]) 

# #Calling the table from excel file
# df=pd.read_excel('data.xlsx') # Replace 'data.xlsx' with the path to your Excel file
# print(df.head())




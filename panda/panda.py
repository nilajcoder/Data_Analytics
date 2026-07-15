import pandas as pd
df=pd.read_csv("IMD.xls")
print(df.head()) #first 5 rows of the data
print(df.tail()) # last 5 rows of the data
print(df.info()) # information about the data
print(df.describe())# statistical summary of the data
print(df.columns)#  column names of the data
print(df.shape) # number of rows and columns in the data
print(df.dtypes) # data types of the columns
print(df.isnull().sum()) # number of missing values in each column
print(df.nunique()) # number of unique values in each column
print(df.duplicated().sum()) # number of duplicate rows in the data
# Remove duplicate rows
dup = df.drop_duplicates()

print(dup)

print(df.duplicated().sum()) # number of duplicate rows in the data



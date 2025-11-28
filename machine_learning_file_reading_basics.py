import pandas as pd
import datetime

df = pd.read_csv("HistoricalQuotes.csv")
# print(df)

rows, columns = df.shape
print("No of rows = ", rows)
print("No of columns = ", columns)

column_names = df.columns
print('column_names')
print(column_names)

column_data_types = df.dtypes
print('column_data_types')
print(column_data_types)
print('-----------------------------------------------------')
df['date'] = pd.to_datetime(df['date'], format='%d-%m-%Y')
print('date datatype:', df['date'].dtype)

print('df_information')
df_information = df.info()

df_description = df.describe()
print('df_description')
print(df_description)

reading_volume = df['volume']
print(reading_volume)

reading_two_columns = df[['volume','low']]
print(reading_two_columns)

reading_first_five_rows = df.head()
print('first five:')
print(reading_first_five_rows) #return first five rows

reading_last_five_rows = df.tail()
print('last five:')
print(reading_last_five_rows)  #return last five rows

head_seven_rows = df.head(7)
print('head_seven_rows:')
print(head_seven_rows)   #returns specific first few rows

tail_eight_rows = df.tail(8)
print('tail_eight_rows:')
print(tail_eight_rows)   #returns specific last few rows

slicing = df[11:14]
print("slicing:")
print(slicing)

locator = df.loc[11:14]
print("locator:")
print(locator)

specific_columns_and_rows = df.loc[11:20,['volume','high']]
print('specific_columns_and_rows:')
print(specific_columns_and_rows)

using_ilocator = df.iloc[11:20,1:4] #iloc used to represent columns and rows name as numeric
print("using_ilocator:")
print(using_ilocator)
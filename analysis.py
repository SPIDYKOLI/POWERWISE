import pandas as pd

# reading  electricity dataset using pandas
df = pd.read_csv("household_power_consumption.txt", sep=";", na_values='?')

# checking data is loaded or no
print(df.head())

# 1 vereifying dataset info
df.info()

# 2 checking data using .shape 
print(df.shape)

# 3 validating columns
print('\n Column Names : ')
print(df.columns)

# 4 checking for missing values
print('\n checking missing values')
print(df.isnull().sum())

# 5 calculating missing value percentage
missing_percentage = (df.isnull().sum() / len(df))*100

print('\n missing value percentage')
print(missing_percentage)

# 6 count total mising value
print('total missing values :',df.isnull().sum().sum())

# 7 Displaying rows where seb metering data is missing
missing_rows = df[df['Sub_metering_3'].isnull()]

# 8 viewing top 5 data from missing rows
print(missing_rows.head())


# 9 counting rows at least one missing value 
missing_rows_count = df.isnull().any(axis=1).sum()

# 10 displaying missing rows count
print('missing rows count : ',missing_rows_count)

# 11 Creating a clean copy 
df_clean =df.dropna().copy()

# 12 checking orignal data set
print('orignal rows :',len(df))

# 13 checking clean data set
print('clean rows: ',len(df_clean))

# 14 finding out remaining missing value
print('remaing values after cleaning :' ,df_clean.isnull().sum().sum())

# 15 viewing cloumns with datatypes
print('data types :',df_clean.dtypes )
# 16 found some column converted as object e.g  datetime
print('checking string data',df_clean.dtypes.to_string())

df_clean['Date']=pd.to_datetime(
    df_clean['Date'],
    dayfirst = True
)
# 17 verifying after cleaning date time column
print(df_clean['Date'].dtype)

# 18 Extracting and cleaning year and month
df_clean['Year']=df_clean['Date'].dt.year
df_clean['Month']=df_clean['Date'].dt.month

# 19 displaying  date after cleaning only top 5 rows
print(df_clean[['Date','Month','Year']].head())

# 20 converting power readings into energy(kWh)
df_clean['Energy_KWh'] = df_clean['Global_active_power']/60

# 22 viewing all column to assur conversion and columns after operation
print(df_clean.columns.to_list())
# 21  viweing conversion
print(df_clean[['Date','Global_active_power','Energy_KWh']].head())

# 22 calculating daily energy consumption
daily_energy =df_clean.groupby('Date')['Energy_KWh'].sum()
print(daily_energy.head())

# 23 converting daily counsumption into data fream
daily_energy = daily_energy.reset_index()
print(daily_energy.head())

# 24 sorting values using  by Global_active_power column
df_clean = df_clean.sort_values(by="Global_active_power",ascending=False)

print(df_clean['Global_active_power'].mean())
import pandas as pd
import matplotlib.pyplot as plt

covid_confirmed = pd.read_csv('Covid_Confirmed.csv')

covid_deaths = pd.read_csv('Covid_Deaths.csv')

covid_recovered = pd.read_csv('Covid_Recovered.csv')

# Aggregating Data

#Total Number of Confirmed Covid Cases in each Country 
countries = covid_confirmed.groupby('Country/Region').sum()

#Sorting the Countries based onTotal Number of Confirmed Covid Cases in Descending Order
countries.sort_values(by='5/29/21',ascending=False,inplace=True)

#Visualizing Toal Number of Confirmed Covid Cases in each country 
plt.figure(figsize=(4,4))
countries.iloc[:10,-1].plot(kind='bar')
plt.show()

#Total Number of Confirmed Covid Cases in each State of Auntralia (Country)
states_australia = covid_confirmed.loc[covid_confirmed['Country/Region'] == 'Australia',:].set_index(keys='Province/State')

#Sorting the states of Australia based on Total Number of Confirmed Covid Cases in Descending Order
states_australia.sort_values(by='5/29/21',ascending=False,inplace=True)

#Visualizing Toal Number of Confirmed Covid Cases in each state of Australia 
plt.figure(figsize=(4,4))
states_australia.iloc[:,-1].plot(kind='bar')
plt.show()

#Handling Null Values

#Total Number of Missing values in each column of Confirmed Covid Cases
total_missing = covid_confirmed.isnull().sum().sort_values(ascending=False)

# Finding the Rows that have Missing Values in 'Lat' and 'Long' column of Confirmed Covid Cases
lat_missing = covid_confirmed.loc[covid_confirmed['Lat'].isnull(),:]
long_missing = covid_confirmed.loc[covid_confirmed['Long'].isnull(),:]

#Filling the Missing values in 'Lat' and 'Long' column of Confirmed Covid Cases with the average 'Lat' values of all the states in Canada
lat_mean  = covid_confirmed.loc[covid_confirmed['Country/Region']=='Canada','Lat'].mean()
long_mean  = covid_confirmed.loc[covid_confirmed['Country/Region']=='Canada','Long'].mean()

covid_confirmed['Lat'].fillna(value=lat_mean,inplace=True)
covid_confirmed['Long'].fillna(value=long_mean,inplace=True)

#Inputting Time Series Data with Forward Fill using the Confirmed Covid Death Dataset 
print(covid_deaths.loc[covid_deaths['4/20/20'].isnull(),'4/16/20':'4/25/20'])

covid_deaths.loc[covid_deaths['Country/Region']=='Algeria',:] = covid_deaths.loc[covid_deaths['Country/Region']=='Algeria',:].ffill(axis=1)

print(covid_deaths.loc[covid_deaths['Country/Region']=='Algeria','4/16/20':'4/25/20'])

#Inputting Time Series Data with Backward Fill using the Covid Death Cases Dataset
print(covid_deaths.loc[covid_deaths['4/20/20'].isnull(),'4/16/20':'4/25/20'])

covid_deaths.loc[covid_deaths['Country/Region']=='Algeria',:] = covid_deaths.loc[covid_deaths['Country/Region']=='Algeria',:].bfill(axis=1)

print(covid_deaths.loc[covid_deaths['Country/Region']=='Algeria','4/16/20':'4/25/20'])

#Calculating Daily Cases from Cmulative Data
india = covid_confirmed.loc[covid_confirmed['Country/Region']=='India',:]
india=india.iloc[:,4:].T
india.columns=['Cumulative Confirmed Cases']
india['Daily Cases'] =  india['Cumulative Confirmed Cases'].diff()

#Finding out the the Date on which the Highest number of Confirmed Covid Cases occured
highest_cases = india['Daily Cases'].idxmax()


#Visualization of the Daily Confirmed Covid Cases in India
plt.figure(figsize=(5,5))
india['Daily Cases'].plot(kind='line')
plt.show()

#Calculating the Recovery Rate

india_cases = covid_confirmed.loc[covid_confirmed['Country/Region']=='India','1/22/20':].T
india_recoveries = covid_recovered.loc[covid_recovered['Country/Region']=='India','1/22/20':].T

india_cases.columns = ['Total Cases']
india_recoveries.columns = ['Total Recoveries']

india_recovery_rate = india_recoveries['Total Recoveries']/(india_cases['Total Cases']+0.00000001)

#Visualization of the Recovery Rate of India
plt.figure(figsize=(6,6))
india_recovery_rate.plot(kind='line')
plt.show()

#Transforming Data : Unpivotting Data with the Meklt funation
covid_confirmed_melt = covid_confirmed.melt(id_vars=['Province/State','Country/Region','Lat','Long'],var_name='Dates',value_name='Cases')

covid_recovered_melt = covid_recovered.melt(id_vars=['Province/State','Country/Region','Lat','Long'],var_name='Dates',value_name='Recoveries')

covid_deaths_melt = covid_deaths.melt(id_vars=['Province/State','Country/Region','Lat','Long'],var_name='Dates',value_name='Deaths')

#Creating a Unified Dataset by Merging Dataframes (cases , recoveries and deaths )
merged = pd.merge(covid_confirmed_melt,covid_recovered_melt,on=['Province/State','Country/Region','Lat','Long','Dates'])

merged = pd.merge(merged,covid_deaths_melt,on=['Province/State','Country/Region','Lat','Long','Dates'],how='inner')


#Handling Date and Time Data
merged['Dates'] = pd.to_datetime(merged['Dates'])

#Addding a new column called 'months' by extracting the months from the Dates column
merged['month-year']=merged['Dates'].dt.strftime('%m-%Y')

#Analyzing Monthy Covid Case trends in India
merged_india = merged.loc[merged['Country/Region']=='India',:]

#Calculating the Daily number of Confirmed Covid Cases
merged_india['Daily Confirmed Cases'] = merged_india['Cases'].diff() 

#Calculating the highest number of Covid Cases recorded in each month in India   
maximum_month_india = merged_india.groupby('month-year')['Daily Confirmed Cases'].max().sort_values(ascending=False)

#Visualization
plt.figure(figsize=(4,4))
maximum_month_india.plot(kind='bar')
plt.show()

#Comparitive Analysis : Visualizing Trends for India vs US

merged_us = merged.loc[merged['Country/Region']=='US',:]

merged_us['Daily Confirmed Cases'] = merged_us['Cases'].diff()

plt.figure(figsize=(6,6))
plot = merged_india.plot(kind='line',x="Dates",y="Daily Confirmed Cases",label='India')
plot = merged_us.plot(kind='line',x="Dates",y="Daily Confirmed Cases",label='US',ax=plot)
plt.legend()
plt.show()
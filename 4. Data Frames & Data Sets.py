import pandas as pd

#Loading CSV in Data Frame
dfTitanic = pd.read_csv('Titanic.csv')
print(dfTitanic)
print('-' * 150)

print(dfTitanic.head(10))
print('-' * 150)

print(dfTitanic[['Name', 'Age']])
print('-' * 150)

print(dfTitanic['Age'].max())
print('-' * 150)

#Checking the Data Type of Each Column
print(dfTitanic.dtypes)
print('-' * 150)

#Filtering out limited columns
passengerInfo = dfTitanic[['Name', 'Age', 'Pclass', 'Survived']]
print(passengerInfo.head(4))
print('-' * 150)

#People who are above 30
above30 = (dfTitanic)
print(above30)
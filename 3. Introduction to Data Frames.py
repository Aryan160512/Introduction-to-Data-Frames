import pandas as pd

weather = {
    'City': ['Delhi', 'Mumbai', 'Chennai', 'Bangalore', 'Kolkata'],
    'Temperature': [35, 32, 36, 28, 33],
    'Humidity': [40, 70, 65, 60, 75],
    'Rainfall': [10, 200, 150, 120, 180]
}

dfWeather = pd.DataFrame(weather)

print(dfWeather)
print('-' * 100)

#Printing Limted Rows
print(dfWeather.head(3))
print('-' * 100)

#Printing Specific Columns
print(dfWeather['City'])
print('-' * 100)

#Printing Multiple Columns
columnNames = ['City', 'Temperature']
print(dfWeather[columnNames])
print('-' * 100)

#Conditional Row Selection
condition = dfWeather['Temperature'] > 32
print(dfWeather[condition])
print('-' * 100)

#OPTION 1 - FINDING HOTTEST CITY
maxTemp = dfWeather['Temperature'].max()
print(maxTemp)
print('-' * 100)

hottestDf = dfWeather[dfWeather['Temperature'] == maxTemp]
print(hottestDf)
print('-' * 100)

print(hottestDf['City'])
print('-' * 100)

#OPTION 2 - FINDING HOTTEST CITY
print(dfWeather[dfWeather['Temperature'] == dfWeather['Temperature'].max()]['City'])
print('-' * 100)

#Finding Average Rainfall
print(f'Average Rainfall: {dfWeather['Rainfall'].mean()}')
print('-' * 100)

print(dfWeather.info())
print('-' * 100)

print(dfWeather.describe())
print('-' * 100)

print(dfWeather.shape)
print('-' * 100)
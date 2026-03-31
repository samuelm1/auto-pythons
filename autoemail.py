import requests
import pandas as pd
from bs4 import BeautifulSoup
url = "https://meteo.go.ke"
response = requests.get(url)
markup = response.text

soup = BeautifulSoup(markup, 'lxml')
weather = soup.find('div', class_='today-weather').text
print("Today's weather:", weather)

data = {'Date': ['2025-08-03'], 'weather': [weather]}
df = pd.DataFrame(data)
df.to_csv('weather_log.csv', index = False)
import os
import random
import time
try:
    import yfinance
except:
os.system('pip3 install yfinance')


print('Получение последних данных о цене биткоина)
btc_data = yfinance.download(tickers='BTC-USD', interval='15m', period='7d)

print(btc_data)
print(f'Текущая цена последней свечи{btc_data['Close'].iloc[-1]}')
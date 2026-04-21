import requests
import pandas as pd

def get_nbu_rates():
    url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        df = pd.DataFrame(data)
        # Залишаємо тільки назву валюти та курс
        df_filtered = df[['txt', 'rate', 'cc']]
        print("Актуальний курс валют НБУ:")
        print(df_filtered.head(5))
    else:
        print("Помилка підключення до API НБУ")

if __name__ == "__main__":
    get_nbu_rates()
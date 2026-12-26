import os
from dotenv import load_dotenv
import requests

load_dotenv()


class Convertor:
    def __init__(self):
        self.__API_KEY = os.getenv("EXCHANGE_RAE_API_KEY")
        self.__url = f'https://v6.exchangerate-api.com/v6/{self.__API_KEY}/latest/GBP'

    @property
    def fetch_currency(self):
        try:
            response = requests.get(self.__url, timeout=10).json()
            lkr_price = response["conversion_rates"]['LKR']
            return lkr_price
        except requests.exceptions.RequestException as e:
            raise Exception(f"somthing is wrong {e}")

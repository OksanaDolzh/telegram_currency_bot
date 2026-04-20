import requests
from config import keys, EXCHANGE_API_KEY

class APIException(Exception):
    pass


class CryptoConverter:
    @staticmethod
    def get_price(quote:str, base:str, amount:str):
        if (quote == base):
            raise APIException(f'Невозможно перевести одинаковые валюты {base}.')

        try:
            quote_ticker = keys[quote]
        except KeyError:
            raise APIException(f'Не удалось обработать валюту {quote}')

        try:
            base_ticker = keys[base]
        except KeyError:
            raise APIException(f'Не удалось обработать валюту {base}')

        r = requests.get(
            f'https://v6.exchangerate-api.com/v6/{EXCHANGE_API_KEY}/pair/{quote_ticker}/{base_ticker}/{amount}')
        data = r.json()
        if 'conversion_result' in data:
            return data['conversion_result']
        else:
            raise APIException('Не удалось получить результат конвертации.')

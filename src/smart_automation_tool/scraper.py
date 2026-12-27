from bs4 import BeautifulSoup
import requests

from smart_automation_tool.item import Item


class Scraper:
    def __init__(self, convertor):
        self.__title_list = []
        self.__price_list = []
        self.__stock_list = []
        self.__scrap_list = []
        self.convertor = convertor

        self._page_size = 20
        self.count = 3

    @property
    def get_page_size(self):
        return self._page_size

    def get_data(self):
        for pg in range(1, self.count):

            try:
                url = f"https://books.toscrape.com/catalogue/page-{pg}.html"
                page = requests.get(url, timeout=10)
                soup = BeautifulSoup(page.content, 'html.parser')
            except Exception:
                raise Exception("somthing is wrong")

            h3_tags = soup.find_all('h3')
            for h3 in h3_tags:
                self.__title_list.append(h3.text)

            p_tag = soup.find_all('p', class_="price_color")
            for p in p_tag:
                p_price = p.text[1:]
                lkr_price = round(
                    float(p_price) * float(self.convertor.fetch_currency),
                    2,
                )
                self.__price_list.append(lkr_price)

            is_stock = soup.find_all("p", class_="instock")
            for stock in is_stock:
                data = stock.text.strip()
                self.__stock_list.append(data)

        itr_count = self._page_size * (self.count - 1)

        # TODO: need to combine Item().to_dict() ->

        for i in range(itr_count):
            sc_dic = Item(
                title=self.__title_list[i],
                price=self.__price_list[i], is_stock=self.__stock_list[i],
            )
            self.__scrap_list.append(sc_dic.to_dict())

        return self.__scrap_list

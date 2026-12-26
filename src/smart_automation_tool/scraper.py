from bs4 import BeautifulSoup
import requests


class Scraper:
    def __init__(self, convertor):
        self._title_list = []
        self._price_list = []
        self._stock_list = []
        self._scrap_list = []
        self.convertor = convertor

        self._page_size = 20
        self.count = 3

    def get_scraper(self):
        for pg in range(1, self.count):

            try:
                url = f"https://books.toscrape.com/catalogue/page-{pg}.html"
                page = requests.get(url)
                soup = BeautifulSoup(page.content, 'html.parser')
            except Exception as e:
                raise Exception(e)

            h3_tags = soup.find_all('h3')
            for h3 in h3_tags:
                self._title_list.append(h3.text)

            p_tag = soup.find_all('p', class_="price_color")
            for p in p_tag:
                p_price = p.text[1:]
                lkr_price = round(float(p_price) * float(self.convertor.fetch_currency), 2)
                self._price_list.append(lkr_price)

            is_stock = soup.find_all("p", class_="instock")
            for stock in is_stock:
                data = stock.text.strip()
                self._stock_list.append(data)

        itr_count = self._page_size * (self.count - 1)

        for i in range(itr_count):
            sc_dic = {
                "title": self._title_list[i],
                "price": self._price_list[i],
                "is_stock": self._stock_list[i],
            }
            self._scrap_list.append(sc_dic)

        return self._scrap_list

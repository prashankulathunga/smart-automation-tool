class Item:
    def __init__(self, title, price, is_stock="In stock"):
        self.__title = title
        self.__price = price
        self.__is_stock = is_stock

    @property
    def title(self):
        return self.__title

    @property
    def price(self):
        return self.__price

    @property
    def is_stock(self):
        return self.__is_stock

    def to_dict(self):
        return {
            "title": self.__title,
            "price": self.__price,
            "is_stock": self.__is_stock,
        }

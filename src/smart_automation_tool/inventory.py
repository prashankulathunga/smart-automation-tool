import json
from pathlib import Path

from smart_automation_tool.convertor import Convertor
from smart_automation_tool.item import Item
from smart_automation_tool.scraper import Scraper
from smart_automation_tool.storage import Storage


class Inventory:
    def __init__(self, file_path):
        self.__new_items = []
        self.__file_path = Path(file_path)

    def save_book(self, data):
        self.__new_items.append(
            {
                "title": data["title"],
                "price": data["price"],
                "is_stock": "In stock",
            },
        )

        try:
            if self.__file_path.exists():
                with self.__file_path.open("r", encoding="utf-8") as f:
                    existing_data = json.load(f)
            else:
                existing_data = []

            existing_data.extend(self.__new_items)

            with self.__file_path.open("w", encoding="utf-8") as f:
                json.dump(existing_data, f, ensure_ascii=False, indent=4)

            return f"File stored: {self.__file_path}"

        except Exception:
            raise Exception("somthing is wrong")

    def get_data(self):
        try:
            if self.__file_path.exists():
                with self.__file_path.open("r", encoding="utf-8") as f:
                    items = json.load(f)

                return items
            else:
                items = []

                return items

        except Exception:
            raise Exception("somthing is wrong")

    def search_data(self, search_text):

        try:
            if self.__file_path.exists():
                with self.__file_path.open("r", encoding="utf-8") as f:
                    items = json.load(f)

                for search_data in items:
                    if search_data["title"] in search_text:
                        return search_data
                return None

            else:
                return None
        except Exception:
            raise Exception("somthing is wrong")

    def update_data(self, search_text, data):
        try:

            if self.__file_path.exists():
                with self.__file_path.open("r", encoding="utf-8") as f:
                    items = json.load(f)

                for search_data in items:
                    if search_data["title"] in search_text:
                        search_data["title"] = data["title"]
                        search_data["price"] = data["price"]
                        search_data["is_stock"] = data["is_stock"]
                        break

                with self.__file_path.open("w", encoding="utf-8") as f:
                    json.dump(items, f, ensure_ascii=False, indent=4)
                    return "file updated successfully"

            else:
                return None
        except Exception:
            raise Exception("somthing is wrong")

    def delete_data(self, search_text):

        temp_list = []

        try:
            if self.__file_path.exists():
                with self.__file_path.open("r", encoding="utf-8") as f:
                    items = json.load(f)

                for search_data in items:
                    if search_data["title"] in search_text:
                        continue
                    else:
                        temp_list.append(search_data)

                print(temp_list)
                with self.__file_path.open("w", encoding="utf-8") as f:
                    json.dump(temp_list, f, ensure_ascii=False, indent=4)
                    return "file delete successfully"

            else:
                return None
        except Exception:
            raise Exception("somthing is wrong")


item = Item("The Horizon", 8764.02, "In stock")

inventory1 = Inventory("inventory.json")
inventory2 = Inventory("book_list.json")

con = Convertor()
sc = Scraper(con)
store = Storage("book_list.json")

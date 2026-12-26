import json
from pathlib import Path

from smart_automation_tool.item import Item


class Inventory:
    def __init__(self, data):
        self.__item = data
        self.__new_items = []
        self.__file_path = Path("inventory.json")

    def save_data(self):
        self.__new_items.append(
            {
                "title": self.__item.title,
                "price": self.__item.price,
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

            print(f"File stored: {self.__file_path}")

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


#         need to write a separate file add items data -> can get polymorphism method
#         two files data at once


item = Item("The Jungle Crown", 2812.81, "In stock")
inventory = Inventory(item)
# inventory.save_data()

print(inventory.get_data())
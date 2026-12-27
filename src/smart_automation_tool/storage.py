import json
from pathlib import Path

from smart_automation_tool.item import Item


class Storage:
    def __init__(self, scraper, file_path):
        self.scraper = scraper
        self.__file_path = Path(file_path)

    def save_data(self):

        items = self.scraper.get_data()

        if self.__file_path.exists():
            try:
                with self.__file_path.open("w", encoding="utf-8") as f:
                    json.dump(items, f, ensure_ascii=False, indent=4)
                return f'file stored {self.__file_path}'
            except Exception:
                raise Exception("somthing is wrong")
        return None

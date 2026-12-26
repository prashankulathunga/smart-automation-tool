import json
import shutil
from pathlib import Path

from smart_automation_tool.convertor import Convertor
from smart_automation_tool.scraper import Scraper


class Storage:
    def __init__(self, scrap):
        self.scrap = scrap
        self.__file_path = Path("book_list.json")
        self.__backup_path = Path("book_list_backup.json")

    # need to convert price GBP -> LKR

    def save_scrap_list(self):

        if self.__file_path.exists():
            shutil.copy2(self.__file_path, self.__backup_path)
            print(f"backup file saved {self.__backup_path}")

        with self.__file_path.open("w", encoding="utf-8") as f:
            json.dump(self.scrap.get_scraper(), f, ensure_ascii=False, indent=4)

        print(f'file stored {self.__file_path}')


con = Convertor()
sc = Scraper(con)
store = Storage(sc)
store.save_scrap_list()

import json
import shutil
from pathlib import Path

from smart_automation_tool.convertor import Convertor
from smart_automation_tool.scraper import Scraper


class Storage:
    def __init__(self, data):
        self.data = data
        self.__file_path = Path("book_list.json")
        self.__backup_path = Path("book_list_backup.json")

    def save_data(self):
        if self.__file_path.exists():
            try:
                shutil.copy2(self.__file_path, self.__backup_path)
                print(f"backup file saved {self.__backup_path}")
            except Exception:
                raise Exception("somthing is wrong")

        # note: get_data() need to be polymorphism its need to inventory.get_data()
        # therefore, data not write data need to replace

        try:
            with self.__file_path.open("w", encoding="utf-8") as f:
                json.dump(self.data.get_data(), f, ensure_ascii=False, indent=4)
            print(f'file stored {self.__file_path}')
        except Exception:
            raise Exception("somthing is wrong")


con = Convertor()
sc = Scraper(con)
store = Storage(sc)
store.save_data()

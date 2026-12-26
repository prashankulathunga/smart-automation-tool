import json
from pathlib import Path


class Storage:
    def __init__(self, data, file_path):
        self.data = data
        self.__file_path = Path(file_path)

    def save_data(self):
        if self.__file_path.exists():
            try:
                with self.__file_path.open("w", encoding="utf-8") as f:
                    json.dump(self.data.get_data(), f, ensure_ascii=False, indent=4)
                print(f'file stored {self.__file_path}')
            except Exception:
                raise Exception("somthing is wrong")

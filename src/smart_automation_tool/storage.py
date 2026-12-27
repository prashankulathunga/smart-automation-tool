import json
from pathlib import Path


class Storage:
    def __init__(self, file_path):
        self.__file_path = Path(file_path)

    def save_data(self, data):
        if self.__file_path.exists():
            try:
                with self.__file_path.open("w", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False, indent=4)
                return f'file stored {self.__file_path}'
            except Exception:
                raise Exception("somthing is wrong")
        return None
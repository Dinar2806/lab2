import os
from typing import *
from src.modules.valid_and_path_ops import *

class CommandCAT:
    def __init__(self, command: List[str], current_dir: str):
        self.args = command[1:]
        self.current_dir = current_dir

    def print_file_content(self, path: str, current_dir: str) -> str:
        path = make_path(current_dir=current_dir, path=path)
        if os.path.isdir(path):
                raise ValueError(f"Путь {path} является директорией")

        try:
            with open(path, 'r', encoding='utf-8') as file:
                content = file.read()
                return content
            
        except FileNotFoundError:
            return f"Ошибка: Файл '{path}' не найден"
        except PermissionError:
            return f"Ошибка: Нет прав доступа к файлу '{path}'"
        except UnicodeDecodeError:
            return f"Ошибка: Не удается декодировать файл '{path}'"
        except Exception as e:
            return f"Неизвестная ошибка: {e}"

# Использование

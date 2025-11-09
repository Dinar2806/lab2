import os
from typing import *
from src.modules.valid_and_path_ops import *
import shutil

class CommandRM:
    def __init__(self, command: List[str], current_dir: str):
        self.args = command[1:]
        self.current_dir = current_dir

    def command_rm(self, args: List[str], current_dir: str) -> str:
        path_to_remove: str
        if args[0] == "-r":
            path_to_remove = args[1]
            if path_to_remove == "/" or path_to_remove == "..":
                raise ValueError("Нельзя удалять корневой или родительский каталог")
            else:
                path = make_path(current_dir=current_dir, path=path_to_remove)
                try:
                    if os.path.exists(path):
                        shutil.rmtree(path)
                        return f"Директория '{path}' и все её содержимое удалены"
                        
                    else:
                        return f"Директория '{path}' не существует"
                        
                except Exception as e:
                    print(f"Ошибка при удалении '{path}': {e}")
                    return False
        else:
            path_to_remove = args[0]
            path = make_path(path=path_to_remove, current_dir=current_dir)
            if os.path.isdir(path):
                raise ValueError(f"{path} является директорией(используйте ключ -r для рекурсивного удаления директории и ее содержимого)")


            elif not os.path.exists(path=path):
                raise FileNotFoundError(f"Пути {path} не существует")

            else:
                os.remove(path)
                return f"Файл {path} успешно удален"



        # try:
        #     os.remove
        # except FileNotFoundError:
        #     return f"Ошибка: Файл '{path}' не найден"
        # except PermissionError:
        #     return f"Ошибка: Нет прав доступа к файлу '{path}'"
        # except UnicodeDecodeError:
        #     return f"Ошибка: Не удается декодировать файл '{path}'"
        # except Exception as e:
        #     return f"Неизвестная ошибка: {e}"

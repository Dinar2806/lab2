from typing import *
import os
import shlex
import logging

HOME_CATALOG: str = "/home/dantoom/for_lab2" #стартовая директория

# LOG_FILE = "/var/log/python-lab-2/shell.log"
# LOGGING_LEVEL: int = logging.DEBUG

# logger = logging.getLogger('my_app')
# logger.setLevel(LOGGING_LEVEL)


# file_handler = logging.FileHandler(LOG_FILE)
# file_handler.setLevel(logging.DEBUG)


# formatter = logging.Formatter(
#     '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
#     datefmt='%Y-%m-%d %H:%M:%S'
# )
# file_handler.setFormatter(formatter)

# logger.addHandler(file_handler)




# def path_to_arr(self, path: str) -> List[str]:
#     return path.split("/")  

commands_list = ["ls", "cd", "cat", "cp", "mv", "rm", "zip", "unzip", "tar", "untar", "grep", "history", "undo"]

options_list = ["-l", "-r", "-i"]

def parent_path(current_dir: str) -> str:
    if current_dir == HOME_CATALOG:
        return current_dir
    else:
        splitted_path = current_dir.split("/")
        result_dir = ""
        for i in range(1, len(splitted_path) - 1):
            result_dir += f"/{splitted_path[i]}"
        
        return result_dir

def make_path(current_dir: str, path: str) -> str:
    if path == None:
        return current_dir
    
    elif not path.__contains__("/home"):
        return f"{current_dir}/{path}"
    else:
        return path

def shlex_tokenization(input: str) -> List[str]:
    full_arr = [None] * 4
    splitted = shlex.split(input)
    for index_of_command in range(len(splitted)):
        full_arr[index_of_command] = splitted[index_of_command]
        
    return full_arr

inp = "ls -l Documents"



def path_exists(path: str) -> bool:
    return os.path.exists(path=path)
    





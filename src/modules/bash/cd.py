import os
from typing import *
from src.modules.valid_and_path_ops import *



class CommandCD:
    def __init__(self, command: List[str], current_dir: str):
        self.args: List[str] = command[1:]
        self.current_dir: str = current_dir

    
    def command_cd(self, args: List[str], current_dir: str) -> str:
        new_dir = args[0]
        if new_dir == "..":
            return parent_path(current_dir)
        elif new_dir == "~":
            return HOME_CATALOG
        else:
            res_path = make_path(current_dir=current_dir, path=new_dir)
            if path_exists(res_path):
                return res_path
            else:
                raise ValueError("Несуществующая директория")
        

import csv 
import json
import os

from utils.exceptions import DataFileError

class FileManager:
    def __init__(self,data_dir="data"):
        self.data_dir=data_dir
        os.makedirs(data_dir,exist_ok=True)

    def _path(self,filename):
        return os.path.join(self.data_dir,filename)

    def read_json(self,filename):
        file=None
        try:
            file=open(self._path(filename),"r",encoding="utf-8")
            return json.load(file)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            raise DataFileError(f"{filename}  is corrupted!")
        finally:
            if file:
                file.close()

    def write_json(self,filename,data):
        with open(self._path(filename),"w",encoding="utf-8") as file:
            json.dump(data,file,indent=2)

    def read_csv(self,filename):
        try:
            with open(self._path(filename),"r",newline="",encoding="utf-8") as file:
                return list(csv.DictReader(file))
        except FileNotFoundError:
            return []

    def write_csv(self,filename,rows,fields):
        with open(self._path(filename),"w",newline="",encoding="utf-8") as file:
            writer=csv.DictWriter(file,fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
            
import os
from pathlib import Path

import pypdf

class PdfReader:
    def __init__(self, path=None):
        if path is None:
            path = Path(__file__).resolve().parents[2] / "data"
        self._path = Path(path)
        self._pdf_list = []
        self._full_text = ""
        self._pages = 0

    def ReadFile(self):
        if self._path is None:
            raise ValueError("The folder path is missing!")
        folder_path = self._path
        # Read all file in folder_path
        for filename in os.listdir(folder_path):
            if not filename.lower().endswith(".pdf"):
                continue

            file_path = folder_path / filename

            try:
                reader = pypdf.PdfReader(file_path)
                self._pdf_list.append(str(file_path))
                self._full_text += "\n" .join(page.extract_text() or "" for page in reader.pages)
                self._pages += len(reader.pages)
            except ValueError as e:
                print(e)
        print("Reading file sucessfully!")
    
    def GetNameFile(self):
        return self._pdf_list
    
    def CountPage(self):
        return self._pages
    

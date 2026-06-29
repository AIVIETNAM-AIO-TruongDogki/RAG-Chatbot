import os
from pathlib import Path

import pypdf

class PdfReader:
    def __init__(self, path=None):
        if path is None:
            path = Path(__file__).resolve().parents[2] / "data"

        self._path = Path(path)
        self._pdf_list = []
        self._pages_data = []
        self._pages = 0

    def ReadFile(self):
        if not self._path.exists():
            raise FileNotFoundError(f"Folder not found: {self._path}")
        # Read all file in folder_path

        for file_path in self._path.glob("*.pdf"):
            try:
                reader = pypdf.PdfReader(file_path)
                self._pdf_list.append((str(file_path)))

                for page_index, page in enumerate(reader.pages, start=1):
                    text = page.extract_text() or ""
                    text = text.strip()

                    if not text:
                        continue

                    self._pages_data.append({
                        "text":text,
                        "source": file_path.name,
                        "page": page_index,
                    })

                self._pages += len(reader.pages)

            except Exception as e:
                print(f"Cannot read {file_path.name}")
        print("Reading file sucessfully!")
    
    def GetPagesData(self):
        return self._pages_data

    def GetNameFile(self):
        return self._pdf_list
    
    def CountPage(self):
        return self._pages
    

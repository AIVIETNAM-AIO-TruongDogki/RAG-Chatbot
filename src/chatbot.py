import chromadb

from core.input_processing import PdfReader
from core.chunking import chunk_text
from core.embedding import embed



class Chatbot():
    def __init__(self, path = "../data/"):
        self._path = path
        self._reader = PdfReader()
        self._client = chromadb.Client()

    def Pipeline(self):
        self._reader.ReadFile()
        # Read data file

        chunks = chunk_text(self._reader._full_text)
        collection = self._client.get_or_create_collection("rag")
        # Create collection name rag

        collection.add (
            ids=[str(i) for i in range(len(chunks))],
            documents=chunks,
            embeddings=embed(chunks)
        )

        print(collection.count())

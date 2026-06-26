import chromadb

from core.input_processing import PdfReader
from core.chunking import chunk_text
from core.embedding import embed
from core.retrieval import retrieve
from core.prompt import rag_answering

class Chatbot():
    def __init__(self, path = "../data/"):
        self._path = path
        self._reader = PdfReader()
        self._client = chromadb.Client()
        self._collection = self._client.get_or_create_collection("rag")

    def VectorInitiate(self):
        self._reader.ReadFile()
        # Read data file

        chunks = chunk_text(self._reader._full_text)
        # Create collection name rag

        self._collection.add (
            ids=[str(i) for i in range(len(chunks))],
            documents=chunks,
            embeddings=embed(chunks)
        )

    def Asking(self, query):
        results = retrieve(self._collection, query)
        return results
    
    def Rag_Answering(self, question):
        context = self.Asking(question)
        results = rag_answering(question, context)
        return results

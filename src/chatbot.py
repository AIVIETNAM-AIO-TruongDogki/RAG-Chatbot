import chromadb

from .core.input_processing import PdfReader
from .core.chunking import chunk_text
from .core.embedding import embed
from .core.retrieval import retrieve
from .core.prompt import compress_context, rag_answering


class Chatbot():
    def __init__(self, path = "../data/"):
        self._path = path
        self._reader = PdfReader()
        self._client = chromadb.PersistentClient(path="./chroma_db")
        # Gurantee the VectorStore if app restart 
        # It's mean store vector into disk -> only need 1 run time
        self._collection = self._client.get_or_create_collection("rag")
        self._history = ""

    def VectorInitiate(self):
        if self._collection.count() > 0:
            return
        # Early stop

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
        # Show the related context
        # context = compress_context(question, context)
        # Make the context more value
        # It's worked not as i expected ;/
        if self._history:
            results = rag_answering(question, context, self._history)
        else:
            results = rag_answering(question, context)

        self._history = results
        return results

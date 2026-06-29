import chromadb

from .core.input_processing import PdfReader
from .core.chunking import chunk_text
from .core.embedding import embed
from .core.retrieval import retrieve
from .core.prompt import compress_context, rag_answering, refine_question


LIMIT_HISTORY = 3


class Chatbot():
    def __init__(self, path = "../data/"):
        self._path = path
        self._reader = PdfReader()
        self._client = chromadb.PersistentClient(path="./chroma_db")
        # Gurantee the VectorStore if app restart 
        # It's mean store vector into disk -> only need 1 run time
        self._collection = self._client.get_or_create_collection("rag")
        self._history = {"User" : [],
                         "Assistant" : []}

    def VectorInitiate(self):
        if self._collection.count() > 0:
            return
        self._reader.ReadFile()
        # Read data file

        pages_datas = self._reader.GetPagesData()

        chunks = []
        metadatas = []
        # Create collection name rag

        for page_data in pages_datas:
            page_chunks = chunk_text(page_data["text"])

            for chunk in page_chunks:
                chunks.append(chunk)
                metadatas.append({
                    "source": page_data["source"],
                    "page" : page_data["page"],
                })

        self._collection.add (
            ids=[str(i) for i in range(len(chunks))],
            documents=chunks,
            embeddings=embed(chunks),
            metadatas=metadatas
        )

    def Asking(self, query):
        results = retrieve(self._collection, query)
        return results

    def FormatHistory(self):
        history_text = ""

        for user_msg, assistant_msg in zip(self._history["User"], self._history["Assistant"]):
            history_text += f"User: {user_msg}\nAssistant: {assistant_msg}\n"
        return history_text

    def Rag_Answering(self, question):
        history_text = self.FormatHistory()
        refined_question = refine_question(question, history_text)
        context = self.Asking(refined_question)
        # Show the related context
        # context = compress_context(refined_question, context)
        # Make the context more value
        # It's worked not as i expected ;/

        if self._history["User"]:
            results = rag_answering(question, context, history_text)
        else:
            results = rag_answering(question, context)

        if len(self._history["User"]) == LIMIT_HISTORY:
            self._history["User"].pop(0)
            self._history["Assistant"].pop(0)

        self._history["User"].append(question)
        self._history["Assistant"].append(results)
        return results

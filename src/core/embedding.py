import ollama

def embed(text):
    return ollama.embed(model="bge-m3", input=text)["embeddings"]


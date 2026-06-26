import ollama

def embed(text):
    return ollama.embed(model="bge-m3", input=text)["embeddings"]
    # call ollama with model bge-m3 to embedding the full_text


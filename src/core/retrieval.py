from .embedding import embed

def retrieve(collection, query, k=4):
    # find k paragraph in collection
    question_embedding = embed(query)
    # Embedding the query -> find by distance

    res = collection.query(
        query_embeddings=question_embedding,
        n_results=k
    )
    # Retrieve the k top vector

    documents = res["documents"][0]
    return "\n\n".join(documents)
    # add all vector -> one for clean
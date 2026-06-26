from core.embedding import embed

def retrieve(collection, query, k=4):
    # find k paragraph in collection
    question_embedding = embed(query)
    # Embedding the query -> find by distance

    res = collection.query(
        query_embeddings=question_embedding,
        n_results=k
    )
    # Retrieve the k top vector

    return res["documents"]
from .embedding import embed

def retrieve(collection, query, k=4):
    # find k paragraph in collection
    question_embedding = embed(query)
    # Embedding the query -> find by distance

    res = collection.query(
        query_embeddings=question_embedding,
        n_results=k,
        include=["documents", "metadatas", "distances"]
    )
    
    # Retrieve the k top vector
    documents = res["documents"][0]
    metadatas = res["metadatas"][0]
    distances = res["distances"][0]

    contexts = []

    for i, doc in enumerate(documents):
        metadata = metadatas[i] or {}
        source = metadata.get("source", "unknown")
        page = metadata.get("page", "unknown")
        distance = distances[i]

        contexts.append(
            f"[Nguồn: {source}, trang: {page}, distance: {distance:.4f}]\n{doc}"
        )

    return "\n\n".join(contexts)
    # add all vector -> one for clean
def retrieve_chunks(query, store, k=4):
    docs = store.similarity_search(query, k=k)

    return [
        {
            "content": doc.page_content,
            "source": doc.metadata.get("source", "unknown")
        }
        for doc in docs
    ]
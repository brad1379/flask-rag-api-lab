CHROMA_PATH = "chroma_db"
COLLECTION_NAME = "customer_success_knowledge"
DEFAULT_TOP_K = 3


def get_chroma_collection(path=CHROMA_PATH, collection_name=COLLECTION_NAME):
    """Return a persistent Chroma collection for manual local testing."""
    import chromadb

    client = chromadb.PersistentClient(path=path)

    return client.get_or_create_collection(collection_name)


def format_chroma_results(results):
    """Normalize Chroma query results into context chunk dictionaries.

    Chroma query results often look like:
        {
            "ids": [["chunk-1"]],
            "documents": [["Text"]],
            "metadatas": [[{"source_id": "SRC-1"}]],
            "distances": [[0.12]]
        }
    """
    # TODO: Handle nested Chroma result lists.
    ids = results['ids'][0]
    documents = results['documents'][0]
    metadatas = results['metadatas'][0]
    distances = results['distances'][0]

    chunks = []

    for i in range(len(ids)):
        document = documents[i]
        if document is None:
            continue
        if document.strip() == "":
            continue

        metadata = metadatas[i]
        source_id = metadata.get('source_id')
        title = metadata.get('title')
        category = metadata.get('category')
        section = metadata.get('section')
        chunk = {
            "id": ids[i],
            "text": document,
            "source_id": source_id,
            "title": title,
            "category": category,
            "section": section,
            "distance": distances[i]
        }
        chunks.append(chunk)

    return chunks


def retrieve_context(question, collection=None, top_k=DEFAULT_TOP_K):
    """Retrieve context chunks for a user question.

    Tests may pass a fake collection. Manual use should call Chroma.
    """

    question = question.strip()
    if question == "":
        return []

    if collection is None:
        collection = get_chroma_collection()

    results = collection.query(
        query_texts=[question], 
        n_results=top_k, 
        include=["documents", "metadatas", "distances"]
        )
    chunks = format_chroma_results(results)

    return chunks

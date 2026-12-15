

import chromadb

from embeddings import generate_embeddings


client = chromadb.PersistentClient(
    path="./chroma_db"
)


def get_collection(document_id):

    collection_name = "doc_" + document_id[:16]

    collection = client.get_or_create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"}
    )

    return collection


def store_chunks(chunks, document_id):

    collection = get_collection(document_id)

    # Avoid adding the same document repeatedly
    if collection.count() > 0:
        return

    texts = [chunk["text"] for chunk in chunks]

    embeddings = generate_embeddings(texts)

    ids = [
        f"chunk_{i}"
        for i in range(len(chunks))
    ]

    metadatas = [
        {"page": chunk["page"]}
        for chunk in chunks
    ]

    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )


def search_chunks(question, document_id, top_k=4):

    collection = get_collection(document_id)

    if collection.count() == 0:
        return []

    question_embedding = generate_embeddings(
        [question]
    )

    results = collection.query(
        query_embeddings=question_embedding,
        n_results=min(top_k, collection.count())
    )

    retrieved_chunks = []

    for text, metadata in zip(
        results["documents"][0],
        results["metadatas"][0]
    ):

        retrieved_chunks.append({
            "text": text,
            "page": metadata["page"]
        })

    return retrieved_chunks

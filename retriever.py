import numpy as np
from embeddings import documents, embeddings, model

# ---------------------------------------------------
# Retrieval Function
# ---------------------------------------------------

def retrieve_debug_solution(user_query, top_k=3):

    # Convert query into embedding
    query_embedding = model.encode(user_query)

    similarity_scores = []

    # Compare query with stored embeddings
    for i, embedding in enumerate(embeddings):

        similarity = np.dot(query_embedding, embedding) / (
            np.linalg.norm(query_embedding) *
            np.linalg.norm(embedding)
        )

        similarity_scores.append((i, similarity))

    # Sort by highest similarity
    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Return top matching results
    results = []

    for index, score in similarity_scores[:top_k]:

        results.append({
            "issue": documents[index]["issue"],
            "root_cause": documents[index]["root_cause"],
            "solution": documents[index]["solution"],
            "similarity_score": round(score, 4)
        })

    return results
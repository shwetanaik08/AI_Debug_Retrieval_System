from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Store data
documents = []

# Read debug knowledge base
with open("debug_data.txt", "r") as file:

    for line in file:

        parts = line.strip().split("|")

        if len(parts) == 3:

            issue = parts[0]
            root_cause = parts[1]
            solution = parts[2]

            documents.append({
                "issue": issue,
                "root_cause": root_cause,
                "solution": solution
            })

# Generate embeddings
issue_texts = [doc["issue"] for doc in documents]

embeddings = model.encode(issue_texts)

print("\nEmbeddings Generated Successfully!")

# Export variables
__all__ = ["documents", "embeddings", "model"]
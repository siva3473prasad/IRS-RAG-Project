from embeddings.embedding_generator import (
    EmbeddingGenerator
)

embedder = EmbeddingGenerator()

vector = embedder.generate_embedding(
    "What are UPS requirements?"
)

print(len(vector))
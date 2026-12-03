
import math

def dot_product(a, b):
    if len(a) != len(b):
        raise ValueError("Vectors must have equal dimensions")
    return sum(x * y for x, y in zip(a, b))

def vector_norm(vector):
    return math.sqrt(sum(x * x for x in vector))

def cosine_similarity(a, b):
    if len(a) != len(b):
        raise ValueError("Vectors must have equal dimensions")
    norm_a = vector_norm(a)
    norm_b = vector_norm(b)
    if norm_a == 0 or norm_b == 0:
        raise ValueError("Zero vector is not allowed")
    return dot_product(a, b) / (norm_a * norm_b)

def search(query, sentences, vectors, top_k=3):
    if len(sentences) != len(vectors):
        raise ValueError("Each sentence must have one vector")
    if top_k <= 0:
        raise ValueError("top_k must be greater than 0")

    for vector in vectors:
        if len(query) != len(vector):
            raise ValueError("Query and document dimensions must match")
    results = []

    for sentence, vector in zip(sentences, vectors):
        score = cosine_similarity(query, vector)
        results.append((sentence, score))
    results.sort(key=lambda item: item[1], reverse=True)
    return results[:top_k]

sentences = [
    "AI is changing technology",
    "Machine learning uses data",
    "Football is a popular sport",
    "I enjoy playing cricket",
    "I love eating pizza"
]
vectors = [
    [0.9, 0.1, 0.0],
    [0.8, 0.2, 0.0],
    [0.1, 0.9, 0.0],
    [0.2, 0.8, 0.0],
    [0.0, 0.1, 0.9]
]

query = [1.0, 0.1, 0.0]
results = search(query, sentences, vectors, top_k=3)
print("Top 3 results:")
for sentence, score in results:
    print(f"{score:.3f} - {sentence}")

query2 = [0.1, 1.0, 0.0]
print("\nSports search:")
results2 = search(query2, sentences, vectors, top_k=3)
for sentence, score in results2:
    print(f"{score:.3f} - {sentence}")

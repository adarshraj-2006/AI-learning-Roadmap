import math

def dot_product(a,b):
    if len(a) !=len(b):
        raise ValueError("Vectors must be of the same length")
    return sum(x*y for x,y in zip(a,b))

def vector_norms(vector):
    return math.sqrt(sum(x*x for x in vector))

def cosine_similarity(a,b):
    norm_a = vector_norms(a)
    norm_b = vector_norms(b)
    if norm_a==0 or norm_b==0:
        raise ValueError("Vectors must not be zero vectors")
    return dot_product(a,b)/(norm_a*norm_b)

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

query=[1.0,0.1,0.0]
results=[]

for sentence,vectors in zip(sentences,vectors):
    sim=cosine_similarity(query,vectors)
    results.append((sim,sentences))

results.sort(reverse=True)

for score, sentence in results:
    print(f"{sim:.3f} - {sentence}")
# Dot Product, Cosine Similarity & Tiny Search Engine

import math

def dot_product(a,b):
    if len(a) != len(b):
        raise ValueError("Vectors must be of the same length")
    return sum(x*y for x,y in zip(a,b))
print(dot_product([1,2,3],[4,5,6]))

def vector_norms(vector):
   return math.sqrt(sum(x*x for x in vector))

def cosine_similarity(a,b):
    norm_a = vector_norms(a)
    norm_b = vector_norms(b)
    if norm_a==0 or norm_b==0:
        raise ValueError("Vectors must not be zero vectors")
    return dot_product(a,b)/(norm_a*norm_b)

a = [1, 2, 3]
b = [4, 5, 6]

print(cosine_similarity(a, b))

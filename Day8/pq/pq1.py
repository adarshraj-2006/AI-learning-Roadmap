import math

def vector_add(a,b):
    result=[]
    for i in range(len(a)):
        result.append(a[i]+b[i])
    return result
def vector_subtract(a,b):
    result=[]
    for i in range(len(a)):
        result.append(a[i]-b[i])
    return result
def scalar_multiply(scalar, vector):
    result = []
    for value in vector:
        result.append(scalar * value)
    return result
def vector_norm(vector):
    total = 0
    for value in vector:
        total += value ** 2
    return math.sqrt(total)

a = [1, 2, 3,6]
b = [4, 5, 6,7]

print("Addition:", vector_add(a, b))
print("Subtraction:", vector_subtract(a, b))
print("Scalar multiplication:", scalar_multiply(3, a))
print("Norm:", vector_norm([3, 4]))
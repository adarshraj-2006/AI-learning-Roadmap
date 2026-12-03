Scalars, vectors, norms; code vector operations. Practical task: Implement vector addition/subtraction, scalar multiplication, and norm without NumPy.

1. Scalar vs Vector
A scalar is a single number, while a vector contains multiple numbers.
In machine learning, a student's features could be represented as:
{x}=[85,90,78]
This vector might represent marks in three subjects.

Vector addition
Add corresponding elements of two vectors.
\mathbf{a}=[1,2,3]
\mathbf{b}=[4,5,6]
\mathbf{a}+\mathbf{b}=[5,7,9]


Vector subtraction
Subtract corresponding elements.
mathbf{a}-mathbf{b}=[-3,-3,-3]


Scalar multiplication
Multiply every element by a scalar.
3[1,2,3]=[3,6,9]


Vector norm
The norm measures the magnitude or length of a vector.

The most common norm is the Euclidean norm (L2 norm).
||v||=sq root(v1^2 + v2^2 + v3^2 + ..... + vn^2)

![alt text](image.png)

import math

def f(x):
    return x**2

def derivative(f, x, h=0.0001):
    return (f(x + h) - f(x)) / h

for x in [1,2,3,4,5,5,6,7]:
    appr=derivative(f,x)

    print(
        f"x={x}, "
        f"Approx={appr:.5f}, "
    )

#central difference method
def derivative(f, x, h=0.0001):
    return (f(x + h) - f(x - h)) / (2 * h)
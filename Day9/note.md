<!-- Functions and derivatives; numerical differentiation. Practical task: Approximate derivative of f(x)=x² using finite differences; compare with 2x. -->
**A derivative tells us how fast a function's output changes when its input changes.**
For example:
if 
   f(x)=x^2
Its exact derivative is:

    f'(x)=2x

## Numerical differentiation
:Instead of calculating the derivative mathematically, we can approximate it using nearby values of the function.

forward difference formula is:
                              
                f'(x)=(f(x + h) - f(x)) / h

                where 
                        x is the point where we calculate the derivative.
                        h is a very small step, such as 0.0001.
                        f(x+h) is the function value slightly ahead of x.

## central difference method
def derivative(f, x, h=0.0001):
    return (f(x + h) - f(x - h)) / (2 * h)

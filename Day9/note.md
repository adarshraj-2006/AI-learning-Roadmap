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

## Partial Derivatives and Gradients

When a function has multiple variables, a partial derivative measures how the output changes when one variable changes while the other remains constant.

                     f(x,y)=x^2 + y^2

                     calc two partial derivative
                     with resp to x ,treat y as constant
                          df/dx=2x
                     with resp to y,treat x as constant
                          df/dy=2y

## Gradient

A gradient combines all partial derivatives into one vector.

nabla f(x,y)=\begin{bmatrix} 2x\\ 2y \end{bmatrix}

Visualize gradient directions using Matplotlib
<!-- We'll use:
- numpy.meshgrid() to generate coordinate points.
- np.gradient is not needed because we already know the derivatives.
- plt.contour() to display function values.
- plt.quiver() to draw gradient arrows. -->



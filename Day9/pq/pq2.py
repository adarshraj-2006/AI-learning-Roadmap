#  Partial derivatives and gradients; visualize a simple 2D function. 
import numpy as np
import matplotlib.pyplot as plt

x=np.linspace(-5, 5, 100)
y=np.linspace(-5, 5, 100)

x,y=np.meshgrid(x,y)
z=x**2 + y**2

u=2*x
v=2*y

plt.contour(x,y,z,levels=20)
plt.quiver(x,y,u,v,color='green')

plt.xlabel('x')
plt.ylabel('y')
plt.title('Gradient of f(x,y)=x ^ 2 + y ^ 2')
plt.show()

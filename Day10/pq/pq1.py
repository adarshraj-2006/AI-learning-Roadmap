# Simulate 1,000 Coin Flips

import numpy as np
import matplotlib.pyplot as plt

flips = np.random.choice(['head','tail'],size=1000)

heads=np.sum(flips=='head')
tails=np.sum(flips=='tail')

estimated_prob=[heads/1000,tails/1000]
expected_prob=[0.5,0.5]

x=['head','tail']

plt.bar(x,estimated_prob,label='Estimated Prob')
plt.axhline(y=0.5,color='r',linestyle='--',label='Expected Prob')

plt.xlabel('Coin Flip Outcome')
plt.ylabel('Probability')
plt.title('Coin Flip Simulation')
plt.legend()
plt.grid()
plt.show()
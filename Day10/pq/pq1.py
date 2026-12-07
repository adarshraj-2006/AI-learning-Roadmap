# Simulate 1,000 Coin Flips

import numpy as np

flips = np.random.choice(['head','tail'],size=1000)

heads=np.sum(flips=='head')
tails=np.sum(flips=='tail')

print("Number of heads:",heads)
print("Number of tails:",tails)
print("probability of heads:",heads/1000)
print("probability of tails:",tails/1000)
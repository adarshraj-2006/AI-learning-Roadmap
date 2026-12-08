import numpy as np
import matplotlib.pyplot as plt
experiments=10000
success_count=0
for i in range(experiments):
    flips=np.random.choice(['head','tail'],size=10)
    for j in range(8):
        if flips[j]=='head' and flips[j+1]=='head' and flips[j+2]=='head':
            success_count +=1
            break


estimated_prob=success_count/experiments
expected_prob=274/1024
x=['Estimated prob','Expected prob']
plt.bar(x,[estimated_prob,expected_prob],color=['blue','red'])

plt.xlabel("Probability ")
plt.ylabel("Value of probability")
plt.title("Estimated vs Expected Probability of 3 Consecutive Heads in 10 Flips")
plt.grid()
plt.show()
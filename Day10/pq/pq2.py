import numpy as np

dice_rolls=np.random.choice([1,2,3,4,5,6],size=1000)

count_1=np.sum(dice_rolls==1)
count_2=np.sum(dice_rolls==2)
count_3=np.sum(dice_rolls==3)
count_4=np.sum(dice_rolls==4)
count_5=np.sum(dice_rolls==5)
count_6=np.sum(dice_rolls==6)

print("Number of 1s:",count_1)
print("Number of 2s:",count_2)      
print("Number of 3s:",count_3)
print("Number of 4s:",count_4)
print("Number of 5s:",count_5)
print("Number of 6s:",count_6)  
print("Probability of 1s:",count_1/1000)
print("Probability of 6s:",count_6/1000)
import matplotlib.pyplot as plt
import numpy as np

x=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
y1 = [25,40,75,80,95,110,180,250,290,300,350,370]
y2 = [10,25,45,75,95,125,150,175,185,215,225,255]

plt.plot(x,y1,'r',label='Person 1')
plt.plot(x,y2,'b',linestyle='dashed',label='Person 2')
plt.ylim(35,290)
plt.xlabel('Month')
plt.ylabel('Savings amount ($)')
plt.title('Amount saved in a year')
plt.legend(loc='upper right')
plt.fill_between(x,y1,y2,color='orange',alpha=0.7)
plt.show()
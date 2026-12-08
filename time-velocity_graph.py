import matplotlib.pyplot as plt

#data lists
x1=[1,2,3,4,5,6,7,8,9]
y1 = [2,4,6,8,10,12,14,16,18]
y2 = [1,5,9,11,18,25,27,34,40]

plt.plot(x1,y1,linestyle='dashed',marker='o',label='object1',color='green')
plt.plot(x1,y2,linestyle='dashed',marker='o',label='object2',color='red')
plt.title('velocity-time graph:')
plt.xlim(0,9)
plt.ylim(0,45)
plt.legend()
plt.fill_between(x1,y1,y2,color='pink',alpha=0.8)
plt.show()
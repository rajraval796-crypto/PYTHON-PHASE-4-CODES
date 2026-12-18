import matplotlib.pyplot as plt

x=["A","B","C","D"]
z=[100,99,30,78]
col=["red","blue","green","yellow"]
# plt.bar(x,z,width=1,color=col)
plt.barh(x,z,height=0.5,color=col)

plt.show()
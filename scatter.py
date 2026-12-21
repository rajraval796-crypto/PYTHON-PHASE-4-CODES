import matplotlib.pyplot as plt

x=[10,20,30,40]
y=[-11,99,2,5]
z=[100,99,30,78]
col=["red","blue","green","yellow"]
si=[500,600,800,1000]
plt.scatter(x,y,s=si,color=col,alpha=0.5,cmap="coolwarm")
plt.scatter(x,z,color="black",alpha=0.5)
plt.grid()
plt.colorbar()
# plt.xlabel("NAME")
# plt.ylabel("MARKS")
# plt.title("MARKSHEET")
# plt.show()

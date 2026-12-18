import matplotlib.pyplot as plt

x=["A","B","C","D"]
z=[25,25,25,25]
col=["black","green","black","green"]
e=[0.5,0,0,0]
plt.pie(z,labels=x,colors=col,autopct="%.1f",startangle=135,explode=e)
plt.legend()
plt.show()
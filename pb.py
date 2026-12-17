import numpy as np
a= [[12, 18, 15, 20],
[22, 25, 28, 30],
[10, 14, 13, 16],
[30, 35, 33, 38],
[18, 20, 22, 25]]
sales=np.array(a)
print(sales)
print("-"*70)

#task1
m=np.max(sales[0:,-1])
print(m)
print("-"*70)

#task2
b= [25, 28, 30, 35]
c= [14, 18, 20, 22]
Product_6=np.array(b).reshape(1,4)
Product_7=np.array(c).reshape(1,4)
con1=np.concatenate((sales,Product_6),axis=0)
print("-"*70)
print(con1)

new_sales=np.concatenate((con1,Product_7),axis=0)
print(new_sales)
print("-"*70)

#task3
mini=np.min(new_sales[5])
print(mini)
print("-"*70)

#task4
f=np.sum(new_sales[0:],axis=1).reshape(7,1)
final_sales=np.concatenate((new_sales,f),axis=1)
print(final_sales)
print("-"*70)

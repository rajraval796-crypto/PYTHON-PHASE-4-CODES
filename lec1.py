import numpy as np
#--------------------------------------- 0 dimension array --------------------------------------

# a=[10]
# b=np.array(a)
# print(a)
# print(b)
# print(f"THE DIMENSION OF ARRAY IS :{b.ndim}")
# print(f" THE SIZE OF ARRAY IS :{b.size}")
# print(b.shape)
# print(b[0])

#--------------------------------------- 1 dimension array --------------------------------------

# a=[10,20,30,40]
# b=np.array(a)
# print(a)
# print(b)
# print(f"THE DIMENSION OF ARRAY IS :{b.ndim}")
# print(f" THE SIZE OF ARRAY IS :{b.size}")
# print(b.shape)
# print(b[-2])

#--------------------------------------- 2 dimension array --------------------------------------

# a=[[10,20,30],[40,50,60],[70,80,90]]
# b=np.array(a)
# print(a)
# print(b)
# print(f"THE DIMENSION OF ARRAY IS :{b.ndim}")
# print(f" THE SIZE OF ARRAY IS :{b.size}")
# print(b.shape)
# print(b[0,0::-1])
# print(b[::-1,::-1])

#--------------------------------------- 3 dimension array --------------------------------------

# a=[[]]
# b=np.array(a)
# print(a)
# print(b)
# print(f"THE DIMENSION OF ARRAY IS :{b.ndim}")
# print(f" THE SIZE OF ARRAY IS :{b.size}")
# print(b.shape)
# print(b[0])

#--------------------------------------- concatenation array --------------------------------------

x=np.arange(10).reshape(2,-1)
y=np.arange(10,20).reshape(2,-1)
print(x)
print(y)
new=np.concatenate((x,y),axis=1)
print(new)
new2=np.concatenate((x,y),axis=0)
print(new)
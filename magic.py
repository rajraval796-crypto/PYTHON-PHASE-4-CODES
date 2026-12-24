# class Demo():
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#     def __add__(self, other):
#         f=self.a+other.b
#         print(f)
#         s=self.b+other.a
#         print(s)
# d1=Demo(10,20)
# d2=Demo(100,200)
# d1+d2

# class Mul():
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#     def __mul__(self,other):
#         fm=self.a*other.b
#         print(fm)
#         sm=self.b*other.a
#         print(sm)
# d1=Mul(10,20)
# d2=Mul(4,2)
# d1*d2

class Greater():
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def __gt__(self,other):
        if self.a==other.a:
            if self.b>other.b:
                return True
            else:
                return False
        elif self.a>other.a:
            return True
        else:
            return False
g1=Greater(10,20)
g2=Greater(4,2)
print(g1>g2)
import matplotlib.pyplot as plt

st=["A","B","C","D","E"]
mr=[10,70,10,70,10]
plt.subplot(2,4,1)
plt.plot(st,mr,marker="*",ms=4,mec="red",mfc="beige",color="yellow",linewidth=4,linestyle=":")
plt.xlabel("STUDENT NAME")
plt.ylabel("STUDENT MARKS")
plt.title("MARKBOARD")
plt.subplot(2,4,2)
plt.scatter(st,mr,color="black",alpha=0.5)
plt.grid()
plt.colorbar()
plt.xlabel("NAME")
plt.ylabel("MARKS")
plt.title("MARKSHEET")
plt.subplot(2,4,3)
plt.bar(st,mr)
plt.subplot(2,4,4)
plt.pie(mr)
plt.plot(2,4,7)
plt.hist(mr)
plt.show()

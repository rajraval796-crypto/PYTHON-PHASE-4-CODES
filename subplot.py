import matplotlib.pyplot as plt

# st=["A","B","C","D","E"]
# mr=[10,70,10,70,10]
# plt.subplot(2,4,1)
# plt.plot(st,mr,marker="*",ms=4,mec="red",mfc="beige",color="yellow",linewidth=4,linestyle=":")
# plt.xlabel("STUDENT NAME")
# plt.ylabel("STUDENT MARKS")
# plt.title("MARKBOARD")
# plt.subplot(2,4,2)
# plt.scatter(st,mr,color="black",alpha=0.5)
# plt.grid()
# plt.colorbar()
# plt.xlabel("NAME")
# plt.ylabel("MARKS")
# plt.title("MARKSHEET")
# plt.subplot(2,4,3)
# plt.bar(st,mr)
# plt.subplot(2,4,4)
# plt.pie(mr)
# plt.plot(2,4,7)
# plt.hist(mr)
# plt.show()

import matplotlib.pyplot as plt

students = [input(f"Enter name of student {i + 1}: ") for i in range(5)]

subjects = [
    "Digital Electronics",
    "Probability and Stochastics",
    "Python",
    "Full Stack Development",
    "IELTS (Reading)",
    "Data Structure",
]

marks = {}

for subject in subjects:
    print(f"\nEnter marks for {subject}:")
    marks[subject] = [
        float(input(f"{student}: "))
        for student in students
    ]

fig, axes = plt.subplots(2, 3, figsize=(15, 8))
axes = axes.flatten()

for ax, subject in zip(axes, subjects):
    ax.bar(students, marks[subject])
    ax.set_title(subject)
    ax.set_xlabel("Students")
    ax.set_ylabel("Marks")
    ax.tick_params(axis="x", rotation=30)

fig.suptitle("Marks of Five Students Across Six Subjects", fontsize=16)
fig.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()

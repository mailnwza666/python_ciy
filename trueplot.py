import matplotlib.pyplot as plt

fruit = ['apple','banana','orange','mango','strawberry','blueberry','water melon']
student = [6,11,8,9,12,15,9]

plt.plot(fruit, student, marker='o', color='blue')
plt.title('student fruit')
plt.xlabel('fruit')
plt.ylabel('student')
plt.ylim(1,15)

highest = max(student)
lowest = min(student)
average = sum(student) / len(student)

print('highest', highest)
print('lowest', lowest)
print('average', average)

plt.show()

for i in range(len(fruit)):
    if student[i] >= 10:
        print(fruit[i], 'favor')

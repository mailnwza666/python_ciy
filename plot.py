import matplotlib.pyplot as plt

fruit = ['apple','banana','orange','mango']
student = [5,12,7,9]

plt.bar(fruit, student, color='blue')
plt.title('student fruit')
plt.xlabel('fruit')
plt.ylabel('student')
plt.show()

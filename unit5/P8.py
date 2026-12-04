
import matplotlib.pyplot as plt

students = ['Rahul', 'Priya', 'Aarav', 'Sneha']

marks = [85, 90, 75, 95]

plt.figure(figsize=(7, 5))
plt.plot(students, marks, marker='o')
plt.title("Student Marks - Line Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.xticks(rotation=30)
plt.show()

plt.figure(figsize=(7, 5))
plt.bar(students, marks)
plt.title("Student Marks - Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.xticks(rotation=30)
plt.show()

marks_list = [85, 90, 75, 95, 80, 85, 90, 70, 95, 80]

plt.figure(figsize=(7, 5))
plt.hist(marks_list, bins=5, edgecolor='black')
plt.title("Student Marks - Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

subjects = ['Python', 'DBMS']
subject_marks = [180, 150]

plt.figure(figsize=(7, 5))
plt.pie(subject_marks, labels=subjects,
        autopct='%1.1f%%', startangle=90)
plt.title("Subject Marks - Pie Chart")
plt.show()

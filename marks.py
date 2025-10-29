marks = []

n = int(input("Enter number of students: "))

for i in range(n):
    mark = float(input(f"Enter marks of student {i+1}: "))
    marks.append(mark)

print("\nAverage Marks:", sum(marks)/n)
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))

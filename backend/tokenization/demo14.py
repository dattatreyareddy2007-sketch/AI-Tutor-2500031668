n = int(input("Enter the number of entries (n): "))
students = {}
for i in range(n):
    key = input("Enter key")
    value = input("Enter value")
    students[key] = value

print("students data:")
for key, value in students.items():
    print(f"{key}: {value}")
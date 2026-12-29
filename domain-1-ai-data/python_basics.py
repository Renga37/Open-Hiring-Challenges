"""Python fundamentals: variables, types, operators, and console I/O."""

name = "Renganathan"
age = 19
cgpa = 8.5
is_student = True

print(name, type(name))
print(age, type(age))
print(cgpa, type(cgpa))
print(is_student, type(is_student))

a, b = 20, 6
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Remainder:", a % b)
print("Power:", a ** b)

user_name = input("Enter your name: ").strip()
user_age = int(input("Enter your age: "))
print("Name:", user_name)
print("Age:", user_age)
print("Next year age:", user_age + 1)

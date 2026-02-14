# Exercise Solutions: Python Basics

## Exercise 1: Hello, Name!
```python
name = input("What is your name? ")
print("Hello, " + name + "!")
print("Your name in uppercase:", name.upper())
print("Your name in lowercase:", name.lower())
print("Your name in title case:", name.title())
```

## Exercise 2: Calculator Challenge
```python
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Cannot divide by zero!")
```

## Exercise 3: Personal Information
```python
name = input("What is your name? ")
age = input("How old are you? ")
favorite_color = input("What is your favorite color? ")
favorite_food = input("What is your favorite food? ")
fun_fact = input("Tell me a fun fact about yourself: ")

print(f"Hello! My name is {name}. I am {age} years old.")
print(f"My favorite color is {favorite_color} and my favorite food is {favorite_food}.")
print(f"Fun fact: {fun_fact}")
```

## Exercise 4: Data Type Conversion
```python
string_number = input("Enter a number: ")
integer_number = int(string_number)
result = integer_number * 5
final_result = str(result)
print("The result is:", final_result)
```

## Exercise 5: Variable Practice
```python
student_name = "Alice"
student_age = 10
student_grade = 5
student_subject = "Math"

print(f"{student_name} is in grade {student_grade} and loves {student_subject}.")

student_age = 11  # Reassigning the variable
print(f"{student_name} is now {student_age} years old.")
```

## Exercise 6: Problem-Solving Challenge

**Scenario:** A library management system

**Variables needed:**
- book_title (string)
- book_author (string)
- book_isbn (string)
- book_available (boolean)
- book_pages (integer)
- book_genre (string)

**How they would be used:**
The program would track books in a library, checking if they're available, displaying information about them, and managing inventory. Variables would store all the relevant information about each book so that the system can efficiently organize and retrieve book details.

**What the program would do:**
- Add new books to the library
- Check if books are available
- Display book information
- Update book status when borrowed or returned
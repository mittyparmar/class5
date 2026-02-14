# Exercise Solutions: Variables & Input

## Exercise 1: Personal Profile Generator
```python
name = input("What is your name? ")
age = input("How old are you? ")
favorite_color = input("What is your favorite color? ")
favorite_food = input("What is your favorite food? ")

print(f"Profile:")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Favorite Color: {favorite_color}")
print(f"Favorite Food: {favorite_food}")
```

## Exercise 2: Temperature Converter
```python
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C is equal to {fahrenheit}°F")
```

## Exercise 3: Simple Quiz Program
```python
print("Welcome to the Quiz!")
score = 0

# Question 1
answer1 = input("What is the capital of France? ")
if answer1.lower() == "paris":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

# Question 2
answer2 = input("What is 2 + 2? ")
if answer2 == "4":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

# Question 3
answer3 = input("What is the largest planet? ")
if answer3.lower() == "jupiter":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

print(f"You scored {score} out of 3!")
```

## Exercise 4: Data Processing Challenge
```python
numbers = []
for i in range(5):
    num = float(input(f"Enter number {i+1}: "))
    numbers.append(num)

total = sum(numbers)
average = total / len(numbers)
maximum = max(numbers)

print(f"Numbers: {numbers}")
print(f"Sum: {total}")
print(f"Average: {average}")
print(f"Maximum: {maximum}")
```

## Exercise 5: Input Validation Practice
```python
while True:
    try:
        age = int(input("Enter your age (1-120): "))
        if 1 <= age <= 120:
            print(f"Your age is {age}")
            break
        else:
            print("Age must be between 1 and 120")
    except ValueError:
        print("Please enter a valid number")
```

## Exercise 6: Problem-Solving Challenge

**Application:** Online shopping cart system

**Types of input needed:**
- Product names (text)
- Product prices (numbers)
- Quantity (numbers)
- Customer information (text and numbers)
- Payment details (text and numbers)

**How it validates and processes input:**
- Checks that prices are positive numbers
- Validates that quantities are whole numbers
- Ensures email addresses follow proper format
- Verifies credit card numbers using checksum algorithms
- Checks that required fields are not empty

**Why good input handling is important:**
Good input handling prevents errors, protects data integrity, and ensures a smooth user experience. It prevents crashes, protects against malicious input, and makes the application more reliable and user-friendly.
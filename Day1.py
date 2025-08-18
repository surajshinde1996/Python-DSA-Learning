# Day 1 - Python Basics Practice
# Author: Suraj Inde
# Date: 17-Aug-2025

# 1. Print your name, age, and city
name = "Suraj"
age = 27
city = "Solapur"
print(name, age, city)

# 2. Practice with Boolean
is_developer = True
print("Are you a developer?", is_developer)

# 3. Create a list of 3 movies and print the second movie
movies = ["3 Idiots", "Sholay", "Kantara"]
print("Second movie is:", movies[1])

# 4. Small input practice 
"""
fav_color = input("Enter your favorite color: ")
print("Your favorite color is", fav_color)
"""

# 5. Create a dictionary with 3 key-value pairs and print it
person_info = { "name": "Suraj", "age": 27, "city": "Solapur" }
print("Person Info:", person_info)

# 6 Print the following exactly as shown: 
""" Hello Suraj
I am learning Python
Day 1 - Basics
"""

print("Hello Suraj\nI am learning Python\nDay 1 - Basics")

# 7. Print the text "Python is fun!" 3 times using only one print statement.
print("Python is fun!\n" * 3)
print("Python is fun!","Python is fun!","Python is fun!", sep='\n')

# 8 Create variables for: Your name, Your age, A boolean value (True if you like Python, else False)

name = "Suraj"
age = 28
likes_python = False

print("Name:", name)
print("Age:", age)
print("Do I like Python?:", likes_python)

# 9. Change the age variable to your age after 5 years, then print

age = 25
new_age = age + 5
print(f"In 5 years, I will be {new_age} years old.")

# 10. Ask the user their favorite color using input().

fav_color = input("Enter your favorite color: ")
print("Your favorite color is", fav_color)

# 11. Ask the user for two numbers and print their sum.

num1 =input("Enter first number: ")
num2 = input("Enter second number: ")
print("Sum of the two numbers is:", int(num1) + int(num2))
print("Subtraction of the two numbers is:", int(num1) - int(num2))
print("Multiplication of the two numbers is:", int(num1) * int(num2))
print("Division of the two numbers is:", int(num1) / int(num2))


# 12 Calculator mini project
 
print("--Simple Calculator--")

while True:

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("Choose an operation:\n")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Floor Division (//)")
    print("6. Reminder (%)")

    choice = input("Enter your choice (1-6): ")

    match choice:
        case '1':
            result = num1 + num2
            print(f"The result of {num1} + {num2} is: {result}")

        case '2':
            result = num1 - num2    
            print(f"The result of {num1} - {num2} is: {result}")
        case '3':
            result = num1 * num2
            print(f"The result of {num1} * {num2} is: {result}")
        case '4':
            if num2 != 0:
                result = num1 / num2
                print(f"The result of {num1} / {num2} is: {result}")
            else:
                print("Error: Division by zero is not allowed.")
        case '5':
            result = num1 // num2
            print(f"The result of {num1} // {num2} is: {result}")
        case '6':
            result = num1 % num2
            print(f"The result of {num1} % {num2} is: {result}")
        case _:
            print("Invalid choice. Please select a valid operation.")
    cont = input("Do you want to perform another calculation? (yes/no): ").strip().lower()
    if cont != 'yes':
        print("Thank you for using the calculator. Goodbye!")
        break   
    
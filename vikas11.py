# check if a number is positive, negative, or zero
'''number = int(input("Enter a number:"))
if number > 0:
    print("the number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")
#2. find the largest of three numbers
a = int(input(""))
b = int(input(""))
c = int(input(""))
if a>b and a>c:
    print(f"The lagest number is {a}.")
elif b>c:
    print(f"The largest number is{b}.")
else:
    print(f"The largest number is {c}.")
#3. check if a year is leap year
year = int(input("Enter a year:"))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print(f"{year} is a leap year.")
        else:
            print(f"{year} is not a leap year.")
    else:
        print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
#4. simple calculator using if-elif-else
num1 = float(input("Enter the first number:"))
num2 = float(input("Ente the second number:"))
operation = input("Enter operation(+,-,*,/):")

if operation == "+":
    print(f" Result: {num1+num2}")
elif operation == "-":
    print(f"Result:{num1-num2}")
elif operation == "*":
    print(f"Result:{num1*num2}")
elif operation == "/":
    if num2!=0:
        print(f"Result:{num1/num2}")
    else:
        print(f"Division by zero is not allowed.")
else:
    print("Invalid operation.")
#5.write a program to check whether a number  is divisible by both 5 and 3.
number = int(input ("Enter a number:"))
if number % 5 == 0 and number % 3 == 0:
    print(f"{number} is divisible by both 5 and 3.")
else:
    print(f"{number} is not divisible by both 5 and 3.")
#6. write a program to check whether a character entered by the is a vowal or consonent
char = input("Enter a single character:").lower()
if len(char) == 1 and char.isalpha():
    if char in 'aeiouAEIOU':
        print(f"'{char}' is a vowel.")
    else:
        print("Invalid input. Please enter a single alphabet.")
#7.write a program to categorize a person's age into child (0-12), teenager(13-19),adult(20-59), and senior(60+)
age = int(input("Enter the person's age:"))

if age < 0:
    print("Invalid age.Age cannot be negative.")
elif 0 <=age <=12:
    print("The person is a child.")
elif 13 <=age<= 19:
    print("The person is a teenager.")
elif 20 <=age <=59:
    print("The person is an adult.")
else:
    print("The person is a senior.")'''
# 8.write a program to calculate the electricity bill based on the following rules:
units = float(input("Enter the number of units consumed:"))

if units < 0:
    print("Invalid input.Units cannot be negative.")
else:
    bill = 0
    if units <=100:
        bill = units * 0.5
    elif units <= 200:
        bill = (100*0.5)+((units-100)*0.75)
    else:
        bill = (100*0.5)+(100*0.75)+((units-200)*1)
    print(f"The total electricity bill is:${bill:.2f}")
#9.write a program to determine if a trianglr is valid based on the lengths of its sides.
side1 = float(input("Enter the length of the frist side:"))
side2 = float(input("Enter the length of the second side:"))
side3  = float(input("Enter the length of the third side:"))
if side1 <= 0 or side2 <= 0 or side3 <= 0:
    print("Invalid input.Side lengths be postive.")
else:
    if (side1 + side2 > side3) and (side1 + side3 > side2) and ( side2 + side3 > side1):
        print("The triangle is valid.")
    else:
        print("The triangle is not valid.")


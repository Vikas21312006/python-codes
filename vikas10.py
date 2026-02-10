#1. if statement
age = 18
if age >=18:
    print("You are eligible to vote.")
#2.if-else statement
number = 5
if number % 2 ==0:
    print("The number is even.")
else:
    print("The nuber is odd.")
#3. nested if statement
age = 18
citizenship ="India"
if age >= 18:
    if citizenship == "India":
        print("You are eligible to vote in India.")
    else:
        print("You are not an Indian citizen.")
else:
    print("You are not eligible to vote")
#4. elif statement
marks = 80
if marks >= 90:
    print("Grade: A+")
elif marks >=80:
    print("Grade:A") 
elif marks >=70:
    print("Grade:B") 
elif marks >=60:
    print("Grade:C") 
else:
    print("Grade:F") 

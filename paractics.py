# Write a program that checks if a given number is positive, negative, or zero.
a = int(input("Enter your number here:"))
if a > 0:
    print("This is positive number.")
elif a < 0:
    print("This is negative number.")
else:
    print("This is Zero number.")        
# <------------------------------------------------------------>

# Take a user’s age as input and display whether they are a minor, adult, or senior citizen.

users = int(input("Enter your age here:"))
if users < 18 and users >=14:
    print("You are too minor for this post.")
elif users >=18 and users <=25:
    print("You are adult now thanks to visit here.")
else:
    print("You are senior citizen.")
# <-------------------------------->
# Write a program that checks if a given year is a leap year.

year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("This is a leap year.")
else:
    print("This is not a leap year.")

# <---------------------------------------->

# Take an integer and check if it’s even or odd.

Input = int(input('Enter your number here:'))
if Input /2==0:
    print("This is even number.")
else:
    print("This is odd number.")  
# <--------------------------------------------->  

# Ask the user for a grade percentage and display the corresponding letter grade (A, B, C, D, F).

grade = float(input("Enter your marks here to check the grade:"))
if grade >= 90:
    print("ohh great you have get 'A' grade. Excellent keep shining.")
elif grade >= 80:
    print("You have get 'B' grade . Not bad.") 
elif grade >= 70:
    print("You have get 'c' garde.")
else:
    print("You have get 'D' grade. keep hardwork to acheieve your goals.")

# <---------------------------------->
  
# Write a program to find the largest of two numbers.
 
num1 = float(input("Enter your first number:"))
num2 = float(input("Enter your 2nd number:"))
if num1>num2:
    print(f"{num1} is greater than {num2}.")
elif num2 > num1:
    print(f"{num2} is greater than {num1}.")
else:
    print(f"Both {num1} and {num2} is equall numbers.")        

# <---------------------------------------->

# Create a program that checks if a given string is a palindrome.

string = input("Enter your word:")
string = string.lower()
if string==string[::-1]:
    print(f"The {string} is palindrome.")
else:
    print(f"The {string} is not palindrome.")   

# <---------------------------------------------->

# Take three sides of a triangle as input and check if they form a valid triangle.
a = float(input("Enter the 1st angle:"))
b = float(input("Enter the 2nd angle:"))
c = float(input("Enter the 3rd angle:"))
if a+b>c and a+c>b and b+c>a:
    print("The given sides form a valid triangle.")
else:
    print("This is not triangle.")    
# <---------------------------------------------->

# Write a program to determine if a given character is a vowel or consonant.

# Ask the user to enter a character
ch = input("Enter a character: ").lower()

# Check if it is a single alphabet character
if len(ch) == 1 and ch.isalpha():
    if ch in "aeiou":
        print("The character is a vowel.")
    else:
        print("The character is a consonant.")
else:
    print("Please enter a single alphabet character.")
# <_______________________________________________________>
# Check if a given number is a multiple of both 3 and 5.
 
num = int(input("Enter the number here:"))
if num %3 ==0 and num %5==0:
    print(f"{num} is multiple of 3 and 5.")
else:
    print(f"{num} is not multiple of 3 and 5.")    

# <------------------------------------------>
# Write a program that takes a temperature in Celsius and checks if it’s freezing, moderate, or hot.
temp = float(input("Enter the temp in celcius:"))
if temp <=0:
    print(f"{temp} is freezing.")
elif temp <=30:
    print(f"{temp} is moderate.")
else:
    print(f"{temp} is hot.")        

# Take two numbers and an operator (+, -, x, /) as input and perform the corresponding operation.

num_1 = float(input("Enter the 1st num:"))
num_2 =  float(input("Enter the 2nd num:"))
operator = input("Enter the operator here like +,-,*,/:")
if operator == "+":
    result = num_1 + num_2
    print(f"{num_1} + {num_2} = {result}")
elif operator == "-":
    result = num_1 - num_2
    print(f"{num_1} - {num_2} = {result}")
elif operator == "*":
    result = num_1 * num_2 
    print((f"{num_1} * {num_2} = {result}"))
elif operator =="/":
    if num_2 !=0:
        result = num_1 / num_2
        print(f"{num_1}/{num_2} = {result}")
    else:
        print("invaild error.")
else:
    print("invaild operators. please only use this +,-,*,/ operators.")                        
# <------------------------------------------------->   

# Check if a year input by the user is a century year.
year = int(input("Enter the year:"))
if year %100 == 0:
    print("century year.")
else:
    print("this is not century year.")
# <------------------------------------>

# Write a program to check if a number is within a specified range.

# Take inputs from the user
num = float(input("Enter a number: "))
lower = float(input("Enter the lower bound of the range: "))
upper = float(input("Enter the upper bound of the range: "))

# Check if the number is within the range
if lower <= num <= upper:
    print(f"{num} is within the range {lower} to {upper}.")
else:
    print(f"{num} is NOT within the range {lower} to {upper}.")

# <----------------------------------------->

# Take the length of three sides and classify the triangle (equilateral, isosceles, or scalene).

side_1 = float(input("Enter the first side: "))
side_2 = float(input("Enter the second side: "))
side_3 = float(input("Enter the third side: "))

# Check if the sides form a valid triangle
if side_1 + side_2 > side_3 and side_1 + side_3 > side_2 and side_2 + side_3 > side_1:
    
    if side_1 == side_2 == side_3:
        print("The triangle is Equilateral.")
    elif side_1 == side_2 or side_2 == side_3 or side_1 == side_3:
        print("The triangle is Isosceles.")
    else:
        print("The triangle is Scalene.")
        
else:
    print("The given sides do not form a valid triangle.")

# <--------------------------------->

# Write a program that asks for an integer and checks if it’s divisible by 2, 3, or both

users = int(input("Enter the integers:"))
if users %2==0 and users %3==0:
    print(f"yes, the given number {users} is divisiable on 2 and 3. ")
elif users %2==0:
    print(f"The given number {users} only divisiable  only on 2.")
elif users %3==0:
    print(f"The given number {users} is divisiable only on 3. ")        
else:
    print(f"The given number {users} is not divisiable on 2 and 3.")    

# <---------------------------------------------------------->

# Take a user’s score and determine if they pass or fail (pass if 50 or above).

scores = float(input("Enter the score here:"))
if scores >=50:
    print("Congratulations, you are Pass.")
else:
    print("You are Fail. Try hard for your future.")    

# <------------------------------------------->

# Check if a string input is uppercase, lowercase, or a mix.
string = input("Enter your word:") 
if string.isupper():
    print("Uppercase")
elif string.islower():
    print("lowercase")
else:
    print("mix")        

# <---------------------------------------->
# Create a program that evaluates if an inputted number is prime.
num = int(input("Enter a number: "))

if num <= 1:
    print("The number is not prime.")
else:
    for i in range(2, num):
        if num % i == 0:
            print("The number is not prime.")
            break
    else:
        print("The number is prime.")
 









# Print numbers from 1 to 20 using a for loop.
# num = 1
# while num <=20:
#     print(num)
#     num+=1
# <------------------------------->
# wwrite a program to print numbers 10 down to 1 using while loop.
# num = 10
# while num >=1:
#     print(num)
#     num-=1
# <------------------------------------->
# write a program to print even numbers between 1 and 50 using while loop.
# i = 1
# while i <= 50:
#     if i % 2 == 0:
#         print("even num:", i)
#     i+=1   
# <-------------------------------------->
 
# write a program that print of n natural numbers.
# For example if n = 5 then output should  be 1+2+3+4+5 = 15
# a = int(input("Enter your number: "))
# sum = 0
# while a>=1:
#     sum = sum+a
#     a = a-1
# print("sum: ",sum) 
# print("a: ",a)   

# write a program print this pattern using while loop.
# *
# * *
# * * *
# * * * *
# i = 1
# while i<=4:
#     print("*" * i)
#     i+=1

# write a program to print multiplication of any number using while loop.
# n = int(input("Enter the num: "))
# i = 1
# while i<=10:
#     print(f"{n} x {i} =  {n*i}")
#     i+=1


#  <------------------------------>

# for i in range(1, 4):
#     print(i)
# else:  # Executed because no break in for
#     print("No Break\n")
# <---------------------------->

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
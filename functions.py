def show_age(name,age):
    print(f"{name} is {age} years old.")
show_age("Faraz",25)    

# <----------------------->

def show_age(name="Faraz",age=25):
    print(f"{name} is {age} years old.")
show_age()    

# # <--------------------------->
# # In this case default value will not run.
def show_age(name="Faraz",age=25):
    print(f"{name} is {age} years old.")
show_age("Ali",26)    
show_age()
show_age()

# <----------------------------->
# write a function or program that indicate the Vowels and Consonents.
def func_vo_conl(userInput):
    vowels = "aeiouAEIOU"

    # initialize variables
    count_vowels = 0
    count_consonants = 0

    for char in userInput:
        if char.isalpha():
            if char in vowels:
                count_vowels+=1
            else:
                count_consonants+=1
    return count_vowels,count_consonants
vowels,consonants = func_vo_conl("Malik Faraz")  
print(f"This string has {vowels} vowels  and {consonants} consonants.")              


# <--------------------->
data = "hello"
if not data:
    print("Empty")
else:
    print("Not empty")   
# <------------------------------------->
# not data means if certain conditions meet true like "",[],{},(),0,None,False.
data = ""
if not data:
    print("Empty")
else:
    print("Not empty")
# <----------------------------->
# Keyword only arguments.

def create_user(*, username, age):
    print("Username:", username)
    print("Age:", age)

create_user(username="Ali", age=25)   # ✅
create_user("Ali", 25)                # ❌ Error

# <----------------------------------->
# Combining Positional-Only and Keyword-Only
def my_function(a, b, /, *, c, d):
  return a + b + c + d

result = my_function(5, 10, c = 15, d = 20)
print(result)
# <---------------------------------------->

def func(*kids):
    print(f"the youngest child is {kids[2]}.")
result=func("Anjum","Ayan","Huraira","Ali")
print(result)    
# <-------------------------------------------->
# *args and **kwargs 
# *arg give output in tupple while 
# **kwargs will return output in dict.
# <--------------------------------------------->
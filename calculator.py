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
   


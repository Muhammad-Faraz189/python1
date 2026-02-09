# cars = ['audi', 'bmw', 'subaru', 'toyota']
# for car in cars:
#     if car == 'bmw':
#      print(car.upper())
#     else:
#       print(car.title())


# requested_toppings = []
# if requested_toppings:
#  for requested_topping in requested_toppings:
#   print("Adding " + requested_topping + ".")
#   print("\nFinished making your pizza!")
# else:
#  print("Are you sure you want a plain pizza?")

x = 300

def myfunc():
  global x
  print(x)

myfunc()

print(x)
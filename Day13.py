#DEBUGGING

# Describe Problem
#def my_function():
#    for i in range(1, 20):
#        if i == 19:
#         print("You got it")
#my_function()

# Reproduce the Bug
# from random import randint
# dice_imgs = ["❶", "❷", "❸", "❹", "❺", "❻"]
# dice_num = randint(0, 5)
# print(dice_imgs[dice_num])

#Clean Code after Debugging the last Task :
target = int(input("Write a Number? "))
for number in range (1,target+1):
    if number % 3 == 0 and number % 5 == 0 :
       print("FizzBuzz")
    elif number % 3 == 0 :
       print("Fizz")
    elif number % 5 == 0 :
       print("Buzz")
    else :
       print(number)   
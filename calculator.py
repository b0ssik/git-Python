# number = int(input("Enter first number: "))
# while :
#     action = input("Enter action: ")
#     number2 = int(input("Enter next56 number: "))
#     if action == "+":
#         number += number2
#     elif action == "-":
#         number -= number2
#     elif action == "*":
#         number = number * number2
#     elif action == "/":
#         number = number / number2
#     elif action == "//":
#         number = number // number2
#     elif action == "**":
#         number = number ** number2
#     else:
#         print("Invalid action")
#
from turtledemo.round_dance import stop

number = int(input("Enter a number: "))
actions = ["+", "-", "*", "/", "//", "**", "%"]
while True:
    action = input("write the action: ")
    if action in actions:
        number2 = int(input("Enter another number: "))
        if action == "+":
            number += number2
        elif action == "-":
            number -= number2
        elif action == "*":
            number = number * number2
        elif action == "/":
            number = number / number2
        elif action == "//":
            number = number // number2
        elif action == "**":
            number = number ** number2
    elif action == "=":
        print(number)
        break
    else:
        print("invalid input")
        break



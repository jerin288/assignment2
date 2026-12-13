# # Task 1 calculator
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = input("choose the arithematic operation +, -, *, /, %, **, //: ")
#
# if c == "+":
#     print("Answer:", a + b)
# elif c == "-":
#     print("Answer:", a - b)
# elif c == "*":
#     print("Answer:", a * b)
# elif c == "/":
#     print("Answer:", a / b)
# elif c == "%":
#     print("Answer:", a % b)
# elif c == "**":
#     print("Answer:", a ** b)
# elif c == "//":
#     print("Answer:", a // b)
# else:
#     print("wrong arithematic operation")


# Task 2: Number Pattern

np = int(input("Enter number of rows: "))
# loop - oro row-num vendi
for i in range(1, np + 1):
    # loop - row number muthal 1 vare thazhottu
    for j in range(i, 0, -1):
        print(j, end=" ")    # number athe line-il print cheyyunnu
    print()    # row theernnaal puthiya line

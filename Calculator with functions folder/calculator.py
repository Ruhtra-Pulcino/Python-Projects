def calculator(operation):


    def soma(*args):

        return sum(args)

    def subtraction(*args):

        number = args[0]

        for n in args[1:]:

            number -= n

        return number

    def multiplication(*args):

        number = 1

        for n in args:

            number *= n

        return number

    def division(*args):

        number = args[0]

        for n in args[1:]:

            number /= n

        return number


    if operation == "sum":

        print("You choose sum.")
        numbers = list(map(float, input("Type a sequence of numbers separated by a space: ").split()))
        print(f"The sum of the numbers: {soma(*numbers)}")

    elif operation == "subtraction":

        print("You choose subtraction")
        numbers = list(map(float, input("Type a sequence of numbers separated by a space: ").split()))
        print(f"The subtraction of the numbers: {subtraction(*numbers)}")

    elif operation == "multiplication":
    
        print("You choose multiplication")
        numbers = list(map(float, input("Type a sequence of numbers separated by a space: ").split()))
        print(f"The multiplication of the numbers: {multiplication(*numbers)}")

    elif operation == "division":
    
        print("You choose division")
        numbers = list(map(float, input("Type a sequence of numbers separated by a space: ").split()))
        print(f"The division of the numbers: {division(*numbers)}")


while True:

    menu = int(input("1 - sum\n2 - subtraction\n3 - multiplication\n4 - division\n5 - leave\n"))

    if menu == 1:

        calculator("sum")

    elif menu == 2:

        calculator("subtraction")

    elif menu == 3:

        calculator("multiplication")

    elif menu == 4:

        calculator("division")

    elif menu == 5:

        print("You leave the calculator")

        break
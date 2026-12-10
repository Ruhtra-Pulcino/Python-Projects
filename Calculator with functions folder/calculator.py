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

    if operation == "soma":

        return soma()

    elif operation == "subtraction":

        return subtraction()

calculator()

while True:

    menu = int(input("1 - Sum\n2 - Subtraction\n3 - Multiplication\n4 - Division\n5 - Leave: "))

    if menu == 1:

        print("---------------------")
        print("|       SUM         |")
        print("---------------------")

        numbers = list(map(float, input("Type a sequence of numbers separated by a space: ").split()))
        calculator("soma")
    
        print(calculator("soma"))

    
    elif menu == 5:

        print("You leave the calculator")

        break



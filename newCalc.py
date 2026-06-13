def add(x,y):
    return x + y

def subtract(x,y):
    return x - y

def multiply(x,y):
    return x * y

def divide(x,y):
    return x / y

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

while True:
    first_answer = input("Enter your first number: ").strip()

    try:
        first_number = float(first_answer)
    except ValueError:
        print("Enter a number.")
        continue

    while True:
        second_answer = input("Enter your operator (+, -, *, /): ").strip()
        if second_answer in operations:
            break
        print("Enter a correct operator.")


    while True:
        third_answer = input("Enter your second number: ").strip()

        try:
            second_number = float(third_answer)
        except ValueError:
            print("Enter a number.")
            continue

        if second_number == 0 and second_answer == "/":
            print("You cannot divide by 0")
            continue
        break


    call = operations[second_answer]

    print(call(first_number, second_number))

    again = input("Another one? (y/n)").strip()

    if again != "y":
        break




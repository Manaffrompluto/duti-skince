import random as r
f = 0

while True:
    ipt = input("Add, subtract, multiply, divide, exponentiation, modulo or factorization?: ").lower()
    f += 1
    if f <= r.randint(2, 3):
        if ipt == "add" or ipt == "addition":
            n1 = int(input("First number: "))
            n2 = int(input("Second number: "))
            print(f"Answer: {n1+n2}")
        elif ipt == "subtract" or ipt == "subtraction":
            n1 = int(input("First number: "))
            n2 = int(input("Second number: "))
            print(f"Answer: {n1-n2}")
        elif ipt == "multiply" or ipt == "multiplication":
            n1 = int(input("First number: "))
            n2 = int(input("Second number: "))
            print(f"Answer: {n1*n2}")
        elif ipt == "divide" or ipt == "division":
            n1 = int(input("First number: "))
            n2 = int(input("Second number: "))
            print(f"Answer: {n1/n2}")
        elif ipt == "exponentiation":
            n1 = int(input("First number: "))
            n2 = int(input("Second number: "))
            print(f"Answer: {n1**n2}")
        elif ipt == "modulo":
            n1 = int(input("First number: "))
            n2 = int(input("Second number: "))
            print(f"Answer: {n1%n2}")
        elif ipt == "factorization":
            n1 = int(input("Number: "))
            a = 1
            for x in range(1, n1 + 1):
                a *= x
            print(f"Answer: {a}")
        else:
            print("Brother, if you can't even type such simple stuff, how can you even type?")
    else:
        g = r.randint(1, 5)
        if g <= 3:
            f += 1
            if ipt == "add" or ipt == "addition":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1-n2}")
            elif ipt == "subtract" or ipt == "subtraction":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1+n2}")
            elif ipt == "multiply" or ipt == "multiplication":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1**n2}")
            elif ipt == "divide" or ipt == "division":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1//n2}")
            elif ipt == "logarithm":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1^n2}")
            elif ipt == "remainder":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1/n2}")
            elif ipt == "factoriation":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1*n2}")
            else:
                print("Can't you get anything correct, you dummy?")
        elif g == 4:
            f += 1
            if ipt == "add" or ipt == "addition":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1+n2}")
            elif ipt == "subtract" or ipt == "subtraction":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1-n2}")
            elif ipt == "multiply" or ipt == "multiplication":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1*n2}")
            elif ipt == "divide" or ipt == "division":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1/n2}")
            elif ipt == "exponentiation":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1**n2}")
            elif ipt == "modulo":
                n1 = int(input("First number: "))
                n2 = int(input("Second number: "))
                print(f"Answer: {n1%n2}")
            elif ipt == "factorization":
                a = 1
                n1 = int(input("Number: "))
                for x in range(1, n1 + 1):
                    a *= x
                print(f"Answer: {a}")
            else:
                print("How did you even learn the alphabet?")
        else:
            print("FatalError: calculator crashed")
            break
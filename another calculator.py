aors = input("Add or subtract?: ")
if aors == "add" or aors == "Add" or aors == "ADD":
    n1 = int(input("Enter the first number: "))
    n2 = int(input("Enter the second number: "))
    t = n1+n2
    print(f"The sum of {n1} and {n2} is {t}.")
elif aors == "subtract" or aors == "Subtract" or aors == "SUBTRACT":
    n1 = int(input("Enter the first number: "))
    n2 = int(input("Enter the second number: "))
    t = n1-n2
    print(f"The difference of {n1} and {n2} is {t}.")
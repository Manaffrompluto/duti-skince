def ftr(n):
    if n == 1:
        return n
    else:
        return n*ftr(n-1)
i = int(input("Enter a number for its factorial: "))

if i < 0:
    print("Factorials don't exist for negative numbers.")
elif i == 0:
    print("The factorial of 0 is 1.")
else:
    print(f"The factorial of {i} is {ftr(i)}.")
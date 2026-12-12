try:
    n = int(input("Enter a number: "))
    s = str(n)
    l = len(s)
    t = 0

    for d in s:
        t += int(d) ** l

    if t == n:
        print(f"{n} is an armstrong number.")
    else:
        print(f"{n} is not an armstrong number.")

except ValueError:
    print("This is not a number.")
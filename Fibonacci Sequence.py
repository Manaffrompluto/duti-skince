import random as r
n1 = 0
n2 = 1
print(f"The values of the first and second numbers are {n1} and {n2}.")

print("Fibonacci sequence: ", end="")
for i in range(r.randint(8, 40)):
    s = n1+n2
    print(s, end=" ")
    n1 = n2
    n2 = s
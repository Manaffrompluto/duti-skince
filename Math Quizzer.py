import random as r

n1 = r.randint(50, 8000)
n2 = r.randint(50, 8000)
s = ["+", "-", "*", "/", "^"]
c = r.choice(s)

print("Hello hello hello. this is a math quiz designed to self-destruct your brain.")
print("Try to answer 10 math questions without a single mistake.")
print("Reminder: some of these answers will make python self-destruct with you.")
q = 0
m = 0
a = 0
qtn = True

while qtn and q < 10:
    if c == "+":
        a = n1+n2
    elif c == "-":
        if n1 < n2:
            n1, n2 = n2, n1
        a = n1-n2
    elif c == "*":
        a = n1 * n2
    elif c == "/":
        a = r.randint(12, 99)
        n1 = n2 * a
    else:
        a = n1 ** n2
    print(a)
    g = int(input(f"What's {n1} {c} {n2}?: "))
    if g == a:
        q += 1
        if q < 10:
            print("Correct!")
            n1 = r.randint(50, 8000)
            n2 = r.randint(50, 8000)
            c = r.choice(s)
        else:
            print(f"Correct and complete! Mistakes: {m}")
    else:
        q += 1
        m += 1
        if q < 10:
            print("Wrong!")
            n1 = r.randint(50, 8000)
            n2 = r.randint(50, 8000)
            c = r.choice(s)
        else:
            print(f"Wrong! Mistakes: {m}")
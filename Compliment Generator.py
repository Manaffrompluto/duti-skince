import random as r

lol = 0
f = 0
c = r.randint(20, 30)
while True:
    i = input("Press enter for a compliment: ")
    lol += 1
    if lol <= r.randint(1, 2):
        f = r.randint(1, 3)
        if f == 1:
            print("You look good today!")
        elif f == 2:
            print("You are very smart!")
        else:
            print("You can solve anything!")
    elif lol < c:
        f = r.randint(1, 10)
        if f == 1:
            print("You look like a wet sock today!")
        elif f == 2:
            print("You're so smart that you can get the answer of 1+1 after 2 days as 3!")
        elif f == 3:
            print("Your brain is as big as a peanut!")
        elif f == 4:
            print("You can type 'Hello' within 50 seconds!")
        elif f == 5:
            print("You're so good that you can type with your fingers without using voice chat!")
        elif f == 6:
            print("You're so talented that you can run this file!")
        elif f == 7:
            print("You are faster than a snail!")
        elif f == 8:
            print("You can finish homework within a year!")
        elif f == 9:
            print("You're very brave that you aren't scared of a bottle of lotion!")
        else:
            print("You're so good at being useless!")
    else:
        print("Error: program could not give compliment.")
        break
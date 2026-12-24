import random as r

hi = 0
mimi = [1, 2, 3, 4, 5, 6, 7, 8]
grr = 0
print("Answer 8 yes/no questions honestly!")
print("The lie detector will check your heart rate after each answer to see if you lied or not!")

while True:
    hahaha = r.choice(mimi)
    if hahaha == 1:
        i = input("Have you ever put water before the cereal?: ").lower()
        if i == "yes" or i == "y":
            print(f"Heart rate: {r.randint(60, 85)}. Telling the truth.")
            hi += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        elif i == "no" or i == "n":
            print(f"Heart rate: {r.randint(100, 240)}. Do I have to be Captain Obvious to tell you what a lie detector does?")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        else:
            print("Mf, you can't enter something like maybe or whatever your stupid brain has decided.")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
    elif hahaha == 2:
        i = input("Have you ever told your teacher that the wind took your homework?: ").lower()
        if i == "yes" or i == "y":
            print(f"Heart rate: {r.randint(60, 85)}. Saying honestly.")
            hi += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        elif i == "no" or i == "n":
            print(f"Heart rate: {r.randint(100, 240)}. My guy, this is a lie detector, don't expect it to accept lies.")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        else:
            print("Can you follow just one instruction, just one?")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
    elif hahaha == 3:
        i = input("Do you think water is red?: ").lower()
        if i == "yes" or i == "y":
            print(f"Heart rate: {r.randint(60, 85)}. Okay.")
            hi += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        elif i == "no" or i == "n":
            print(f"Heart rate: {r.randint(100, 240)}. For you who might not know, a lie detector is a detector which detects lies.")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        else:
            print("Look at the previous print (not the freaking prompt).")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
    elif hahaha == 4:
        i = input("Have you washed your socks at least once in your entire existence?: ").lower()
        if i == "no" or i == "n":
            print(f"Heart rate: {r.randint(60, 85)}. Okay.")
            hi += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        elif i == "yes" or i == "y":
            print(f"Heart rate: {r.randint(100, 240)}. My guy, if you don't know what a lie detector means and does, you are a 0 IQ brainless idiot.")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        else:
            print("Please listen for once and say yes/no, not anything else.")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
    elif hahaha == 5:
        i = input("Does enervate mean so surprised and confused that you don't know how to react?: ").lower()
        if i == "yes" or i == "y":
            print(f"Heart rate: {r.randint(60, 85)}. Good I guess.")
            hi += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        elif i == "no" or i == "n":
            print(f"Heart rate: {r.randint(100, 240)}. I asked you this to see if you have basic knowledge, turns out you don't have it.")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        else:
            print("So you can't read, correct?")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
    elif hahaha == 6:
        i = input("Have you ever paid attention in class?: ").lower()
        if i == "no" or i == "n":
            print(f"Heart rate: {r.randint(60, 85)}. Hmm.")
            hi += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        elif i == "yes" or i == "y":
            print(f"Heart rate: {r.randint(100, 240)}. You should receive a guinness world record for lying.")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        else:
            print("Does your brain even know how to interpret instructions?")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
    elif hahaha == 7:
        i = input("Do you often pee in the shower?: ").lower()
        if i == "yes" or i == "y":
            print(f"Heart rate: {r.randint(60, 85)}. Not lying.")
            hi += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        elif i == "no" or i == "n":
            print(f"Heart rate: {r.randint(100, 240)}. This is a lie detector if you don't know.")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        else:
            print("HOW IS IT SO HARD TO ENTER YES/NO AND NOT ANYTHING ELSE, LITERALLY?")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
    elif hahaha == 8:
        i = input("Have you ever touched grass?: ").lower()
        if i == "no" or i == "n":
            print(f"Heart rate: {r.randint(60, 85)}. Bruh.")
            hi += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        elif i == "yes" or i == "y":
            print(f"Heart rate: {r.randint(100, 240)}. Have you ever actually understood something?")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
        else:
            print("Do you type without your brain?")
            hi += 1
            grr += 1
            mimi.remove(hahaha)
            if hi == 8:
                print(f"Lies: {grr}")
                break
import time as tea
import random as ran

q = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
c = 0
print("Enter whatever Simon says and try to pass 7 questions!")

while True and c < 7:
    ques = ran.choice(q)
    if ques == 1:
        stuert = tea.time()
        i = input("Simon says type bababadalgharaghtakamminarronnkonnbronntonnerronntuonnthunntrovarrhounawnskawntoohoohoordenenthurnuk within 8 seconds: ")
        end = tea.time()
        res = end - stuert
        if i == "bababadalgharaghtakamminarronnkonnbronntonnerronntuonnthunntrovarrhounawnskawntoohoohoordenenthurnuk" and res <= 8:
            c += 1
            print("Noice.")
            if c == 7:
                print("GG for surviving.")
                break
        else:
            c -= ran.randint(1, 2)
            print("You didn't type what Simon said.")
    elif ques == 2:
        stuert = tea.time()
        i = input("Simon says type Aequeosalinocalcalinoceraceoaluminosocupreovitriolic within 5 seconds: ")
        end = tea.time()
        res = end - stuert
        if i == "Aequeosalinocalcalinoceraceoaluminosocupreovitriolic" and res <= 5:
            c += 1
            print("Good.")
            if c == 7:
                print("GG for surviving.")
                break
        else:
            c -= 1
            print("You didn't type what Simon said.")
    elif ques == 3:
        i = input("Simon says type your Github passworD: ")
        if i == "your Github passworD":
            c += 1
            print("How did you know?")
            if c == 7:
                print("GG for surviving.")
                break
        else:
            c -= 3
            print("You didn't type what Simon said.")
    elif ques == 4:
        i = input("Simon says type : ")
        if i == " ":
            c += 1
            print("Ok.")
            if c == 7:
                print("GG for surviving.")
                break
            
        else:
            c -= 1
            print("You didn't type what Simon said.")
    elif ques == 5:
        i = input("Simon says type the square root of 999: ")
        if i == "998,001":
            c += 1
            print("Good :>")
            if c == 7:
                print("GG for surviving.")
                break
        else:
            c -= ran.randint(2, 3)
            print("You didn't type what Simon said.")
    elif ques == 6:
        i = input("Simon says type nothing: ")
        if i == "NOTHING":
            c += 1
            print("Hmm.")
            if c == 7:
                print("GG for surviving.")
                break
        else:
            c -= 1
            print("You didn't type what Simon said.")
    elif ques == 7:
        stuert = tea.time()
        i = input("Simon says press enter before 11 seconds: ")
        end = tea.time()
        res = end - stuert
        if res >= 10 and res <= 10.15:
            c += 1
            print("I know you're a GD player.")
            if c == 7:
                print("GG for surviving.")
                break
        else:
            c -= 2
            print("You didn't do what Simon said.")
    elif ques == 8:
        i = input("Simon says type jmik,;ewikmedjikedjioewdiewdjiiedjmkemjkdemjdemmkeldkdmlkmdkemdkmewkoiedkod,cdmkcmkdmkmkdkmejikewko: ")
        if i == "Jmik":
            c += 1
            print("Hahahahaha.")
            if c == 7:
                print("GG for surviving.")
                break
        else:
            c -= 1
            print("You didn't do what Simon said.")
    elif ques == 9:
        i = input("Simon says type your name: ")
        if i == "salmon":
            c += 1
            print("Hehehe.")
            if c == 7:
                print("GG for surviving.")
                break
        else:
            c -= ran.randint(1,2)
            print("You didn't do what Simon said.")
    elif ques == 10:
        i = input("Simon says type the sum of 2+2: ")
        if i == "6":
            c += 1
            print("Good.")
            if c == 7:
                print("GG for surviving.")
                break
        else:
            c -= 1
            print("You didn't do what Simon said.")
    elif ques == 11:
        i = input("Simon says type the value of 15^8: ")
        if i == "The value of 15**8 is 2,562890,625?":
            c += 1
            print("Okay.")
            if c == 7:
                print("GG for surviving.")
                break
        else:
            c -= 3
            print("You didn't do what Simon said.")
    elif ques == 12:
        i = input("Simon says type something: ")
        if i == "type Simon says.":
            c += 1
            print("Huh.")
            if c == 7:
                print("GG for surviving.")
                break
        else:
            c -= 2
            print("You didn't do what Simon said.")
    elif ques == 13:
        i = input("Simon says type a symbol: ")
        if i == "!@#$%^&*()_":
            c += 1
            print("Good job.")
            if c == 7:
                print("GG for surviving.")
                break
        else:
            c -= 1
            print("You didn't do what Simon said.")
    elif ques == 14:
        i = input("Type anything: ").lower()
        if i == "anything":
            c -= 1
            print("You didn't do what Simon said.")
        else:
            c += 1
            print("Thumbs up.")
            if c == 7:
                print("GG for surviving.")
                break
    elif ques == 15:
        i = input("Type a number: ")
        c -= 2
        print("You didn't do what Simon said.")
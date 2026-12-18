import random as r
import time as t

print("A bomb has ignited! Defuse it within 20 seconds!")
st = t.time()

while True:
    i = input("Cut the red, blue or green wire?: ").lower()
    if i == "red":
        print("That just unplugged your phone charger.")
        print("To survive, you have to do 3 tasks.")
        i = input("What's the square of 999?: ")
        if i == "998,00,1":
            i = input("How many grains of sand are in the Sahara desert?: ").lower()
            if i == "880 sextillion" or i == "1.5 septillion":
                i = input("Type 'please don't defuse' politely: ")
                if i == "please don't defuse":
                    enk = t.time()
                    stenk = enk - st
                    if stenk <= 20:
                        print("You completed all the tasks. But wait, what's that smell? *BOOM* the entire house exploded. Good job defusing the hidden fuse.")
                        break
                    else:
                        print("You completed the tasks but not in time so it defused. Just know, you ruined Jimmy's 8th birthday.")
                        break
                else:
                    print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
                    break
            else:
                print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
                break
        else:
            print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
            break
    elif i == "blue":
        print("That just defused the microwave.")
        print("To survive, do 3 tasks.")
        i = input("What's 984389043509845 * 09213903298342890432089?: ")
        if i == "9,070,065,454,847,963925441578173175,416,205":
            i = input("What phobia does someone if they have the fear of long words?: ").lower()
            if i == "hippopotomonstrosesquippedaliophobia":
                he = r.randint(2, 99)
                i = input("Type the number between 1 and 100: ")
                if i == str(he):
                    enk = t.time()
                    stenk = enk - st
                    if stenk <= 20:
                        print("You completed all the tasks. The bomb is in good condition now. Wait, something got thrown at y- *explode*. Yeah, just probably the wind.")
                        break
                    else:
                        print("You completed the tasks but not in time so it defused. Just know, you ruined Jimmy's 8th birthday.")
                        break
                else:
                    print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
                    break
            else:
                print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
                break
        else:
            print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
            break
    elif i == "green":
        print("That just nuked your grandpa's house. Oh well.")
        print("Anyway, do 3 tasks to survive.")
        i = input("What's the oldest star in the universe?: ")
        if i == "Hd 14,023":
            i = input("Type dichlorodiphenyltrichloroethane: ")
            if i == "DICHLORODIPHENYLTRICHLOROETHANE":
                i = input("Type one other word for undefuse: ")
                if i == "other word: discombobulate":
                    enk = t.time()
                    stenk = enk - st
                    if stenk <= 20:
                        print("You completed all the tasks. The bomb remains undefused. Wait, grandpa's knocking at your door! But how did he surv-*bomboclat*. Yeah, don't mess with your grandpa.")
                        break
                    else:
                        print("You completed the tasks but not in time so it defused. Just know, you ruined Jimmy's 8th birthday.")
                        break
                else:
                    print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
                    break
            else:
                print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
                break
        else:
            print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
            break
    elif i == "scissors":
        st = t.time()
        print("Why did you cut the freaking scissors?")
        print("There's only one thing you need to get correct to survive...")
        i = input("What's the phobia to have a fear of a duck watching you called?").lower()
        if i == "anatidaephobia":
            end = t.time()
            stenk = end - st
            if stenk <= 20:
                print("You undefused the bomb but why do you see something in the sk- *blast*. You just nuked your entire neighborhood. Yeah, you definitely did more than ruining Jimmy's 8th birthday.")
                break
            else:
                print("You completed the task but not in time so it defused. Just know, you ruined Jimmy's 8th birthday.")
                break
        else:
            print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
            break
    elif i == "nothing":
        print("Why?")
        print("Ok, do 5 tasks do survive.")
        i = input("How many galaxies are there in the universe?: ")
        if i == "2,00 billion":
            i = input("What's 8902988 ** 9803249?: ")
            if i == "18610540255226,916100800,9,6415097935853786864535,20,52022538926825364336410624":
                i = input("Type a random full name: ")
                if i == "Karson MaesTro":
                    i = input("What's the word for manhandling the 'open here' spout on a milk carton so badly that you have to open the other side?: ").lower()
                    if i == "lactomangulation":
                        i = input("What's z(809890289) - t(09324890234)?: ")
                        if i == "-1,6544,065716,6":
                            enk = t.time()
                            stenk = enk - st
                            if stenk <= 20:
                                print("The bomb got defused, right? Oh, I forgot to tell you that this triggers a nuclear missile specially from North Kore- *annihilation*. Congratulations! You have successfully recreated the Big Bang.")
                                break
                            else:
                                print("You completed the tasks but not in time so it defused. Just know, you ruined Jimmy's 8th birthday.")
                                break
                        else:
                            print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
                            break
                    else:
                        print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
                        break
                else:
                    print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
                    break
            else:
                print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
                break
        else:
            print("You failed and it defused. Just know, you ruined Jimmy's 8th birthday.")
            break
    else:
        print("Choose bro.")
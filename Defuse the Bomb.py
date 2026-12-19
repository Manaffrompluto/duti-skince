import random as r
import time as t

print("A bomb has ignited! Defuse it within 15 seconds!")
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
                    if stenk <= r.randint(14, 15):
                        print("You completed all the tasks. But wait, what's that sme- *BOOM* the entire house exploded. Good job activating the hidden fuse.")
                        break
                    else:
                        print("You completed the tasks but not in time so it exploded. Just know, you ruined Jimmy's 8th birthday.")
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
                    if stenk <= r.randint(14, 15):
                        print("You completed all the tasks. The bomb is in good condition now. Wait, something got thrown at y- *explode*. Yeah, just probably the wind.")
                        break
                    else:
                        print("You completed the tasks but not in time so it exploded. Just know, you ruined Jimmy's 8th birthday.")
                        break
                else:
                    print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
                    break
            else:
                print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
                break
        else:
            print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
            break
    elif i == "green":
        print("That just nuked your grandpa's house. Oh well.")
        print("Anyway, do 3 tasks to survive.")
        i = input("What's the oldest star in the universe?: ")
        if i == "Hd 14,023":
            i = input("Type dichlorodiphenyltrichloroethane: ")
            if i == "DICHLORODIPHENYLTRICHLOROETHANE":
                i = input("Type one other word for Defuse: ")
                if i == "other word: Obliterate":
                    enk = t.time()
                    stenk = enk - st
                    if stenk <= r.randint(14, 15):
                        print("You completed all the tasks. The bomb remains defused. Wait, grandpa's knocking at your door! But how did he surv-*bomboclat*. Yeah, don't mess with your grandpa.")
                        break
                    else:
                        print("You completed the tasks but not in time so it exploded. Just know, you ruined Jimmy's 8th birthday.")
                        break
                else:
                    print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
                    break
            else:
                print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
                break
        else:
            print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
            break
    elif i == "scissors":
        st = t.time()
        print("Why did you cut the freaking scissors?")
        print("Hurry, you only have to get one thing correct to survive.")
        i = input("What's the phobia to have a fear of a duck watching you called?").lower()
        if i == "anatidaephobia":
            end = t.time()
            stenk = end - st
            if stenk <= r.randint(9, 10):
                print("You defused the bomb but why do you see something in the sk- *blast*. You just nuked your entire neighborhood. Yeah, you definitely did more than ruining Jimmy's 8th birthday.")
                break
            else:
                print("You completed the task but not in time so it exploded. Just know, you ruined Jimmy's 8th birthday.")
                break
        else:
            print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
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
                            if stenk <= r.randint(14, 15):
                                print("The bomb got defused, right? Oh, I forgot to tell you that this triggers and launches the RS-28 Sarmat nuclear mi- *annihilation*. Congratulations! You have successfully recreated the Big Bang.")
                                break
                            else:
                                print("You completed the tasks but not in time so it exploded. Just know, you ruined Jimmy's 8th birthday.")
                                break
                        else:
                            print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
                            break
                    else:
                        print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
                        break
                else:
                    print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
                    break
            else:
                print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
                break
        else:
            print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
            break
    elif i == "all":
        print("That just broke your mom's favorite vase. You're fried but you can deal with that later.")
        print("Do 2 tasks to survive.")
        i = input("What's 93459035490534098 * 93298329498443?: ")
        if i == "The answer is 87,195718878025,286879,30,52940941,4":
            i = input("What's the meaning of borborygmus?: ")
            if i == "RumBlinG":
                enk = t.time()
                stenk = enk - st
                if stenk <= r.randint(11, 12):
                    print("The bomb got defused. Wait, why isn't it defusi- *obliteration* the entire street got wiped out due to you triggering 4 hidden fuses inside the bomb. Now, you can enjoy your achievement and celebrate Jimmy's 8th birthday in the afterlife!")
                    break
                else:
                    print("You completed the tasks but not in time so it exploded. Just know, you ruined Jimmy's 8th birthday.")
                    break
            else:
                print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
                break
        else:
            print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
            break
    elif i == "yellow":
        print("That just broke your dad's phone. Consider yourself dead already but oh well, oh well.")
        print("Anyway, do 3 tasks to survive.")
        i = input("Type 'please mr.bomb, don't explode, I didn't do anything to you' normally: ")
        if i == "Pls mr bomb, do not explode or i will kill you":
            i = input("What's one meaning for worthless like you are: ")
            if i == "floccinaucinihilipilification like I am":
                i = input("What's 1892^25: ")
                if i == "5817,5852686,36427764331,2,279990369345,4040681343905332,49":
                    enk = t.time()
                    stenk = enk - st
                    if stenk <= r.randint(13, 14):
                        print("You defused the bomb! But you're seeing something gree- *implosion*. Turns out, your dad told your mom that you murdered his super kind partner and she threw her slipper at you.")
                        break
                    else:
                        print("You completed the tasks but not in time so it exploded. Just know, you ruined Jimmy's 8th birthday.")
                        break
                else:
                    print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
                    break
            else:
                print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
                break
        else:
            print("You failed and it exploded. Just know, you ruined Jimmy's 8th birthday.")
            break

    else:
        print("Choose a wire bro.")

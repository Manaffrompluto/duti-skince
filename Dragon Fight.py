import random as r
import time as t
php = 90
bhp = 100
f = 0
print(f"Survive the attacks of the dragon! Player HP: {php}, Dragon HP: {bhp}")

while True:
    i = input("Attack or heal?: ").lower()
    if i == "attack":
        bhp -= r.randint(3, 6)
        php -= r.randint(3, 6)
        print(f"Dragon HP: {bhp}, Player HP: {php}")
        sbt = r.randint(1, 3)
        if sbt <= 1:
            f += 1
            if f == 5:
                php = 0
                print("Something was thrown at you and you got bombed, probably just the wind.")
                break
        else:
            f = f
        if php <= 0:
            print("The dragon has defeated you...")
            break
        elif bhp <= 0:
            print("You have defeated the dragon!")
            t.sleep(2)
            print("Phase 2: the dragon's grandpa has come. Dragon's Grandpa HP: 999,999")
            php = 0
            print("He killed you...")
            break
    elif i == "heal":
        php += r.randint(2, 3)
        php -= r.randint(3, 8)
        sbt = r.randint(1, 3)
        if sbt <= 1:
            f += 1
            if f == 5:
                php = 0
                print("Something was thrown at you and you got bombed, probably just the wind.")
                break
        else:
            f = f
        print(f"Dragon HP: {bhp}, Player HP: {php}")
        if php <= 0:
            print("The dragon has defeated you...")
            break
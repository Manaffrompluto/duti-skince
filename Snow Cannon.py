import random as r
c = [0, 0, 0, 0, 1, 1]
print("You are in Antarctica trying to shoot an iceberg with a snow cannon for no reason.")
while True:
    input("Press enter to shoot: ")
    hih = r.choice(c)
    if hih == 1:
        if c == [1, 1, 1, 1, 1, 1]:
            print("The snow has expired and been turned to water. If you want, you can drink it for free.")
            break
        kaka = r.randint(1, 7)
        if kaka == 1:
            print("The cannon exploded because you pulled the trigger too hard.")
        elif kaka == 2:
            print("The cannon slipped and has gone to a trip to the Antarctic Ocean.")
            break
        elif kaka == 3:
            print("The snow has jammed inside your cannon.")
        elif kaka == 4:
            print("The cannon has been sent to outer space.")
        elif kaka == 5:
            print("The cannon doesn't want to shoot.")
        elif kaka == 6:
            print("The cannon has sent you flying towards the iceberg as it was bored.")
        else:
            print("Congratulations! By trying to launch snow using a snow cannon, you have successfully failed and created the Bigger Bang!")
    else:
        kaka = r.randint(1, 3)
        if kaka == 1:
            print("Bits of the ice have been successfully murdered!")
        elif kaka == 2:
            print("The snow has efficiently done nothing to the iceberg!")
        else:
            print("You have efficiently added more snow to the iceberg!")
        c.append(1)
        c.remove(0)
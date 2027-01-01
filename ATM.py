import random as r

p = "".join(str(r.randint(1, 3)) for p in range(4))
i = input("Insert card: ")

while True:
    i = input("Withdraw cash, deposit money, check balance, change PIN or eject card?: ").strip().lower()
    if i == "withdraw cash" or i == "withdraw":
        i = int(input("How much cash would you like to withdraw?: "))
        hihihi = r.randint(1, 3)
        if hihihi == 1:
            print("Your card's name says James, wait, that's our boss's name... POLICE! POLICE! SOMEONE HAS STOLEN OUR BOSS'S CARD!")
            print("You got arrested. Moral of the story: never steal.")
            break
        elif hihihi == 2:
            w = r.randint(2000, 10000)
            print(f"${w} has been successfully deposited from your card. Current balance: -${w}")
        else:
            print(f"-${r.uniform(00.001, 00.02)} has been successfully withdrawed to your card.")
    elif i == "deposit money" or i == "deposit":
        i = int(input("How much cash would you like to deposit?: "))
        hihihi = r.randint(1, 3)
        if hihihi == 1:
            print(f"${r.randint(1000000000000000000000000000000000000000000000000000000000000000000000000000000000000, 20000000000000000000000000000000000000000000000000000000000000000000000000000000000000)} has been successfully deposited from your card.")
        elif hihihi == 2:
            print(f"ExtremeFatalError: The ATM has crashed. Hence, your ${i} has been obliterated for safety reasons.")
        else:
            print(f"Thank you for donating ${i} to us. In this way, we are able to give our workers enough fresh drain water and oxygen.")
    elif i == "check balance" or i == "balance" or i == "check":
        hihihi = r.randint(1, 3)
        if hihihi == 1:
            print(f"Current balance: -${r.randint(1000, 10000)}. Woah, you're poorer than a mosquito!")
        elif hihihi == 2:
            print(f"Current balance: {r.randint(1, 10)}. I don't think you have a home.")
        else:
            print(f"The ATM doesn't want to show your balance.")
    elif i == "change pin" or i == "change":
        i = input("What do you want to change your PIN to?: ")
        hihihi = r.randint(1, 3)
        if hihihi == 1:
            p = "".join(str(r.randint(0, 7)) for i in range(r.randint(4, 5)))
            i = input("Enter your updated PIN: ")
            if i == p:
                print("Now you can continue.")
            else:
                print("My guy, you literally just typed the PIN. Can't you remember anything? Take back your card.")
                break
        elif hihihi == 2:
            print("Your PIN has been successfully changed. We have also sent it to every hacker known so you can ask them the PIN if you ever forget.")
        else:
            print("Your PIN has been successfully changed to 0000.")
    elif i == "eject card" or i == "eject":
        hihihi = r.randint(1, 3)
        if hihihi == 1:
            print("Your card has been successfully eaten by the ATM. Thank you for banking with us.")
            break
        elif hihihi == 2:
            print("Your card has been successfully sent to the Amazon Rainforest. Thank you for banking with us.")
            break
        else:
            f = [500, 700, 1000]
            print(f"${r.choice(f)} has been deducted from your account due to too much breathing reported by the ATM. Thank you for banking with us.")
            break
    else:
        print("For those who don't know, we only accept valid inputs in English, not Gibberish.")
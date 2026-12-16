import random as r

rps = ["rock", "paper", "scissors"]
c = r.choice(rps)
rig = r.randint(1, 5)
p = True

while p:
    u = input("Rock, paper or scissors?: ").lower()
    if rig >= 1 and rig <= 2:
        if u == "rock":
            c = "paper"
            print(f"{u} vs {c}. You lose.")
            c = r.choice(rps)
            rig = r.randint(1, 5)
        elif u == "paper":
            c = "scissors"
            print(f"{u} vs {c}. You lose.")
            c = r.choice(rps)
            rig = r.randint(1, 5)
        else:
            c = "rock"
            print(f"{u} vs {c}. You lose.")
            c = r.choice(rps)
            rig = r.randint(1, 5)
    else:
        if u == c:
            print(f"{u} vs {c}. Tie.")
            break
        elif u == "rock":
            if c == "paper":
                print(f"{u} vs {c}. You lose.")
                c = r.choice(rps)
                rig = r.randint(1, 5)
            else:
                print(f"{u} vs {c}. You win.")
                break
        elif u == "paper":
            if c == "rock":
                print(f"{u} vs {c}. You win.")
                break
            else:
                print(f"{u} vs {c}. You lose.")
                c = r.choice(rps)
                rig = r.randint(1, 5)
        elif u == "scissors":
            if c == "rock":
                print(f"{u} vs {c}. You lose.")
                c = r.choice(rps)
                rig = r.randint(1, 5)
            else:
                print(f"{u} vs {c}. You win.")
                break
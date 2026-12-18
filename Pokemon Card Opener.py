import random as r
import time as t

com = ["Charmander", "Squirtle", "Bulbasaur", "Eevee", "Magikarp", "Pidgey", "Rattata", "Caterpie", "Gastly", "Bidoof"]
uncom = ["Charmeleon", "Wartortle", "Ivysaur", "Haunter", "Kadabra", "Growlithe", "Scyther"]
rr = ["Charizard", "Blastoise", "Venusaur", "Gengar", "Dragonite"]
urr = ["Mewtwo ex", "Rayquaza VMAX", "Pikachu ex"]
ivo = [50, 64, 75]
lmt = r.choice(ivo)
inv = 0

while True:
    c = r.randint(1, 8)
    input("Press enter to pull a pokemon card: ")
    if c <= 3:
        if inv == lmt:
            kar = r.choice(urr)
            print(f"You've pulled {kar}. Rarity: Ultra Rare")
            t.sleep(2)
            inv = 0
            print(f"Inventory reset. Reason: Full. Cards: {inv}")
            break
        else:
            kar = r.choice(com)
            inv += 1
            print(f"You've pulled {kar}. Rarity: Common")
    elif c > 3 and c <= 6:
        if inv == lmt:
            kar = r.choice(urr)
            print(f"You've pulled {kar}. Rarity: Ultra Rare")
            t.sleep(2)
            inv = 0
            print(f"Inventory reset. Reason: Full. Cards: {inv}")
            break
        else:
            kar = r.choice(uncom)
            inv += 1
            print(f"You've pulled {kar}. Rarity: Uncommon")
    else:
        if inv == lmt:
            kar = r.choice(urr)
            print(f"You've pulled {kar}. Rarity: Ultra Rare")
            t.sleep(2)
            inv = 0
            print(f"Inventory reset. Reason: Full. Cards: {inv}")
            break
        else:
            kar = r.choice(rr) 
            inv += 1
            print(f"You've pulled {kar}. Rarity: Rare")

import time as t
import random as r

tws = ["floccinaucinihilipilification", "hippopotomonstrosesquippedaliophobia", "pneumonoultramicroscopicsilicovolcanoconiosis", "supercalifragilisticexpialidocious", "antidisestablishmentarianism", "pseudopseudohypoparathyroidism", "spectrophotofluorometrically",  "electroencephalographically", "immunoelectrophoretically", "otorhinolaryngological", "psychophysicotherapeutics", "thyroparathyroidectomized", "radioimmunoelectrophoresis", "psychoneuroendocrinological", "hepaticocholangiogastrostomy", "spectrophotometrically", "dichlorodiphenyltrichloroethane", "counterrevolutionaries", "deinstitutionalization", "compartmentalization", "internationalization", "disproportionateness", "incomprehensibilities", "uncharacteristically", "honorificabilitudinitatibus", "subcompartmentalization", "overintellectualization", "magnetohydrodynamically", "electrocardiographically", "phosphatidylethanolamine", "tetraiodophenolphthalein", "anatomicopathological", "hypercholesterolemia", "lymphangioleiomyomatosis", "pancreatoduodenectomy", "uvulopalatopharyngoplasty", "blepharoconjunctivitis", "cholangiopancreatography", "encephalomyocarditis", "esophagogastroduodenoscopy"]
a = 0
tt = True

while tt:
    tw = r.choice(tws)
    s = t.time()
    i = input(f"Type {tw}: ").lower()
    e = t.time()
    rs = e-s
    print(f"Result: {rs} seconds.")
    if i == tw:
        if rs <= 1:
            print("Yo, I'm not a dumbass. Don't think you can get away with copy-pasting, you absolute cheater. And if you're trying to cheat, that means you're slower by many, many miles than a snail travelling at 0.03 miles per hour.")
            break
        elif rs > 1 and rs <= 3:
            print("Wow. Ok, fast typing speed. Wow, wow, wow. Very interesting.")
            break
        elif rs > 3 and rs <= 4.50:
            print("Don't think you're a fast typer. You aren't even fast, you're so slow that you shit faster than you type.")
            a += 1
            if a == 10:
                print("You literally spent 10 tries trying to type something easy. Genuinely, use some advanced voice chat to just use your voice, not your keyboard. I honestly wouldn't be shocked if you were not even close to a snail but a banana slug.")
                break
        elif rs > 4.50 and rs <= 6:
            print("What are you, a human, or an animal disguised wearing human clothes?")
            a += 1
            if a == 10:
                print("You literally spent 10 tries trying to type something easy. Genuinely, use some advanced voice chat to just use your voice, not your keyboard. I honestly wouldn't be shocked if you were not even close to a snail but a banana slug.")
                break
        elif rs > 6 and rs <= 8:
            print("Based on your typing speed, your brain thinks about 1+1 for 2 days and gets the answer 3.")
            a += 1
            if a == 10:
                print("You literally spent 10 tries trying to type something easy. Genuinely, use some advanced voice chat to just use your voice, not your keyboard. I honestly wouldn't be shocked if you were not even close to a snail but a banana slug.")
                break
        elif rs > 8 and rs <= 10:
            print("Genuinely, a trained sloth would type faster than you, and by two miles.")
            a += 1
            if a == 10:
                print("You literally spent 10 tries trying to type something easy. Genuinely, use some advanced voice chat to just use your voice, not your keyboard. I honestly wouldn't be shocked if you were not even close to a snail but a banana slug.")
                break
        elif rs > 10 and rs <= 12:
            print("At this point, why do you even have a keyboard? You type slower than a snail. In fact, I'm surprised that you even care to type anything.")
            a += 1
            if a == 10:
                print("You literally spent 10 tries trying to type something easy. Genuinely, use some advanced voice chat to just use your voice, not your keyboard. I honestly wouldn't be shocked if you were not even close to a snail but a banana slug.")
                break
        elif rs > 12:
            print("Oh, I get it! Hi toddler! How are you? You must be very smart that you can type!")
            a += 1
            if a == 10:
                print("You literally spent 10 tries trying to type something easy. Genuinely, use some advanced voice chat to just use your voice, not your keyboard. I honestly wouldn't be shocked if you were not even close to a snail but a banana slug.")
                break
    else:
        print("Brother, what's your brain made up of? Rotten gum, not even normal gum? You didn't have to guess, you didn't have to think, you didn't need to have luck, just copy the word. If you can't even do that, then what can you do? Keep yourself unemployed? You at this point are probably a 0-watt powered brainless idiot or have the brain and instincts of a rock. I'd be surprised if you were even a human.")
        a += 1
        if a == 10:
            print("You literally spent 10 tries trying to type something easy. Genuinely, use some advanced voice chat to just use your voice, not your keyboard. I honestly wouldn't be shocked if you were not even close to a snail but a banana slug.")
            break
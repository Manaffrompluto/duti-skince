import datetime as dt
u = input("What's your name?: ")
print(f"Hello {u}!")
n = dt.date.today()
print(f"Today's date is {n}.")

m = input("What's your mood right now? Happy, neutral, angry or sad?: ").lower()
if m == "happy":
    print("Then go outside, go for a walk or play something.")
elif m == "neutral":
    print("Ok. Play outside or just relax.")
elif m == "sad":
    print("Go outside and touch some grass. Trust me, it will feel good.")
elif m == "angry":
    print("Take a deep breath, try to calm down or just go and do what you like to do.")

el = int(input("What's your energy level today? (out of 100): "))
if el <= 20:
    print("Your energy is very low. You don't have enough energy for the day.")
elif el > 20 and el <= 60:
    print("Your energy is moderate. You have a sufficient but not much amount of energy for the day.")
elif el > 60 and el <= 70:
    print("Your energy is good today. You have a well amount of energy for the day.")
elif el > 70:
    print("Your energy is high today. You have a highly sufficient and well amount of energy for the day.")

import time as tada
import random as ran

h = ["Doodoo Veenus", "Canfer", "donteattoday"]
input("Press enter to scan for a virus: ")
print("Scanning...")
tada.sleep(ran.randint(25, 35))
f = ran.choice(h)
if f == "Doodoo Veenus":
    print(f"There is a virus called {f} located in your C: directory.")
    i = input("Delete, quarantine or ignore?: ").strip().lower()
    if i == "delete":
        print("The virus has been successfully deleted alongside Chrome and system64.")
    elif i == "quarantine":
        print("The virus has successfully been sent to all other parts of your directories.")
    elif i == "ignore":
        print("The virus has wiped out all your folders and deleted your wifi.")
    else:
        print("All your apps have been eaten.")
elif f == "Canfer":
    print(f"There's a virus named {f} in your C:/Users/verydefinitely_schoolstuff folder.")
    i = input("Delete, quarantine or ignore?: ").strip().lower()
    if i == "delete":
        print("All your folders except the virus have been deleted successfully.")
    elif i == "quarantine":
        print("Your account has been put on quarantine.")
    elif i == "ignore":
        print("The virus has successfully deleted your Microsoft and Google accounts permanently.")
    else:
        print("The wind has successfully taken your homework.")
else:
    print(f"There's a virus called {f} in the system32 folder.")
    i = input("Delete, quarantine or ignore?: ").strip().lower()
    if i == "delete":
        print("Everything has been deleted successfully.")
    elif i == "quarantine":
        print("All your images and your PIN have been successfully sent to Temu for safety.")
    elif i == "ignore":
        print("The virus has successfully hacked your OS and is currently checking your private folder.")
    else:
        print("Your private folder has been sent to police.")
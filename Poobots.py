import random as ra
import time as ti
class rbt:
    def o(self):
        return f"Hello, I'm {self.n} and I help others. My current battery is {self.b}%."
    def t(self):
        return f"Haiti, me {self.n} and e do thing,. Right now bateri %{self.b}"

tw = rbt()
tw.n = input("pls me nam: ")
tw.b = int(input("i battary?: "))
h = 20 - tw.b
print(tw.t())
i = input("carg i? -y // n-: ").lower()
if i == "yes" or i == "y":
    print("cargoing")
    for hi in range(h):
        ti.sleep(ra.randint(2, 3))
        tw.b += 1
    print("tank u fah chargi buter full")
on = rbt()
on.n = "Tom"
on.b = ra.randint(60, 95)
h = 95 - on.b
print(on.o())
i = input("Charge me? (yes/no): ").lower()
if i == "yes" or i == "y":
    print("Charging.")
    for hi in range(h):
        ti.sleep(ra.randint(1, 3))
        on.b += 1
    print("Battery full. Thanks for charging me.")
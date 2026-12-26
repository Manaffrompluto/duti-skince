from abc import ABC, abstractmethod
import inspect

class a(ABC):
    def __init__(self, n, h):
        self.n = n
        self.h = h
    def d(self):
        print(f"Name: {self.n} | Habitat: {self.h}")
    @abstractmethod
    def s(self):
        pass
class d(a):
    def __init__(self, n, h, b):
        a.__init__(self, n, h)
        self.b = b
    def s(self):
        print(f"A {self.b} (name: {self.n}) barks.")
class p(a):
    def __init__(self, n, h, p):
        super().__init__(n, h)
        if p == "":
            p = "whatever you say in front of it"
        self.p = p
    def s(self):
        print(f"A {self.n} repeats {self.p}.")
class l(a):
    def __init__(self, n, h, pr):
        super().__init__(n, h)
        self.pr = pr
    def s(self):
        print(f"A {self.n} (pride: {self.pr}) roars.")
def rs(ans):
    if ans == 0:
        print("Look at the performance of the air.")
    for an in ans:
        an.d()
        an.s()
dn = input("What do you want to name the dog (Appling would be best): ")
s = [d(dn, "house (doesn't count if you're homeless)", "Golden Retriever"), p("Scarlet Macaw", "Tropical Rainforest", "whatever you say in front of it"), l("Panthera leo", "Savannah", "Marsh Pride (the lion version not having pride of your marshmallows)")]
rs(s)
rs([])
print(f"Abstract (idk what just shut up): {inspect.isabstract(a)}")
print(f"Animal (obviously): {isinstance(s[0], a)}, Parrot (sorry for being Captain Obvious): {isinstance(s[0], p)}")
print(c.__name__ for c in l.__mro__)
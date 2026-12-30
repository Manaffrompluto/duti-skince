from abc import ABC, abstractmethod
import inspect
class m(ABC):
    def __init__(self, n, f):
        self.n = n
        self.f = f
    def ii(self):
        print(f"{self.n} ({self.f})")
    @abstractmethod
    def ps(self):
        pass
class g(m):
    def __init__(self, n, f, st):
        super().__init__(n, f)
        self.st = st
    def ps(self):
        print(f"{self.st} strings make a noise known as a strum.")
class t(m):
    def __init__(self, n, f, d):
        super().__init__(n, f)
        self.d = d
    def ps(self):
        print(f"A table or tabla or whatever has {self.d} drums and makes a boom-ring.")
b = [g("Electric", "String", 6), t("Table", "Percussion", 2)]
for i in b:
    i.ii()
    i.ps()
print(f"Instrument abstract: {inspect.isabstract(m)}")
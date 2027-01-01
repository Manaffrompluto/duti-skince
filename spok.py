class s:
    def __init__(self, p, sc):
        self.p = p
        self.__sc = 0
        self.ssc = sc
    def gc(self):
        return self.__sc
    def sc(self, ns):
        v = type(ns) is int and ns >= 0
        if v:
            self.__sc = ns
        else:
            print(f"invalid typeshi {ns!r} rejected")
            return v
    def i(self):
        print(f"{self.p} {self.gc()} sca")
    def p(self):
        print(f"{self.p} is a pea")
class bobo(s):
    def i(self):
        print(f"b = {self.p} get running running {self.gc()}")
    def p(self):
        print(f"{self.p} is run home")
class futi(s):
    def i(self):
        print(f"f:: - {self.p}  {self.gc()} goliz")
    def p(self):
        print(f"{self.p} has be sent ball to outer space")
class baka(s):
    def i(self):
        print(f"ba > {self.p} {self.gc()} shoot")
    def p(self):
        print(f"{self.p} shooting and dunky")
p = input("name player: ")
r = int(input("running: "))
b = [bobo(p, r), futi("Maki Tut", -1), baka("Guy", 3)]
bobo.__sc = 999
for s in b:
    s.i()
    s.p()
print(f"scori 999 give {bobo.self.gc()}")
print(f"attributing: {sorted(vars(bobo))}")
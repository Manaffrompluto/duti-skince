class a:
    def __init__(self, gn, c):
        self.gn = gn
        self.c = c
        self.arr = []
    def ad(self, an):
        if an == "":
            print("Why do you think empty stuff can be added?")
        else:
            self.arr.append(an)
            print(f"{an} added.")
    def r(self, re):
        if re in self.arr:
            self.arr.remove(re)
            print(f"{re} removed.")
        else:
            print("You can't remove something that ain't there bruh.")
    def v(self):
        print(f"{self.gn} {self.c} student's paintings: {len(self.arr)}")
        n = 1
        for an in self.arr:
            print(f"{n}. {an}")
            n += 1
    def __del__(self):
        print(f"{self.gn} has been crushed.")
g = a("Monto Lizo", "Antarctica")
while True:
    i = input("Add, remove, view or exit?: ").strip().lower()
    if i == "1" or i == "add":
        g.ad(input("Name: ").strip())
    elif i == "2" or i == "remove":
        g.r(input("Wat to remove?: "))
    elif i == "3" or i == "view":
        g.v()
    elif i == "4" or i == "exit":
        print("Okie, u have exited.")
        break
    else:
        print("Tip: read.")
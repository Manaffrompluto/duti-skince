class p:
    def __init__(self, n, g):
        self.n = n
        self.g = g
        self.sng = []
        print(f"Playlist: {self.n}, {self.g}")
    def asn(self, sn):
        if sn == "":
            print("Not found.")
        else:
            self.sng.append(sn)
            print(f"{sn} added.")
    def rsn(self, sn):
        if sn in self.sng:
            self.sng.remove(sn)
        else:
            print("You cannot remove a song which doesn't exist here.")
    def d(self):
        print(f"{self.n} {self.g}, sonions: {len(self.sng)}")
        n = 1
        for sn in self.sng:
            print(f"{n}. {sn}")
            n += 1
    def __del__(self):
        print(f"{self.n} has been deleted. YIPPIEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE")
mp = p("Wowie", "Chimney")
while True:
    c = input("Add, remove, view or quit?: ").lower().strip()
    if c == "1" or c == "add":
        mp.asn(input("Ugh, name?: ").strip())
    elif c == "2" or c == "remove":
        mp.rsn(input("What do I freaking remove?: ").strip())
    elif c == "3" or c == "view":
        mp.d()
    elif c == "4" or c == "quit":
        print("OMG, WHAT? I CAN FINALLY MAKE YOU FACE CONSEQUENCES. THANKS SO MUUUUUUUCH")
        break
    else:
        print("I am not becoming Captain Obvious to tell you how to type.")
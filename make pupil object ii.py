class Pupil:
    s = "Chicken Kart Promotion School"
    def i(self):
        return f"helO im supent in {self.s},"
    def d(self):
        return f"mY nem is {self.n}. nd e sudi in cas {self.g},"
jom = Pupil()
jom.n = input("studant nem: ")
jom.g = input("sudeN cas: ")
print(jom.i())
print(jom.d())
print(Pupil.d(jom))
otherjom = Pupil()
otherjom.n = "gigi"
otherjom.g = "paygup"
print(otherjom.d())
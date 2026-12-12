c = ["Enrique", "Adrian", "Sarah", "Guy", "Faaaaaaah"]
print(f"Class list: {c}")

print(f"The total number of students is {len(c)}.")
print(f"First student: {c[0]}, Last student: {c[-1]}.")
print(f"First three students: {c[:3]}")

def rs(names, name):
    if name in names:
        names.remove(name)
        return True
    return False

c.append("Mario")
l = input("The student who leaves the class: ")
print(l + ":", rs(c, l))
print(f"Removing Kevin (not in class): {rs(c, "Kevin")}")
c.sort()
print(f"Sorted students: {c}")

t = {"name": "Mr.Kiwi", "subject": "Math", "xp": 2.2}
print(f"Teacher: {t["name"]}")
print(f"Subject: {t["subject"]}")
print(f"Experience: {t["xp"]}")
print(f"Email: {t.get("email", "not found")}")
t["room"] = "Grade 3"
t.pop("xp")
t["name"] = "Mrs. Ketchup"
print(f"New teacher (as Mr.Kiwi was fired): {t["name"]}")

rn = [1, 2, 3, 4, 5]
d = dict(zip(rn, c))
print(f"Directory: {d}")

def fbr(b, r):
    return b.get(f"{r}, no student with that roll number.")
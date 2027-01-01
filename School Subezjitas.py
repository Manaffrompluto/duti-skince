su = ["Jaka Pepe", 2, "A"]
print(f"Name, class and section: {su[0:3]}")
print(f"Student: {su[0]}")

ml = ["English", "Mathematics", "Art", "English", "Mathematics", "Science", "Library", "Science", "Gym"]
tl = ["Art", "Mathematics", "English", "English", "History", "Mathematics", "History"]
m = set(ml)
t = set(tl)
print(f"Monday routine: {sorted(m)}, Tuesday routine: {sorted(t)}")
print(f"Number of subjects on both days: {len(m)}, {len(t)}")
m.remove("Art")
t.add("CS")
print(f"Updated routines: Monday: {sorted(m)}, Tuesday: {sorted(t)}")
i = m.intersection(t)
e = m.union(t)
d = m.difference(t)
sd = m.symmetric_difference(t)
print(f"Subjects on both days: {i}")
print(f"Subjects on either day: {e}")
print(f"Subjects only on Monday: {d}")
print(f"Subjects on only one of the two days: {sd}")
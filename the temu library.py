b = ["Making Book", "Timmy", "The Adventures of Evil Larry", "What's 1+1?", "Kin Kong"]
print(f"Number of books: {len(b)}")
print(f"Books: {b}")
print(f"First book: {b[0]}, last book: {b[-1]}")
s = [3, 1, 4, 5, 2]
s.sort()
print(f"Sorted code of books: {s}")

b.append("How to Drink Water")
b.remove("Kin Kong")
print(f"Updated book list: {b}")

sc = ["A1", "B5", "D3", "F0", "H8"]
d = dict(zip(b, sc))
print(f"Shelve codes for the books: {d}")

def whr(b):
    return d.get(b)

for t in ["Ka Ka Koo Koo"]:
    print(f"Ka Ka Koo Koo: {whr(t)}, not found")

import random as r
l = {"name": "Mr. Hi", "room": "Reading Room", "books borrowed": r.randint(1, 15)}
print(f"Librarian: {l["name"]}")
print(f"Room: {l["room"]}")
print(f"Books borrowed today: {l["books borrowed"]}")
l["name"] = "Mrs. Kar"
print(f"Other librarian: {l["name"]}")
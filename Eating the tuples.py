p = ("Pasta Arrabiata", "Italian", 20, "Medium")
b = ("Vegetable Burrito", "Mexican", 45, "Hard")
ar = (p, b)

print(f"Pasta info: {p}")
print(f"Pasta name: {p[0]}, Level: {p[-1]}")
print(f"Time to make a burrito: {ar[1][2]}")
print(f"Pasta origin and time to make: {p[1:3]}")
print("Pasta info: ")
for d in p:
    print(f"-{d}")

ps, bs = {"tomato", "garlic", "olive oil", "chilli", "pasta"}, {"rice", "oregano", "garlic", "onion", "tomato", "spices"}
print(f"Pasta recipe: {sorted(ps)}, items: {len(ps)}")
print(f"Burrito recipe: {sorted(bs)}, items: {len(bs)}")

ex = input("Add one more ingredient to the pasta: ")
ps.add(ex)
ps.discard("chilli")
ps.discard("basil")
print(f"Updated pasta recipe: {ps}")

ei = ps.union(bs)
s = ps.intersection(bs)
op = ps.difference(bs)
ns = ps.symmetric_difference(bs)
print(f"Pasta and burrito items: {sorted(ei)}")
print(f"Items in pasta and burrito recipe: {sorted(s)}")
print(f"Items in pasta only: {sorted(op)}")
print(f"Pasta items not shared with burrito: {sorted(ns)}")

print(f"Garlic in pasta?: {"garlic" in ps}")
print(f"Braces make a {type({}).__name__} and set() makes a {type(set()).__name__}.")
print(f"If something is shared with an empty set: {ps.intersection(set())}")
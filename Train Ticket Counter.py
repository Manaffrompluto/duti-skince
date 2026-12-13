s = ["philadelphia", "boston", "chicago", "los angeles", "seattle", "washington d.c"]
pn = input("Enter your full name: ")
f = input("Enter your starting station (Philadelphia, Boston, Chicago, Los Angeles, Seattle, Washington D.C): ").lower()
d = input("Enter your destination (Philadelphia, Boston, Chicago, Los Angeles, Seattle, Washington D.C): ").lower()
ff = s.index(f)
dd = s.index(d)

c = abs(dd - ff)
fp = c * 20
print(f"The price for each ticket is ${fp}.")
nt = int(input("Enter how many tickets you want to book: "))
fp2 = fp * nt
print(f"The total price is ${fp2}.")

b = int(input("Pay: "))

if b == fp2:
    print(f"You have successfully booked a train. Name: {pn}, From: {f}, To: {d}")
elif b > fp2:
    print(f"You have successfully booked a train. Your exchange is ${b - fp2}. Name: {pn}, From: {f}, To: {d}")
elif b < fp2:
    print(f"Please pay the full amount. Your refund is ${b}. Ticket: not booked.")
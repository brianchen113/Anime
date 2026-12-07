users = [
    {"name": "Alice", "role": "admin"},
    {"name": "Bob", "role": "user"},
    {"name": "Charlie", "role": "admin"},
    {"name": "David"},
    {"name": "Eve", "role": "moderator"}]

for i in users:
    try:
        if i["role"] == "admin":
            print(i["name"])
        else:
            print("No")
    except KeyError:
        continue





def number(x):
   for i in range(x):
       x / (i + 1) == int
       if x / (i + 1) == int:
            print(x / i + 1)

g = int(input("Choose a number"))
number(g)
    
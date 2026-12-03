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
    x = int(input("Choose a number. "))
    if x > 10:
        print(x,"is greater than 10")
    else:
        print(x,"is less than 10")

number(5)
    
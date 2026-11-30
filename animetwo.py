import json

with open("jikan.json", "r", encoding="utf-8") as f:
    data = json.load(f)

anime_list = data["data"]

def titlescore(x, y):
    great = int
    great = 0
    for name in range(x, y):
            print(anime_list[name]["title"])
            print(anime_list[name]["score"])
            great += 1
    print(f"There are {great} anime with a score of above 9.00. ")

titlescore(0, len(anime_list))


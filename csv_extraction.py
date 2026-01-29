import csv
from bs4 import BeautifulSoup as bs
from urllib.request import Request, urlopen

record = [["Entry", "Name", "Typing", "Total", "HP", "Attack", "Defense", "Special Attack", "Special Defense", "Speed"]]
pokedex = bs(urlopen(Request(
    "https://pokemondb.net/pokedex/all",
    headers={"User-Agent": "Mozilla/5.0"}
)).read().decode("UTF-8"), "html.parser")

p_table = pokedex.find_all("table")[0].find_all("tr")

for p in p_table[1:]:
    stats = p.find_all("td")
    entry = int(stats[0]['data-sort-value'])
    name = stats[1].find_all("a")[0].getText()
    types = stats[2].find_all("a")
    typing = ""
    if len(types)==1:
       typing = f"{types[0].getText()}"
    else:
        typing = f"{types[0].getText()}/{types[1].getText()}"
    total = int(stats[3].getText())
    hp = int(stats[4].getText())
    attack = int(stats[5].getText())
    defense = int(stats[6].getText())
    sp_attack = int(stats[7].getText())
    sp_defense = int(stats[8].getText())
    speed = int(stats[9].getText())
    instance = [entry, name, typing, total, hp, attack, defense, sp_attack, sp_defense, speed]
    record.append(instance)
    print(f"{name} appended")

with open('output.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(record)
print("Successfully extracted data")

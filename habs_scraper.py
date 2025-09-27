import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://www.hockey-reference.com/teams/MTL/2025.html"
response = requests.get(URL)

response.encoding = "utf-8"

soup = BeautifulSoup(response.text, "html.parser")
table = soup.find("table", {"id": "player_stats"})

if not table:
    print("Could not find the player_stats table on the webpage")
    exit()

headers = [th.getText() for th in table.find("thead").find_all("th")][11:]
rows = table.find("tbody").find_all("tr")

player_stats = []
for row in rows:
    if row.get("class") == ["thead"]:
        continue
    cells = row.find_all("td")
    if not cells:
        continue
    player = [cell.getText() for cell in cells]
    while len(player) < len(headers):
        player.append(None)

    player_stats.append(player)

df = pd.DataFrame(player_stats, columns=headers)

df.to_csv("Habs_Stats.csv", index=False, encoding="utf-8")
print("✅ Montreal Canadiens stats have been saved to the file Habs_Stats.csv")

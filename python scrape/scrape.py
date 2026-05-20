import requests
from bs4 import BeautifulSoup

url = "https://www.transfermarkt.com/afc-bournemouth_liverpool-fc/statistik/spielbericht/4626019"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36"
}
response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

with open("ade.html", "wt", encoding="utf-8") as file:
    file.write(soup.prettify())
    file.write("\n")
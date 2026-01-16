import requests

test = requests.get("https://api.jikan.moe/v4/genres/anime/")
for i in range(78):
    print(test.json()["data"][i]["name"], test.json()["data"][i]["count"])

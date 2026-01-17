import requests

test = requests.get("https://api.jikan.moe/v4/genres/anime/")
for i in range(78):
    genre_name = test.json()["data"][i]["name"]
    genre_count = test.json()["data"][i]["count"]
    print(genre_name, genre_count)

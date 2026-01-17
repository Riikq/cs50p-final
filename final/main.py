import requests


def main():
    lists = ["1. random anime title", "2. search by id", "3. search by genres"]
    for i in lists:
        print(i)
    user_input = input("Hello, pick your choice: ")
    if user_input == "1":
        anime_id = id_random()
        print("random anime title")

    elif user_input == "2":
        anime_id = input("anime id: ")

    elif user_input == "3":
        print(genres_all())
        usr = input("Select genres: ")
        if usr.isdigit():
            params = {"genres": usr, "limit": 10}
            gen = requests.get("https://api.jikan.moe/v4/anime/", params=params)
            if 1 <= int(usr) <= 78:
                for anime in gen.json()["data"]:
                    print(anime["title"])
            else:
                print("Genre ID out of range")
        else:
            print("Please enter a number")
    else:
        return

    #    content = search_anime(anime_id)
    #    if content:
    #        title_eng = content["title_english"]
    #        title_jap = content["title_japanese"]
    #        print(f"jp: {title_jap}\nen: {title_eng}")
    #        print(f"MAL site: https://myanimelist/anime/{anime_id}")
    #    else:
    #        return


def genres_all():
    genres = requests.get("https://api.jikan.moe/v4/genres/anime/")
    for i in range(78):
        genre_name = genres.json()["data"][i]["name"]
        genre_count = genres.json()["data"][i]["count"]
        print(f"{i}.", genre_name, f"({genre_count})")


def id_random():
    res = requests.get("https://api.jikan.moe/v4/random/anime")
    res.raise_for_status()
    return res.json()["data"]["mal_id"]


def search_anime(n):
    try:
        anime_id = requests.get(f"https://api.jikan.moe/v4/anime/{n}/", timeout=5)
        anime_id.raise_for_status()
        return anime_id.json()["data"]
    except requests.RequestException as e:
        print(f"Request failes: {e}")
        return None


main()

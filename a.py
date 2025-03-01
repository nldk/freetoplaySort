import requests
while True:
    sortid= input("Where to sort?: ").lower()
    sort = input("Qwaury?: ")
    request = requests.get("https://www.freetogame.com/api/games")
    if request.status_code == 200:
        json = request.json()
        for i in json:
            if sortid == "d":
                if sort in i["short_description"]:
                    print(f"{i["title"]}, {i["game_url"]}")
            else :
                if sort in i[sortid]:
                    print(f"{i["title"]}, {i["game_url"]}")
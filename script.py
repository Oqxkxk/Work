import requests

country = input("Введіть назву країни: ")

url = f"http://universities.hipolabs.com/search?country={country}"
response = requests.get(url)
data = response.json()

if len(data) > 0:
    university = data[0]

    print("Країна:", country)
    print("Університет:", university["name"])
    print("Сайт:", university["web_pages"][0])
    print("Домен:", university["domains"][0])
else:
    print("Університетів не знайдено.")
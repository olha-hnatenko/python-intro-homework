import os

import requests
offset = 0
url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population&limit=100"
api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

if not api_key:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

headers = {"Authorization": f"Bearer {api_key}"}
countries = []
while True:
    try:
        response = requests.get(url, params={"offset": offset}, headers=headers)
    except requests.exceptions.RequestException:
        print("Error: Could not reach the server. Check your connection and try again.")
        exit()
    if response.status_code != 200:
        print(f"Error: REST Countries returned status code {response.status_code}.")
        exit()
    data = response.json()
    countries.extend(data["data"]["objects"])
    if not data["data"]["meta"]["more"]:
        break
    offset += 100

cleaned = []
for country in countries:
    capitals = country.get("capitals", [])
    if capitals:
        capital = capitals[0]["name"]
    else:
        capital = "N/A"
    cleaned.append({
        "name": country["names"]["common"],
        "capital": capital,
        "region": country["region"],
        "population": country["population"]
    })
while True:
    print("=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")
    choice = input("Choose an option: ")
    if choice == "3":
        break
    elif choice == "1":
        search_term = input("Enter a country name: ")
        results = [country  for country in cleaned if search_term.lower() in country["name"].lower()]
        for country in results:
            print(f"Name: {country['name']}, Capital: {country['capital']}, Region: {country['region']}, Population: {country['population']}")
        if not results:
            print("No matching countries found.")
    elif choice == "2":
        region = input("Enter a region: ")
        results = [country for country in cleaned if region.lower() == country["region"].lower()]
        results.sort(key=lambda country: country["population"], reverse=True)
        for country in results:
            print(f"Name: {country['name']}, Capital: {country['capital']}, Region: {country['region']}, Population: {country['population']}")
        if not results:
            print("No countries found in that region.")
    else:
        print("Invalid option. Please try again.")
    print()
        
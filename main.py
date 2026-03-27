import requests
import json

# SpaceX API
url = "https://api.spacexdata.com/v4/launches/latest"
response = requests.get(url)

data = response.json()

with open("spacex_launch.json", "w") as f:
    json.dump(data, f, indent=4)

print("SpaceX data saved locally 🚀")
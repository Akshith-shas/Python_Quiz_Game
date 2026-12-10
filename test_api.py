
import requests

url = "https://opentdb.com/api.php"

params = {
    "amount": 5,
    "type": "multiple"
}

response = requests.get(url, params=params, timeout=10)

data = response.json()

print(data)

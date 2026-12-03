import urllib.request
import json

url = "https://jsonplaceholder.typicode.com/posts/1"

response = urllib.request.urlopen(url)
data = json.loads(response.read().decode())

with open("response.json", "w") as file:
    json.dump(data, file, indent=4)

print("API Data Retrieved Successfully!")
print(json.dumps(data, indent=4))

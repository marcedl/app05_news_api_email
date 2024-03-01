import requests

api_key = "REMOVED_API_KEY"
url = "https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey=REMOVED_API_KEY"

request = requests.get(url)
content = request.json()
print(content["articles"])
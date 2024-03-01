import requests

api_key = "REMOVED_API_KEY"
url = "https://newsapi.org/v2/everything?q=apple&from=2024-02-29&to=2024-02-29&sortBy=popularity&apiKey=REMOVED_API_KEY"

#Make a request 
request = requests.get(url)

#Got a dictionary with data
content = request.json()

#Access the data 
for article in content["articles"]:
    print(article["title"])
    print(article["description"])
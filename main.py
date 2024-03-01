import requests
from send_email import send_email

api_key = "REMOVED_API_KEY"
url = "https://newsapi.org/v2/everything?q=apple&from=2024-02-29&to=2024-02-29&sortBy=popularity&apiKey=REMOVED_API_KEY"

#Make a request 
request = requests.get(url)

#Got a dictionary with data
content = request.json()

#Access the data 
body = ""
for article in content["articles"]:
    if article["title"] is not None:
        body = body + article["title"] + "\n" + article["description"] + "\n" + article["url"] + 2*"\n"
       
body = body.encode("utf-8")
send_email(body)
from getpass import getpass
import requests
from send_email import send_email

api_key = getpass("Enter News API key: ").strip()

url = "https://newsapi.org/v2/everything"

params = {
    "q": "tesla",
    "sortBy": "publishedAt",
    "apiKey": api_key,
    "language": "en"
}

# Make request
request = requests.get(url, params=params, timeout=30)
request.raise_for_status()

# Get a dictionary with data
content = request.json()

body = "Subject: Today's Tesla News\n\n"

# Access article titles and descriptions
for article in content["articles"][:20]:
    if article["title"] is not None:
        body += (
            f"{article['title']}\n"
            f"{article['description'] or ''}\n"
            f"{article['url']}\n\n"
        )

send_email(body.encode("utf-8"))

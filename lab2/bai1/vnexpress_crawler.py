import requests
from bs4 import BeautifulSoup

def crawl_vnexpress():

    url = "https://vnexpress.net/rss/tin-moi-nhat.rss"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "xml")
    items = soup.find_all("item")
    articles = []
    for item in items[:10]:
        title = item.title.text
        link = item.link.text
        summary = item.description.text
        articles.append({
            "title": title,
            "link": link,
            "summary": summary
        })
    return articles
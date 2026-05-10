import requests

def get_news():
    """
    Hàm này sẽ:
    1. Gọi API tin tức
    2. Lấy danh sách bài báo
    3. Trả về 10 bài đầu tiên dạng JSON
    """
    API_KEY = "5acf28f72cfd45958fca6b828be55b37"

    try:
        url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={API_KEY}"
        
        response = requests.get(url)
        data = response.json()
        print(data)
        
        if data.get("status") != "ok":
            return {"error": data.get("message", "Lỗi lấy tin tức")}
        
        articles = []
        for a in data.get("articles", [])[:10]:
            articles.append({
                "title": a.get("title", "Không có tiêu đề"),
                "description": a.get("description", ""),
                "url": a.get("url", "#"),
                "source": a.get("source", {}).get("name", "Unknown")
            })
        return articles
    except Exception as e:
        return {"error": str(e)}

#get_news()
 

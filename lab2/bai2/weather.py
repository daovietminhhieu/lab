import requests

def get_weather(city="Da Nang"):
    """
    Hàm này sẽ:
    1. Gọi API của OpenWeatherMap
    2. Nhận dữ liệu thời tiết dạng JSON
    3. Trả về thông tin: nhiệt độ, độ ẩm, mô tả thời tiết
    """
    API_KEY = "f3833310aee73f3f4aa1ba6063740414"

    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)
        data = response.json()
        print(data)
        
        if data.get("cod") != 200:
            return {"error": data.get("message", "City not found")}
        
        return {
            "city": city,
            "temp": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "description": data["weather"][0]["description"]
        }
    except Exception as e:
        return {"error": str(e)}

#get_weather()

import requests

def get_covids(country="vietnam"):
    """
    Hàm này sẽ:
    1. Gọi API Covid historical cho một quốc gia
    2. Gọi API Covid country để lấy dữ liệu hiện tại
    3. Trả về cả dữ liệu hiện tại và timeline để vẽ biểu đồ
    """
    
    try:
        # Lấy dữ liệu timeline (theo thời gian)
        timeline_url = f"https://disease.sh/v3/covid-19/historical/{country}?lastdays=30"
        timeline_response = requests.get(timeline_url)
        timeline_data = timeline_response.json()
        
        # Lấy dữ liệu hiện tại (ca nhiễm, hồi phục, tử vong)
        country_url = f"https://disease.sh/v3/covid-19/countries/{country}"
        country_response = requests.get(country_url)
        country_data = country_response.json()
        
        timeline = timeline_data.get("timeline", {})
        
        return {
            "country": country_data.get("country", country),
            "current": {
                "cases": country_data.get("cases", 0),
                "todayCases": country_data.get("todayCases", 0),
                "deaths": country_data.get("deaths", 0),
                "todayDeaths": country_data.get("todayDeaths", 0),
                "recovered": country_data.get("recovered", 0),
                "todayRecovered": country_data.get("todayRecovered", 0),
                "active": country_data.get("active", 0)
            },
            "timeline": timeline
        }
    except Exception as e:
        return {"error": str(e)}

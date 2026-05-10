import requests

def get_exchange_rates(base_currency="USD"):
    """
    Lấy tỷ giá nhiều loại tiền tệ sang VND
    Trả về dictionary với key là mã tiền, value là giá trị quy đổi sang VND
    """
    
    API_KEY = "985d88f0d098b99bb89733c2"

    # dùng f-string
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base_currency}"

    try:
        response = requests.get(url)
        data = response.json()

        usd_to_vnd = data['conversion_rates']['VND']
        
        # Trả về nhiều loại tiền tệ phổ biến
        rates = {
            "USD": usd_to_vnd,
            "EUR": usd_to_vnd / data['conversion_rates']['EUR'],
            "GBP": usd_to_vnd / data['conversion_rates']['GBP'],
            "JPY": usd_to_vnd / data['conversion_rates']['JPY'],
            "CNY": usd_to_vnd / data['conversion_rates']['CNY'],
            "AUD": usd_to_vnd / data['conversion_rates']['AUD'],
            "CAD": usd_to_vnd / data['conversion_rates']['CAD'],
            "SGD": usd_to_vnd / data['conversion_rates']['SGD'],
            "KRW": usd_to_vnd / data['conversion_rates']['KRW'],
            "THB": usd_to_vnd / data['conversion_rates']['THB']
        }

        return rates

    except Exception as e:
        return {"error": str(e)}
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time
import os

def get_lazada_products(keyword="điện thoại"):
    """
    - Input: keyword (từ khóa muốn tìm kiếm trên Lazada)
    - Output: trả về danh sách 10 sản phẩm đầu tiên (ở dạng list các dict)
    - Chứa: title, price, img, link
    """
    try:
        options = Options()
        options.add_argument("--headless=new")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        
        temp_dir = os.path.join(os.path.dirname(__file__), "temp_driver")
        os.makedirs(temp_dir, exist_ok=True)
        
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

        url = f"https://www.lazada.vn/catalog/?q={keyword}"
        driver.get(url)

        time.sleep(8)

        driver.execute_script("window.scrollTo(0, 400);")
        time.sleep(2)

        products = driver.find_elements(By.CSS_SELECTOR, ".Bm3ON")
        data = []

        for p in products[:10]:
            try:
                title = p.find_element(By.CSS_SELECTOR, ".RfADt").text
            except:
                title = "Không rõ tên"

            try:
                price = p.find_element(By.CSS_SELECTOR, ".ooOxS").text
            except:
                price = "Không rõ giá"

            try:
                img_tag = p.find_element(By.TAG_NAME, "img")
                img = img_tag.get_attribute("data-src") or img_tag.get_attribute("src")
            except:
                img = ""

            try:
                link = p.find_element(By.TAG_NAME, "a").get_attribute("href")
            except:
                link = "#"

            data.append({
                "title": title,
                "price": price,
                "img": img,
                "link": link
            })

        driver.quit()
        return data
    except Exception as e:
        print(f"Lỗi cào dữ liệu: {str(e)}")
        return {"error": str(e)}

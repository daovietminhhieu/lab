from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

from db import getmysql_connection

def get_lazada_product(keyword='điện thoại'):

    options = webdriver.ChromeOptions()

    options.add_argument("--headless")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    url = f"https://www.lazada.vn/catalog?q={keyword}"

    driver.get(url)

    time.sleep(5)

    products = driver.find_elements(By.CSS_SELECTOR, ".Bm3ON")
    print(products)
    data = []

    for p in products[:20]:

        try:

            title = p.find_element(
                By.CSS_SELECTOR,
                ".RfADt"
            ).text

            price = p.find_element(
                By.CSS_SELECTOR,
                ".ooOxS"
            ).text

            # Sold
            try:
                sold = p.find_element(
                    By.CSS_SELECTOR,
                    "._1cEkb"
                ).text
            except:
                sold = "Không rõ"

            # Rating
            try:
                rating_stars = p.find_elements(
                    By.CSS_SELECTOR,
                    "._9-ogB.Dy1nx"
                )
                star_count = len(rating_stars)
                try:
                    rating_count = p.find_element(
                        By.CSS_SELECTOR,
                        ".qzqFw"
                    ).text
                    rating = f"{star_count} sao {rating_count}"
                except:
                    rating = f"{star_count} sao"
            except:
                rating = "Chưa rõ"

            # Image
            try:
                img = p.find_element(
                    By.TAG_NAME,
                    "img"
                ).get_attribute("src")
            except:
                img = ""

            # Link
            try:
                link = p.find_element(
                    By.CSS_SELECTOR,
                    "a"
                ).get_attribute("href")
            except:
                link = ""

            # ADD TO ARRAY
            data.append((
                title,
                price,
                sold,
                rating,
                img,
                link
            ))

        except Exception as e:

            print("Lỗi:", e)

            continue

    driver.quit()

    print(data)

    return data

def save_to_mysql(data):
    conn = getmysql_connection()
    cursor = conn.cursor()
    sql = """
        INSERT INTO lazada_products (title, price, sold, rating, img, link)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.executemany(sql, data)
    conn.commit()
    conn.close()
    print("Đã lưu dữ liệu vào MySQL thành công!")

if(__name__ == "__main__"):
    data = get_lazada_product()
    save_to_mysql(data)

from flask import Flask, render_template
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import json

app = Flask(__name__)


def get_data_from_other_site(keyword):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    url = f"https://tiki.vn/search?q={keyword}"
    driver.get(url)

    WebDriverWait(driver, 15).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a.product-item"))
    )

    products = driver.find_elements(By.CSS_SELECTOR, "a.product-item")

    data = []

    for product in products[:13]:
        try:
            print("product:", product.get_attribute("outerHTML"))

            # ---------- TITLE ----------
            title = product.find_element(By.CSS_SELECTOR, "h3").text

            # ---------- PRICE ----------
            price = "Liên hệ"
            text = product.get_attribute("innerText")
            if text:
                for line in text.split("\n"):
                    if "₫" in line:
                        price = line.strip()
                        break

            # ---------- IMAGE (NO HELPER) ----------
            img = "https://via.placeholder.com/200"

            try:
                # 1. picture source (webp)
                try:
                    source = product.find_element(By.CSS_SELECTOR, "picture source")
                    srcset = source.get_attribute("srcset")
                    if srcset:
                        img = srcset.split(",")[0].split(" ")[0]
                except:
                    pass

                # 2. img srcset
                if not img or "placeholder" in img:
                    try:
                        img_el = product.find_element(By.TAG_NAME, "img")
                        srcset = img_el.get_attribute("srcset")
                        if srcset:
                            img = srcset.split(",")[0].split(" ")[0]
                    except:
                        pass

                # 3. img src
                if not img or "placeholder" in img:
                    try:
                        img_el = product.find_element(By.TAG_NAME, "img")
                        src = img_el.get_attribute("src")
                        if src:
                            img = src
                    except:
                        pass

            except:
                img = "https://via.placeholder.com/200"

            # ---------- LINK ----------
            link = "#"

            raw = product.get_attribute("data-view-content")

            if raw:
                try:
                    js = json.loads(raw)
                    pid = js["click_data"]["id"]
                    spid = js["click_data"]["spid"]

                    link = f"https://tiki.vn/product-p{pid}.html?spid={spid}"
                except:
                    pass

            # fallback href (loại pixel tracking)
            if link == "#":
                href = product.get_attribute("href")
                if href and "tka.tiki.vn" not in href:
                    link = href if href.startswith("http") else "https:" + href

            # ---------- VALIDATION ----------
            if not title:
                continue

            data.append({
                "title": title,
                "price": price,
                "img": img,
                "link": link
            })

        except Exception as e:
            print("Error:", e)
            continue

    driver.quit()
    return data


@app.route("/")
def home():
    products = get_data_from_other_site("điện thoại")
    return render_template("products_from_other_site.html", products=products)


if __name__ == "__main__":
    app.run(debug=True)
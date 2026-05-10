# 1. Import thư viện 
# Import Flask để tạo web server và render_template để hiển thị giao diện HTML 
# Import render_template gửi dữ liệu từ Python sang file HTML 
from flask import Flask, render_template 

# Import Selenium WebDriver để công cụ tự động mở và điều khiển Chrome, lấy dữ liệu 
from selenium import webdriver 
from selenium.webdriver.common.by import By  # Dùng để tìm kiếm phần tử trên trang Web theo CSS, ID, TAG... 
from webdriver_manager.chrome import ChromeDriverManager  # Tự động tải và quản lý ChromeDriver 
from selenium.webdriver.chrome.service import Service  # Import Service để kết nối WebDriver với ChromeDriver 


# 2. Tạo ứng dụng Flask 
# Khởi tạo ứng dụng web Flask 
app = Flask(__name__) 


# 3. Viết hàm Python:
# get_lazada_data() 
# def get_lazada_data(): 
# Đây là cách khai báo một hàm 
def get_lazada_data(): 

    # 4. Thiết lập Chrome bí mật (không hiện cửa sổ) 
    # Tạo cấu hình cho trình duyệt Chrome 
    options = webdriver.ChromeOptions() 
    options.add_argument("--headless")  # Chạy Chrome ở chế độ ẩn (không mở cửa sổ) 


    # 5. Khởi chạy Chrome WebDriver 
    # Cài và sử dụng ChromeDriver tự động (không cần tải thủ công) 
    service = Service(ChromeDriverManager().install())  # Tạo service cho ChromeDriver 
    driver = webdriver.Chrome(service=service, options=options)  # driver chính là "robot trình duyệt" Selenium 


    # 6. Mở trang web Lazada 
    # Mở URL trang tìm kiếm sản phẩm trên Lazada 
    url = "https://www.lazada.vn/catalog/?q=điện%20thoại" 
    driver.get(url)  # Nhờ driver.get(), Python mở URL giống như người thật. 


    # 7. Lấy danh sách sản phẩm 
    # Lấy danh sách các thẻ sản phẩm (mỗi sản phẩm nằm trong một div có class .Bm3ON) 
    # .Bm3ON: class của khung sản phẩm trên Lazada 
    # find_elements: lấy nhiều phần tử trả về danh sách 
    products = driver.find_elements(By.CSS_SELECTOR, ".Bm3ON") 


    # 8. Tạo List (mảng) để lưu dữ liệu sản phẩm 
    data = []  # data là một list (mảng) lưu nhiều sản phẩm. 


    # 9. Lặp qua từng sản phẩm 
    for product in products[:10]:  # Giới hạn lấy 10 sản phẩm đầu tiên 

        # 10. Lấy từng trường thông tin 
        try: 
            # Lấy tên sản phẩm (nằm trong thẻ có class .RfADt) 
            # RfADt là class CSS của Lazada. <div class="RfADt">Tên sản phẩm...</div> 
            title = product.find_element(By.CSS_SELECTOR, ".RfADt").text 

            # Lấy giá sản phẩm (nằm trong thẻ có class .ooOxS) 
            price = product.find_element(By.CSS_SELECTOR, ".ooOxS").text 

            # Lấy link ảnh (nằm trong thẻ <img>) 
            img = product.find_element(By.CSS_SELECTOR, "img").get_attribute("src") 

            # Lấy link chi tiết sản phẩm (nằm trong thẻ <a>) 
            link = product.find_element(By.TAG_NAME, "a").get_attribute("href") 

            # 11. Thêm vào danh sách dữ liệu 
            data.append({
                "title": title,
                "price": price,
                "img": img,
                "link": link
            })

        except:
            # Nếu bị lỗi (VD: thiếu ảnh, giá, hoặc HTML thay đổi) thì bỏ qua sản phẩm đó 
            continue 


    # Đóng trình duyệt sau khi lấy xong dữ liệu
    driver.quit() 

    # 12. Trả kết quả về Flask 
    # Hàm này trả về một mảng chứa 10 sản phẩm. 
    return data 


# 13. Tạo route cho trang web 
# Định nghĩa route "/" (trang chủ) cho Flask 
@app.route("/") 
# Khi người dùng truy cập trang chủ Flask chạy hàm home() 
def home(): 
    products = get_lazada_data()  # Gọi hàm lấy dữ liệu từ Lazada 

    # Trả dữ liệu cho file index.html và hiển thị ra web 
    # Gửi dữ liệu products sang HTML, HTML sẽ được phép dùng biến products 
    return render_template("index.html", products=products) 


# 14. Chạy web server 
# Chạy Flask app nếu file được chạy trực tiếp 
if __name__ == "__main__": 
    app.run(debug=True)  # debug=True giúp tự động reload khi code thay đổi
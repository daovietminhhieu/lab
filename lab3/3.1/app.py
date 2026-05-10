from flask import Flask, render_template, request, redirect, url_for 
from flask_sqlalchemy import SQLAlchemy 
import config  # Import file config.py 
 
app = Flask(__name__) 
app.config["SQLALCHEMY_BINDS"] = { 
    "default": config.SQL_SERVER_CONN,  #  Thêm dòng này để tránh lỗi 
    "mysql": config.MYSQL_CONN 
}
db = SQLAlchemy(app) 
 
# Mô hình dữ liệu SQL Server 
class HoSoNhanVienSQL(db.Model): 
    __tablename__ = "HoSoNhanVien" 
    __bind_key__ = "default"  # Bắt buộc để tránh lỗi UnboundExecutionError 
 
    MaNV = db.Column(db.Integer, primary_key=True, autoincrement=True) 
    HoTen = db.Column(db.String(100), nullable=False) 
    NgaySinh = db.Column(db.Date) 
    GioiTinh = db.Column(db.String(10)) 
    DiaChi = db.Column(db.String(255)) 
    SoDienThoai = db.Column(db.String(15)) 
    Email = db.Column(db.String(100)) 
    NgayVaoLam = db.Column(db.Date) 
     
 
# Mô hình dữ liệu MySQL 
class HoSoNhanVienMySQL(db.Model): 
    __tablename__ = "HoSoNhanVien" 
    __bind_key__ = "mysql" 
 
    MaNV = db.Column(db.Integer, primary_key=True, autoincrement=True) 
    HoTen = db.Column(db.String(100), nullable=False) 
    NgaySinh = db.Column(db.Date) 
    GioiTinh = db.Column(db.String(10)) 
    SoDienThoai = db.Column(db.String(15)) 
    Email = db.Column(db.String(100)) 
    NgayVaoLam = db.Column(db.Date) 
    PhongBan = db.Column(db.String(100)) 
    ChucVu = db.Column(db.String(100)) 
     
 
 
class LuongNhanVien(db.Model): 
    __tablename__ = "LuongNhanVien" 
    __bind_key__ = "mysql" 
 
    MaLuong = db.Column(db.Integer, primary_key=True, autoincrement=True) 
    MaNV = db.Column(db.Integer, db.ForeignKey("HoSoNhanVien.MaNV")) 
    ThangNam = db.Column(db.Date) 
    LuongCoBan = db.Column(db.Float) 
    PhuCap = db.Column(db.Float) 
    Thuong = db.Column(db.Float) 
    KhauTru = db.Column(db.Float) 
    LuongThucNhan = db.Column(db.Float) 
 
# Trang chủ 
@app.route("/") 
def index(): 
    return render_template("index.html") 
 
# Trang thêm nhân viên 
@app.route("/them-nhan-vien", methods=["GET", "POST"]) 
def them_nhan_vien(): 
    if request.method == "POST": 
        ho_ten = request.form["ho_ten"] 
        ngay_sinh = request.form["ngay_sinh"] 
        gioi_tinh = request.form["gioi_tinh"] 
        dia_chi = request.form["dia_chi"] 
        so_dien_thoai = request.form["so_dien_thoai"] 
        email = request.form["email"] 
        ngay_vao_lam = request.form["ngay_vao_lam"] 
        phong_ban = request.form["phong_ban"] 
        chuc_vu = request.form["chuc_vu"] 
 
        # Thêm vào SQL Server 
        nhan_vien_sql = HoSoNhanVienSQL( 
            HoTen=ho_ten, 
            NgaySinh=ngay_sinh, 
            GioiTinh=gioi_tinh, 
            DiaChi=dia_chi, 
            SoDienThoai=so_dien_thoai, 
            Email=email, 
            NgayVaoLam=ngay_vao_lam, 
        ) 
        db.session.add(nhan_vien_sql) 
        db.session.commit() 
 
        # Thêm vào MySQL 
        nhan_vien_mysql = HoSoNhanVienMySQL( 
            MaNV=nhan_vien_sql.MaNV,  # Lấy mã nhân viên từ SQL Server 
            HoTen=ho_ten, 
            NgaySinh=ngay_sinh, 
            GioiTinh=gioi_tinh, 
            SoDienThoai=so_dien_thoai, 
            Email=email, 
            NgayVaoLam=ngay_vao_lam, 
            PhongBan=phong_ban, 
            ChucVu=chuc_vu, 
 
        ) 
        db.session.add(nhan_vien_mysql) 
        db.session.commit() 
 
        return redirect(url_for("index")) 
 
    return render_template("them_nhan_vien.html") 
 
# Trang in bảng lương 
@app.route("/in-bang-luong") 
def in_bang_luong(): 
    # Lấy danh sách nhân viên từ SQL Server 
    nhan_viens = HoSoNhanVienSQL.query.all() 
    print("Danh sách nhân viên:", nhan_viens)  # Debug 
 
    # Lấy bảng lương từ MySQL 
    luong_nhan_vien = LuongNhanVien.query.all() 
    print("Danh sách lương:", luong_nhan_vien)  # Debug 
 
    # Ghép dữ liệu bằng Python thay vì JOIN SQLAlchemy 
    data = [] 
    for nv in nhan_viens: 
        luong = next((l for l in luong_nhan_vien if l.MaNV == nv.MaNV), None) 
        if luong: 
            data.append((nv, luong)) 
    print("Dữ liệu sau khi ghép:", data)  # Debug xem có dữ liệu không 
     
    return render_template("in_bang_luong.html", nhan_viens=data) 
 
if __name__ == "__main__": 
    app.run(debug=True)


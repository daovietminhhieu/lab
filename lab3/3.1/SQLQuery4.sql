USE [HUMAN_BAITAP]
GO

CREATE TABLE [dbo].[HoSoNhanVien](
    [MANV] [int] IDENTITY(1,1) NOT NULL,
    [HOTEN] [nvarchar](100) NULL,
    [NGAYSINH] [date] NULL,
    [GIOITINH] [nvarchar](10) NULL,
    [DIACHI] [nvarchar](255) NULL,
    [SODIENTHOAI] [nvarchar](15) NULL,
    [EMAIL] [nvarchar](100) NULL,
    [NGAYVAOLAM] [date] NULL,
    PRIMARY KEY CLUSTERED ([MANV] ASC)
)
GO

INSERT INTO HoSoNhanVien (HoTen, NgaySinh, GioiTinh, DiaChi, SoDienThoai, Email, 
NgayVaoLam) 
VALUES  
(N'Nguyễn Văn A', '1990-05-10', N'Nam', N'Hà Nội', '0123456789', 'a@company.com', 
'2020-01-10'), 
(N'Trần Thị B', '1992-07-15', N'Nữ', N'Hồ Chí Minh', '0987654321', 
'b@company.com', '2019-06-15'), 
(N'Phạm Văn C', '1985-09-20', N'Nam', N'Đà Nẵng', '0369857412', 'c@company.com', 
'2018-11-20'), 
(N'Lê Thị D', '1993-12-25', N'Nữ', N'Hải Phòng', '0356987412', 'd@company.com', 
'2021-02-10'), 
(N'Hoàng Văn E', '1988-03-05', N'Nam', N'Cần Thơ', '0345689754', 'e@company.com', 
'2017-08-15'), 
(N'Đỗ Thị F', '1995-11-18', N'Nữ', N'Bình Dương', '0336987451', 'f@company.com', 
'2022-05-01'), 
(N'Bùi Văn G', '1987-06-30', N'Nam', N'Quảng Ninh', '0325879641', 
'g@company.com', '2016-09-20'), 
(N'Nguyễn Thị H', '1991-02-14', N'Nữ', N'Nghệ An', '0314789652', 'h@company.com', 
'2019-04-30'), 
(N'Trần Văn I', '1989-08-08', N'Nam', N'Hà Tĩnh', '0305698745', 'i@company.com', 
'2015-07-10'), 
(N'Lê Văn J', '1994-04-22', N'Nam', N'Bắc Ninh', '0295874136', 'j@company.com', 
'2020-12-25');
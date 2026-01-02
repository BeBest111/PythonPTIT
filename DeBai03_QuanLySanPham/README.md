# ĐỀ BÀI 3: QUẢN LÝ SẢN PHẨM

## MỤC TIÊU
Xây dựng chương trình quản lý sản phẩm với các chức năng CRUD, tính tổng giá trị kho và phân loại sản phẩm.

## THÔNG TIN SẢN PHẨM
- Mã sản phẩm
- Tên sản phẩm
- Loại sản phẩm (Điện tử, Thời trang, Thực phẩm)
- Giá nhập
- Giá bán
- Số lượng tồn kho
- Lợi nhuận đơn vị (tính tự động = Giá bán - Giá nhập)
- Tổng giá trị (tính tự động = Giá nhập × Số lượng)
- Trạng thái kho (tính tự động)

## CÔNG THỨC
- Lợi nhuận đơn vị = Giá bán - Giá nhập
- Tổng giá trị = Giá nhập × Số lượng
- Trạng thái kho:
  + Số lượng >= 100: Dồi dào
  + 50 <= Số lượng < 100: Bình thường
  + Số lượng < 50: Cần nhập thêm

## CHỨC NĂNG
1. Thêm sản phẩm mới
2. Hiển thị danh sách sản phẩm
3. Tìm kiếm sản phẩm
4. Cập nhật thông tin sản phẩm
5. Xóa sản phẩm
6. Sắp xếp danh sách (theo tổng giá trị giảm dần)
7. Thống kê theo loại sản phẩm
8. Lưu/Đọc file
9. Thoát

## CẤU TRÚC FILE
File: sanpham.txt
Format: MaSP|TenSP|LoaiSP|GiaNhap|GiaBan|SoLuong|LoiNhuan|TongGiaTri|TrangThai

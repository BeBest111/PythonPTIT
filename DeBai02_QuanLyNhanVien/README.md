# ĐỀ BÀI 2: QUẢN LÝ NHÂN VIÊN

## MỤC TIÊU
Xây dựng chương trình quản lý nhân viên với các chức năng CRUD, tính lương và phân loại nhân viên.

## YÊU CẦU KỸ THUẬT
- Sử dụng class, vòng lặp, hàm, điều kiện, xử lý chuỗi
- Đọc/ghi dữ liệu từ file text
- Thiết kế menu console

## THÔNG TIN NHÂN VIÊN
- Mã nhân viên
- Họ tên
- Giới tính
- Ngày sinh
- Chức vụ (Nhân viên, Trưởng phòng, Giám đốc)
- Lương cơ bản
- Hệ số lương
- Phụ cấp
- Tổng lương (tính tự động)
- Phân loại (tính tự động)

## CÔNG THỨC
- Tổng lương = Lương cơ bản × Hệ số lương + Phụ cấp
- Phân loại theo tổng lương:
  + >= 20,000,000: Cao
  + >= 10,000,000: Trung bình
  + < 10,000,000: Thấp

## CHỨC NĂNG
1. Thêm nhân viên mới
2. Hiển thị danh sách nhân viên
3. Tìm kiếm nhân viên
4. Cập nhật thông tin nhân viên
5. Xóa nhân viên
6. Sắp xếp danh sách (theo tổng lương giảm dần)
7. Thống kê theo chức vụ
8. Lưu danh sách ra file / Đọc từ file
9. Thoát chương trình

## CẤU TRÚC FILE
File: nhanvien.txt
Format: MaNV|HoTen|GioiTinh|NgaySinh|ChucVu|LuongCB|HeSo|PhuCap|TongLuong|PhanLoai

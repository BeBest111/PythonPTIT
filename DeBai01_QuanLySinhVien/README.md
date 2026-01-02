# ĐỀ BÀI 1: QUẢN LÝ SINH VIÊN

## MỤC TIÊU
Xây dựng chương trình quản lý sinh viên với các chức năng CRUD cơ bản, tính điểm trung bình và xếp loại học lực.

## YÊU CẦU KỸ THUẬT
- Sử dụng class, vòng lặp, hàm, điều kiện, xử lý chuỗi
- Đọc/ghi dữ liệu từ file text
- Thiết kế menu console

## THÔNG TIN SINH VIÊN
- Mã sinh viên
- Họ tên
- Giới tính
- Ngày sinh
- Điểm Toán
- Điểm Lý
- Điểm Hóa
- Điểm Trung bình (tính tự động)
- Xếp loại học lực (tính tự động)

## CÔNG THỨC
- Điểm trung bình: DTB = (Toán + Lý + Hóa) / 3
- Xếp loại:
  + DTB >= 8.0: Giỏi
  + 6.5 <= DTB < 8.0: Khá
  + 5.0 <= DTB < 6.5: Trung bình
  + DTB < 5.0: Yếu

## CHỨC NĂNG
1. Thêm sinh viên mới
2. Hiển thị danh sách sinh viên
3. Tìm kiếm sinh viên
4. Cập nhật thông tin sinh viên
5. Xóa sinh viên
6. Sắp xếp danh sách (theo điểm trung bình giảm dần)
7. Thống kê xếp loại
8. Lưu danh sách ra file / Đọc từ file
9. Thoát chương trình

## CẤU TRÚC FILE
File: sinhvien.txt
Format: MaSV|HoTen|GioiTinh|NgaySinh|DiemToan|DiemLy|DiemHoa|DiemTB|XepLoai

Ví dụ:
SV001|Nguyen Van A|Nam|01/01/2005|8.5|7.0|9.0|8.17|Gioi

from quanlysinhvien import QuanLySinhVien

def hien_thi_menu():
    """Hiển thị menu chương trình"""
    print("\n" + "=" * 60)
    print("         CHƯƠNG TRÌNH QUẢN LÝ SINH VIÊN")
    print("=" * 60)
    print("1. Thêm sinh viên mới")
    print("2. Hiển thị danh sách sinh viên")
    print("3. Tìm kiếm sinh viên")
    print("4. Cập nhật thông tin sinh viên")
    print("5. Xóa sinh viên")
    print("6. Sắp xếp danh sách (theo điểm trung bình giảm dần)")
    print("7. Thống kê xếp loại")
    print("8. Lưu danh sách ra file")
    print("9. Đọc danh sách từ file")
    print("0. Thoát")
    print("=" * 60)

def main():
    """Hàm chính của chương trình"""
    ql_sv = QuanLySinhVien()
    
    # Tự động đọc file nếu có
    ql_sv.doc_file()
    
    while True:
        hien_thi_menu()
        
        try:
            lua_chon = input("\nChọn chức năng: ").strip()
            
            if lua_chon == '1':
                ql_sv.them_sinh_vien()
            
            elif lua_chon == '2':
                ql_sv.hien_thi_danh_sach()
            
            elif lua_chon == '3':
                ql_sv.tim_kiem_sinh_vien()
            
            elif lua_chon == '4':
                ql_sv.cap_nhat_thong_tin()
            
            elif lua_chon == '5':
                ql_sv.xoa_sinh_vien()
            
            elif lua_chon == '6':
                ql_sv.sap_xep_danh_sach()
            
            elif lua_chon == '7':
                ql_sv.thong_ke()
            
            elif lua_chon == '8':
                ql_sv.luu_file()
            
            elif lua_chon == '9':
                ql_sv.doc_file()
            
            elif lua_chon == '0':
                # Hỏi có muốn lưu trước khi thoát không
                luu = input("\nBạn có muốn lưu dữ liệu trước khi thoát? (y/n): ").strip().lower()
                if luu == 'y':
                    ql_sv.luu_file()
                print("\nCảm ơn bạn đã sử dụng chương trình!")
                print("Tạm biệt!")
                break
            
            else:
                print("\nLựa chọn không hợp lệ! Vui lòng chọn lại.")
        
        except Exception as e:
            print(f"\nĐã xảy ra lỗi: {e}")
            print("Vui lòng thử lại!")

if __name__ == "__main__":
    main()

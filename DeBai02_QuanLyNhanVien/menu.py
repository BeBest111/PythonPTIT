from quanlynhanvien import QuanLyNhanVien

def hien_thi_menu():
    """Hiển thị menu"""
    print("\n" + "=" * 60)
    print("         CHƯƠNG TRÌNH QUẢN LÝ NHÂN VIÊN")
    print("=" * 60)
    print("1. Thêm nhân viên mới")
    print("2. Hiển thị danh sách nhân viên")
    print("3. Tìm kiếm nhân viên")
    print("4. Cập nhật thông tin nhân viên")
    print("5. Xóa nhân viên")
    print("6. Sắp xếp danh sách (theo tổng lương giảm dần)")
    print("7. Thống kê theo chức vụ")
    print("8. Lưu danh sách ra file")
    print("9. Đọc danh sách từ file")
    print("0. Thoát")
    print("=" * 60)

def main():
    """Hàm chính"""
    ql_nv = QuanLyNhanVien()
    ql_nv.doc_file()
    
    while True:
        hien_thi_menu()
        
        try:
            lua_chon = input("\nChọn chức năng: ").strip()
            
            if lua_chon == '1':
                ql_nv.them_nhan_vien()
            elif lua_chon == '2':
                ql_nv.hien_thi_danh_sach()
            elif lua_chon == '3':
                ql_nv.tim_kiem_nhan_vien()
            elif lua_chon == '4':
                ql_nv.cap_nhat_thong_tin()
            elif lua_chon == '5':
                ql_nv.xoa_nhan_vien()
            elif lua_chon == '6':
                ql_nv.sap_xep_danh_sach()
            elif lua_chon == '7':
                ql_nv.thong_ke()
            elif lua_chon == '8':
                ql_nv.luu_file()
            elif lua_chon == '9':
                ql_nv.doc_file()
            elif lua_chon == '0':
                luu = input("\nLưu dữ liệu trước khi thoát? (y/n): ").strip().lower()
                if luu == 'y':
                    ql_nv.luu_file()
                print("\nCảm ơn bạn đã sử dụng chương trình!")
                break
            else:
                print("\nLựa chọn không hợp lệ!")
        
        except Exception as e:
            print(f"\nLỗi: {e}")

if __name__ == "__main__":
    main()

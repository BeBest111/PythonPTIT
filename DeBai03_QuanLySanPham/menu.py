from quanlysanpham import QuanLySanPham

def hien_thi_menu():
    print("\n" + "=" * 60)
    print("         CHƯƠNG TRÌNH QUẢN LÝ SẢN PHẨM")
    print("=" * 60)
    print("1. Thêm sản phẩm mới")
    print("2. Hiển thị danh sách")
    print("3. Tìm kiếm sản phẩm")
    print("4. Cập nhật thông tin")
    print("5. Xóa sản phẩm")
    print("6. Sắp xếp (theo tổng giá trị)")
    print("7. Thống kê theo loại")
    print("8. Lưu file")
    print("9. Đọc file")
    print("0. Thoát")
    print("=" * 60)

def main():
    ql = QuanLySanPham()
    ql.doc_file()
    
    while True:
        hien_thi_menu()
        lua_chon = input("\nChọn: ").strip()
        
        if lua_chon == '1':
            ql.them_san_pham()
        elif lua_chon == '2':
            ql.hien_thi_danh_sach()
        elif lua_chon == '3':
            ql.tim_kiem_san_pham()
        elif lua_chon == '4':
            ql.cap_nhat_thong_tin()
        elif lua_chon == '5':
            ql.xoa_san_pham()
        elif lua_chon == '6':
            ql.sap_xep_danh_sach()
        elif lua_chon == '7':
            ql.thong_ke()
        elif lua_chon == '8':
            ql.luu_file()
        elif lua_chon == '9':
            ql.doc_file()
        elif lua_chon == '0':
            if input("Lưu trước khi thoát? (y/n): ").lower() == 'y':
                ql.luu_file()
            print("Tạm biệt!")
            break

if __name__ == "__main__":
    main()

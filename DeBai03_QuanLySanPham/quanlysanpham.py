from sanpham import SanPham
import os

class QuanLySanPham:
    def __init__(self):
        self.danh_sach = []
        self.file_name = "sanpham.txt"
    
    def them_san_pham(self):
        print("\n=== THÊM SẢN PHẨM MỚI ===")
        ma_sp = input("Mã SP: ").strip()
        ten_sp = input("Tên SP: ").strip()
        print("Loại: 1.Điện tử  2.Thời trang  3.Thực phẩm")
        loai = {"1": "Điện tử", "2": "Thời trang", "3": "Thực phẩm"}
        loai_sp = loai.get(input("Chọn (1-3): ").strip(), "Điện tử")
        gia_nhap = float(input("Giá nhập: "))
        gia_ban = float(input("Giá bán: "))
        so_luong = int(input("Số lượng: "))
        
        sp = SanPham(ma_sp, ten_sp, loai_sp, gia_nhap, gia_ban, so_luong)
        self.danh_sach.append(sp)
        print("\nThêm thành công!")
    
    def hien_thi_danh_sach(self):
        if not self.danh_sach:
            print("\nDanh sách trống!")
            return
        print("\n=== DANH SÁCH SẢN PHẨM ===")
        print(f"{'Mã SP':<10} {'Tên SP':<25} {'Loại':<15} {'Giá nhập':<12} {'Giá bán':<12} {'SL':<6} {'Lợi nhuận':<12} {'Tổng GT':<15} {'Trạng thái':<15}")
        print("=" * 130)
        for sp in self.danh_sach:
            print(f"{sp.ma_sp:<10} {sp.ten_sp:<25} {sp.loai_sp:<15} {sp.gia_nhap:<12,.0f} {sp.gia_ban:<12,.0f} {sp.so_luong:<6} {sp.loi_nhuan:<12,.0f} {sp.tong_gia_tri:<15,.0f} {sp.trang_thai:<15}")
    
    def tim_san_pham(self, ma_sp):
        for sp in self.danh_sach:
            if sp.ma_sp.lower() == ma_sp.lower():
                return sp
        return None
    
    def tim_kiem_san_pham(self):
        print("\n=== TÌM KIẾM SẢN PHẨM ===")
        tu_khoa = input("Nhập mã hoặc tên: ").strip().lower()
        ket_qua = [sp for sp in self.danh_sach if tu_khoa in sp.ma_sp.lower() or tu_khoa in sp.ten_sp.lower()]
        if ket_qua:
            for sp in ket_qua:
                sp.hien_thi()
        else:
            print("Không tìm thấy!")
    
    def cap_nhat_thong_tin(self):
        ma_sp = input("\nNhập mã SP cần cập nhật: ").strip()
        sp = self.tim_san_pham(ma_sp)
        if not sp:
            print("Không tìm thấy!")
            return
        
        try:
            gia_nhap = input(f"Giá nhập [{sp.gia_nhap:,.0f}]: ").strip()
            if gia_nhap:
                sp.gia_nhap = float(gia_nhap)
            
            gia_ban = input(f"Giá bán [{sp.gia_ban:,.0f}]: ").strip()
            if gia_ban:
                sp.gia_ban = float(gia_ban)
            
            so_luong = input(f"Số lượng [{sp.so_luong}]: ").strip()
            if so_luong:
                sp.so_luong = int(so_luong)
            
            sp.cap_nhat()
            print("\nCập nhật thành công!")
        except:
            print("Dữ liệu không hợp lệ!")
    
    def xoa_san_pham(self):
        ma_sp = input("\nNhập mã SP cần xóa: ").strip()
        sp = self.tim_san_pham(ma_sp)
        if sp and input("Xác nhận xóa? (y/n): ").lower() == 'y':
            self.danh_sach.remove(sp)
            print("Đã xóa!")
    
    def sap_xep_danh_sach(self):
        self.danh_sach.sort(key=lambda sp: sp.tong_gia_tri, reverse=True)
        print("\nĐã sắp xếp!")
        self.hien_thi_danh_sach()
    
    def thong_ke(self):
        if not self.danh_sach:
            print("\nDanh sách trống!")
            return
        
        thong_ke = {}
        for sp in self.danh_sach:
            thong_ke[sp.loai_sp] = thong_ke.get(sp.loai_sp, 0) + 1
        
        print("\n=== THỐNG KÊ THEO LOẠI ===")
        for loai, sl in thong_ke.items():
            print(f"{loai}: {sl} sản phẩm")
    
    def luu_file(self):
        try:
            with open(self.file_name, 'w', encoding='utf-8') as f:
                for sp in self.danh_sach:
                    f.write(sp.to_string() + '\n')
            print(f"\nĐã lưu {len(self.danh_sach)} sản phẩm!")
        except Exception as e:
            print(f"Lỗi: {e}")
    
    def doc_file(self):
        if not os.path.exists(self.file_name):
            return
        try:
            self.danh_sach.clear()
            with open(self.file_name, 'r', encoding='utf-8') as f:
                for line in f:
                    sp = SanPham.from_string(line)
                    if sp:
                        self.danh_sach.append(sp)
            print(f"\nĐã đọc {len(self.danh_sach)} sản phẩm!")
        except Exception as e:
            print(f"Lỗi: {e}")

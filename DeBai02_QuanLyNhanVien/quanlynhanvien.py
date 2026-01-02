from nhanvien import NhanVien
import os

class QuanLyNhanVien:
    """Lớp quản lý danh sách nhân viên"""
    
    def __init__(self):
        self.danh_sach_nv = []
        self.file_name = "nhanvien.txt"
    
    def them_nhan_vien(self):
        """Thêm nhân viên mới"""
        print("\n=== THÊM NHÂN VIÊN MỚI ===")
        
        while True:
            ma_nv = input("Nhập mã nhân viên: ").strip()
            if not ma_nv:
                print("Mã nhân viên không được để trống!")
                continue
            if self.tim_nhan_vien_theo_ma(ma_nv):
                print("Mã nhân viên đã tồn tại!")
                continue
            break
        
        ho_ten = input("Nhập họ tên: ").strip()
        gioi_tinh = input("Nhập giới tính (Nam/Nữ): ").strip()
        ngay_sinh = input("Nhập ngày sinh (dd/mm/yyyy): ").strip()
        
        print("Chức vụ: 1.Nhân viên  2.Trưởng phòng  3.Giám đốc")
        chuc_vu_chon = input("Chọn chức vụ (1-3): ").strip()
        chuc_vu_map = {"1": "Nhân viên", "2": "Trưởng phòng", "3": "Giám đốc"}
        chuc_vu = chuc_vu_map.get(chuc_vu_chon, "Nhân viên")
        
        while True:
            try:
                luong_cb = float(input("Nhập lương cơ bản: "))
                he_so = float(input("Nhập hệ số lương: "))
                phu_cap = float(input("Nhập phụ cấp: "))
                break
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")
        
        nv = NhanVien(ma_nv, ho_ten, gioi_tinh, ngay_sinh, chuc_vu, luong_cb, he_so, phu_cap)
        self.danh_sach_nv.append(nv)
        print(f"\nĐã thêm nhân viên {ho_ten} thành công!")
    
    def hien_thi_danh_sach(self):
        """Hiển thị danh sách nhân viên"""
        if not self.danh_sach_nv:
            print("\nDanh sách nhân viên trống!")
            return
        
        print("\n=== DANH SÁCH NHÂN VIÊN ===")
        print(f"{'Mã NV':<10} {'Họ tên':<25} {'Chức vụ':<15} {'Lương CB':<12} {'Hệ số':<8} {'Phụ cấp':<12} {'Tổng lương':<15} {'Phân loại':<12}")
        print("=" * 120)
        
        for nv in self.danh_sach_nv:
            print(f"{nv.ma_nv:<10} {nv.ho_ten:<25} {nv.chuc_vu:<15} {nv.luong_cb:<12,.0f} {nv.he_so:<8.2f} {nv.phu_cap:<12,.0f} {nv.tong_luong:<15,.0f} {nv.phan_loai:<12}")
    
    def tim_nhan_vien_theo_ma(self, ma_nv):
        """Tìm nhân viên theo mã"""
        for nv in self.danh_sach_nv:
            if nv.ma_nv.lower() == ma_nv.lower():
                return nv
        return None
    
    def tim_kiem_nhan_vien(self):
        """Tìm kiếm nhân viên"""
        print("\n=== TÌM KIẾM NHÂN VIÊN ===")
        tu_khoa = input("Nhập mã hoặc tên cần tìm: ").strip().lower()
        
        ket_qua = [nv for nv in self.danh_sach_nv 
                   if tu_khoa in nv.ma_nv.lower() or tu_khoa in nv.ho_ten.lower()]
        
        if not ket_qua:
            print("Không tìm thấy nhân viên nào!")
            return
        
        print(f"\nTìm thấy {len(ket_qua)} nhân viên:")
        for nv in ket_qua:
            nv.hien_thi()
    
    def cap_nhat_thong_tin(self):
        """Cập nhật thông tin nhân viên"""
        print("\n=== CẬP NHẬT THÔNG TIN ===")
        ma_nv = input("Nhập mã nhân viên cần cập nhật: ").strip()
        
        nv = self.tim_nhan_vien_theo_ma(ma_nv)
        if not nv:
            print("Không tìm thấy nhân viên!")
            return
        
        print("\nThông tin hiện tại:")
        nv.hien_thi()
        
        print("\nNhập thông tin mới (Enter để giữ nguyên):")
        
        ho_ten = input(f"Họ tên [{nv.ho_ten}]: ").strip()
        if ho_ten:
            nv.ho_ten = ho_ten
        
        try:
            luong_cb = input(f"Lương CB [{nv.luong_cb:,.0f}]: ").strip()
            if luong_cb:
                nv.luong_cb = float(luong_cb)
            
            he_so = input(f"Hệ số [{nv.he_so}]: ").strip()
            if he_so:
                nv.he_so = float(he_so)
            
            phu_cap = input(f"Phụ cấp [{nv.phu_cap:,.0f}]: ").strip()
            if phu_cap:
                nv.phu_cap = float(phu_cap)
            
            nv.cap_nhat_luong()
            print("\nCập nhật thành công!")
        except ValueError:
            print("Dữ liệu không hợp lệ!")
    
    def xoa_nhan_vien(self):
        """Xóa nhân viên"""
        print("\n=== XÓA NHÂN VIÊN ===")
        ma_nv = input("Nhập mã nhân viên cần xóa: ").strip()
        
        nv = self.tim_nhan_vien_theo_ma(ma_nv)
        if not nv:
            print("Không tìm thấy nhân viên!")
            return
        
        nv.hien_thi()
        xac_nhan = input("Bạn có chắc chắn muốn xóa? (y/n): ").strip().lower()
        
        if xac_nhan == 'y':
            self.danh_sach_nv.remove(nv)
            print("Đã xóa thành công!")
    
    def sap_xep_danh_sach(self):
        """Sắp xếp theo tổng lương giảm dần"""
        if not self.danh_sach_nv:
            print("\nDanh sách trống!")
            return
        
        self.danh_sach_nv.sort(key=lambda nv: nv.tong_luong, reverse=True)
        print("\nĐã sắp xếp theo tổng lương giảm dần!")
        self.hien_thi_danh_sach()
    
    def thong_ke(self):
        """Thống kê theo chức vụ"""
        if not self.danh_sach_nv:
            print("\nDanh sách trống!")
            return
        
        print("\n=== THỐNG KÊ THEO CHỨC VỤ ===")
        
        thong_ke = {}
        for nv in self.danh_sach_nv:
            if nv.chuc_vu not in thong_ke:
                thong_ke[nv.chuc_vu] = 0
            thong_ke[nv.chuc_vu] += 1
        
        tong_nv = len(self.danh_sach_nv)
        print(f"Tổng số nhân viên: {tong_nv}")
        print("-" * 40)
        for chuc_vu, so_luong in thong_ke.items():
            ty_le = (so_luong / tong_nv * 100) if tong_nv > 0 else 0
            print(f"{chuc_vu:<15}: {so_luong:>3} nhân viên ({ty_le:.1f}%)")
    
    def luu_file(self):
        """Lưu danh sách ra file"""
        try:
            with open(self.file_name, 'w', encoding='utf-8') as f:
                for nv in self.danh_sach_nv:
                    f.write(nv.to_string() + '\n')
            print(f"\nĐã lưu {len(self.danh_sach_nv)} nhân viên vào file!")
        except Exception as e:
            print(f"Lỗi: {e}")
    
    def doc_file(self):
        """Đọc danh sách từ file"""
        if not os.path.exists(self.file_name):
            print(f"\nFile {self.file_name} chưa tồn tại!")
            return
        
        try:
            self.danh_sach_nv.clear()
            with open(self.file_name, 'r', encoding='utf-8') as f:
                for line in f:
                    nv = NhanVien.from_string(line)
                    if nv:
                        self.danh_sach_nv.append(nv)
            print(f"\nĐã đọc {len(self.danh_sach_nv)} nhân viên từ file!")
        except Exception as e:
            print(f"Lỗi: {e}")

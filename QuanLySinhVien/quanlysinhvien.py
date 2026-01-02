from sinhvien import SinhVien
import os

class QuanLySinhVien:
    """Lớp quản lý danh sách sinh viên"""
    
    def __init__(self):
        self.danh_sach_sv = []
        self.file_name = "sinhvien.txt"
    
    def them_sinh_vien(self):
        """Thêm sinh viên mới vào danh sách"""
        print("\n=== THÊM SINH VIÊN MỚI ===")
        
        # Kiểm tra mã sinh viên đã tồn tại chưa
        while True:
            ma_sv = input("Nhập mã sinh viên: ").strip()
            if not ma_sv:
                print("Mã sinh viên không được để trống!")
                continue
            if self.tim_sinh_vien_theo_ma(ma_sv):
                print("Mã sinh viên đã tồn tại! Vui lòng nhập mã khác.")
                continue
            break
        
        ho_ten = input("Nhập họ tên: ").strip()
        gioi_tinh = input("Nhập giới tính (Nam/Nữ): ").strip()
        ngay_sinh = input("Nhập ngày sinh (dd/mm/yyyy): ").strip()
        
        while True:
            try:
                diem_toan = float(input("Nhập điểm Toán (0-10): "))
                diem_ly = float(input("Nhập điểm Lý (0-10): "))
                diem_hoa = float(input("Nhập điểm Hóa (0-10): "))
                
                if all(0 <= d <= 10 for d in [diem_toan, diem_ly, diem_hoa]):
                    break
                else:
                    print("Điểm phải trong khoảng 0-10!")
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")
        
        sv = SinhVien(ma_sv, ho_ten, gioi_tinh, ngay_sinh, diem_toan, diem_ly, diem_hoa)
        self.danh_sach_sv.append(sv)
        print(f"\nĐã thêm sinh viên {ho_ten} thành công!")
    
    def hien_thi_danh_sach(self):
        """Hiển thị toàn bộ danh sách sinh viên"""
        if not self.danh_sach_sv:
            print("\nDanh sách sinh viên trống!")
            return
        
        print("\n=== DANH SÁCH SINH VIÊN ===")
        print(f"{'Mã SV':<10} {'Họ tên':<25} {'Giới tính':<10} {'Ngày sinh':<12} {'Toán':<6} {'Lý':<6} {'Hóa':<6} {'ĐTB':<6} {'Xếp loại':<12}")
        print("=" * 110)
        
        for sv in self.danh_sach_sv:
            print(f"{sv.ma_sv:<10} {sv.ho_ten:<25} {sv.gioi_tinh:<10} {sv.ngay_sinh:<12} "
                  f"{sv.diem_toan:<6.1f} {sv.diem_ly:<6.1f} {sv.diem_hoa:<6.1f} "
                  f"{sv.diem_trung_binh:<6.2f} {sv.xep_loai:<12}")
    
    def tim_sinh_vien_theo_ma(self, ma_sv):
        """Tìm sinh viên theo mã"""
        for sv in self.danh_sach_sv:
            if sv.ma_sv.lower() == ma_sv.lower():
                return sv
        return None
    
    def tim_kiem_sinh_vien(self):
        """Tìm kiếm sinh viên theo tên hoặc mã"""
        print("\n=== TÌM KIẾM SINH VIÊN ===")
        tu_khoa = input("Nhập mã sinh viên hoặc tên cần tìm: ").strip().lower()
        
        ket_qua = [sv for sv in self.danh_sach_sv 
                   if tu_khoa in sv.ma_sv.lower() or tu_khoa in sv.ho_ten.lower()]
        
        if not ket_qua:
            print("Không tìm thấy sinh viên nào!")
            return
        
        print(f"\nTìm thấy {len(ket_qua)} sinh viên:")
        for sv in ket_qua:
            sv.hien_thi()
    
    def cap_nhat_thong_tin(self):
        """Cập nhật thông tin sinh viên"""
        print("\n=== CẬP NHẬT THÔNG TIN SINH VIÊN ===")
        ma_sv = input("Nhập mã sinh viên cần cập nhật: ").strip()
        
        sv = self.tim_sinh_vien_theo_ma(ma_sv)
        if not sv:
            print("Không tìm thấy sinh viên!")
            return
        
        print("\nThông tin hiện tại:")
        sv.hien_thi()
        
        print("\nNhập thông tin mới (Enter để giữ nguyên):")
        
        ho_ten = input(f"Họ tên [{sv.ho_ten}]: ").strip()
        if ho_ten:
            sv.ho_ten = ho_ten
        
        gioi_tinh = input(f"Giới tính [{sv.gioi_tinh}]: ").strip()
        if gioi_tinh:
            sv.gioi_tinh = gioi_tinh
        
        ngay_sinh = input(f"Ngày sinh [{sv.ngay_sinh}]: ").strip()
        if ngay_sinh:
            sv.ngay_sinh = ngay_sinh
        
        try:
            diem_toan = input(f"Điểm Toán [{sv.diem_toan}]: ").strip()
            if diem_toan:
                sv.diem_toan = float(diem_toan)
            
            diem_ly = input(f"Điểm Lý [{sv.diem_ly}]: ").strip()
            if diem_ly:
                sv.diem_ly = float(diem_ly)
            
            diem_hoa = input(f"Điểm Hóa [{sv.diem_hoa}]: ").strip()
            if diem_hoa:
                sv.diem_hoa = float(diem_hoa)
            
            sv.cap_nhat_diem()
            print("\nCập nhật thông tin thành công!")
        except ValueError:
            print("Điểm không hợp lệ! Giữ nguyên thông tin cũ.")
    
    def xoa_sinh_vien(self):
        """Xóa sinh viên khỏi danh sách"""
        print("\n=== XÓA SINH VIÊN ===")
        ma_sv = input("Nhập mã sinh viên cần xóa: ").strip()
        
        sv = self.tim_sinh_vien_theo_ma(ma_sv)
        if not sv:
            print("Không tìm thấy sinh viên!")
            return
        
        sv.hien_thi()
        xac_nhan = input("Bạn có chắc chắn muốn xóa? (y/n): ").strip().lower()
        
        if xac_nhan == 'y':
            self.danh_sach_sv.remove(sv)
            print("Đã xóa sinh viên thành công!")
        else:
            print("Hủy xóa!")
    
    def sap_xep_danh_sach(self):
        """Sắp xếp danh sách theo điểm trung bình giảm dần"""
        if not self.danh_sach_sv:
            print("\nDanh sách sinh viên trống!")
            return
        
        self.danh_sach_sv.sort(key=lambda sv: sv.diem_trung_binh, reverse=True)
        print("\nĐã sắp xếp danh sách theo điểm trung bình giảm dần!")
        self.hien_thi_danh_sach()
    
    def thong_ke(self):
        """Thống kê số sinh viên theo xếp loại"""
        if not self.danh_sach_sv:
            print("\nDanh sách sinh viên trống!")
            return
        
        print("\n=== THỐNG KÊ XẾP LOẠI HỌC LỰC ===")
        
        thong_ke = {"Giỏi": 0, "Khá": 0, "Trung bình": 0, "Yếu": 0}
        
        for sv in self.danh_sach_sv:
            thong_ke[sv.xep_loai] += 1
        
        tong_sv = len(self.danh_sach_sv)
        
        print(f"Tổng số sinh viên: {tong_sv}")
        print("-" * 40)
        for xep_loai, so_luong in thong_ke.items():
            ty_le = (so_luong / tong_sv * 100) if tong_sv > 0 else 0
            print(f"{xep_loai:<15}: {so_luong:>3} sinh viên ({ty_le:.1f}%)")
    
    def luu_file(self):
        """Lưu danh sách sinh viên ra file"""
        try:
            with open(self.file_name, 'w', encoding='utf-8') as f:
                for sv in self.danh_sach_sv:
                    f.write(sv.to_string() + '\n')
            print(f"\nĐã lưu {len(self.danh_sach_sv)} sinh viên vào file {self.file_name}!")
        except Exception as e:
            print(f"Lỗi khi lưu file: {e}")
    
    def doc_file(self):
        """Đọc danh sách sinh viên từ file"""
        if not os.path.exists(self.file_name):
            print(f"\nFile {self.file_name} chưa tồn tại!")
            return
        
        try:
            self.danh_sach_sv.clear()
            with open(self.file_name, 'r', encoding='utf-8') as f:
                for line in f:
                    sv = SinhVien.from_string(line)
                    if sv:
                        self.danh_sach_sv.append(sv)
            print(f"\nĐã đọc {len(self.danh_sach_sv)} sinh viên từ file {self.file_name}!")
        except Exception as e:
            print(f"Lỗi khi đọc file: {e}")

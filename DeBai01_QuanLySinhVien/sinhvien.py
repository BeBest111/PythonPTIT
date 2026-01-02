class SinhVien:
    """Lớp đại diện cho một sinh viên"""
    
    def __init__(self, ma_sv="", ho_ten="", gioi_tinh="", ngay_sinh="", diem_toan=0.0, diem_ly=0.0, diem_hoa=0.0):
        self.ma_sv = ma_sv
        self.ho_ten = ho_ten
        self.gioi_tinh = gioi_tinh
        self.ngay_sinh = ngay_sinh
        self.diem_toan = float(diem_toan)
        self.diem_ly = float(diem_ly)
        self.diem_hoa = float(diem_hoa)
        self.diem_trung_binh = self.tinh_diem_trung_binh()
        self.xep_loai = self.tinh_xep_loai()
    
    def tinh_diem_trung_binh(self):
        """Tính điểm trung bình của sinh viên"""
        return round((self.diem_toan + self.diem_ly + self.diem_hoa) / 3, 2)
    
    def tinh_xep_loai(self):
        """Xếp loại học lực dựa trên điểm trung bình"""
        dtb = self.diem_trung_binh
        if dtb >= 8.0:
            return "Giỏi"
        elif dtb >= 6.5:
            return "Khá"
        elif dtb >= 5.0:
            return "Trung bình"
        else:
            return "Yếu"
    
    def cap_nhat_diem(self):
        """Cập nhật lại điểm trung bình và xếp loại"""
        self.diem_trung_binh = self.tinh_diem_trung_binh()
        self.xep_loai = self.tinh_xep_loai()
    
    def to_string(self):
        """Chuyển đổi thông tin sinh viên thành chuỗi để lưu file"""
        return f"{self.ma_sv}|{self.ho_ten}|{self.gioi_tinh}|{self.ngay_sinh}|{self.diem_toan}|{self.diem_ly}|{self.diem_hoa}|{self.diem_trung_binh}|{self.xep_loai}"
    
    @staticmethod
    def from_string(line):
        """Tạo đối tượng sinh viên từ chuỗi đọc được từ file"""
        parts = line.strip().split('|')
        if len(parts) == 9:
            return SinhVien(parts[0], parts[1], parts[2], parts[3], 
                          float(parts[4]), float(parts[5]), float(parts[6]))
        return None
    
    def hien_thi(self):
        """Hiển thị thông tin sinh viên"""
        print(f"Mã SV: {self.ma_sv}")
        print(f"Họ tên: {self.ho_ten}")
        print(f"Giới tính: {self.gioi_tinh}")
        print(f"Ngày sinh: {self.ngay_sinh}")
        print(f"Điểm Toán: {self.diem_toan}")
        print(f"Điểm Lý: {self.diem_ly}")
        print(f"Điểm Hóa: {self.diem_hoa}")
        print(f"Điểm TB: {self.diem_trung_binh}")
        print(f"Xếp loại: {self.xep_loai}")
        print("-" * 50)

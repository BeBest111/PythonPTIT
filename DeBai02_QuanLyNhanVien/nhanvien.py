class NhanVien:
    """Lớp đại diện cho một nhân viên"""
    
    def __init__(self, ma_nv="", ho_ten="", gioi_tinh="", ngay_sinh="", chuc_vu="", luong_cb=0, he_so=1.0, phu_cap=0):
        self.ma_nv = ma_nv
        self.ho_ten = ho_ten
        self.gioi_tinh = gioi_tinh
        self.ngay_sinh = ngay_sinh
        self.chuc_vu = chuc_vu
        self.luong_cb = float(luong_cb)
        self.he_so = float(he_so)
        self.phu_cap = float(phu_cap)
        self.tong_luong = self.tinh_tong_luong()
        self.phan_loai = self.tinh_phan_loai()
    
    def tinh_tong_luong(self):
        """Tính tổng lương"""
        return self.luong_cb * self.he_so + self.phu_cap
    
    def tinh_phan_loai(self):
        """Phân loại theo tổng lương"""
        if self.tong_luong >= 20000000:
            return "Cao"
        elif self.tong_luong >= 10000000:
            return "Trung bình"
        else:
            return "Thấp"
    
    def cap_nhat_luong(self):
        """Cập nhật lại tổng lương và phân loại"""
        self.tong_luong = self.tinh_tong_luong()
        self.phan_loai = self.tinh_phan_loai()
    
    def to_string(self):
        """Chuyển đổi thông tin thành chuỗi"""
        return f"{self.ma_nv}|{self.ho_ten}|{self.gioi_tinh}|{self.ngay_sinh}|{self.chuc_vu}|{self.luong_cb}|{self.he_so}|{self.phu_cap}|{self.tong_luong}|{self.phan_loai}"
    
    @staticmethod
    def from_string(line):
        """Tạo đối tượng từ chuỗi"""
        parts = line.strip().split('|')
        if len(parts) == 10:
            return NhanVien(parts[0], parts[1], parts[2], parts[3], parts[4],
                          float(parts[5]), float(parts[6]), float(parts[7]))
        return None
    
    def hien_thi(self):
        """Hiển thị thông tin"""
        print(f"Mã NV: {self.ma_nv}")
        print(f"Họ tên: {self.ho_ten}")
        print(f"Giới tính: {self.gioi_tinh}")
        print(f"Ngày sinh: {self.ngay_sinh}")
        print(f"Chức vụ: {self.chuc_vu}")
        print(f"Lương CB: {self.luong_cb:,.0f}")
        print(f"Hệ số: {self.he_so}")
        print(f"Phụ cấp: {self.phu_cap:,.0f}")
        print(f"Tổng lương: {self.tong_luong:,.0f}")
        print(f"Phân loại: {self.phan_loai}")
        print("-" * 50)

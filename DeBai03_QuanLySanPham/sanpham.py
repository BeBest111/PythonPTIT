class SanPham:
    def __init__(self, ma_sp="", ten_sp="", loai_sp="", gia_nhap=0, gia_ban=0, so_luong=0):
        self.ma_sp = ma_sp
        self.ten_sp = ten_sp
        self.loai_sp = loai_sp
        self.gia_nhap = float(gia_nhap)
        self.gia_ban = float(gia_ban)
        self.so_luong = int(so_luong)
        self.loi_nhuan = self.tinh_loi_nhuan()
        self.tong_gia_tri = self.tinh_tong_gia_tri()
        self.trang_thai = self.tinh_trang_thai()
    
    def tinh_loi_nhuan(self):
        return self.gia_ban - self.gia_nhap
    
    def tinh_tong_gia_tri(self):
        return self.gia_nhap * self.so_luong
    
    def tinh_trang_thai(self):
        if self.so_luong >= 100:
            return "Dồi dào"
        elif self.so_luong >= 50:
            return "Bình thường"
        else:
            return "Cần nhập thêm"
    
    def cap_nhat(self):
        self.loi_nhuan = self.tinh_loi_nhuan()
        self.tong_gia_tri = self.tinh_tong_gia_tri()
        self.trang_thai = self.tinh_trang_thai()
    
    def to_string(self):
        return f"{self.ma_sp}|{self.ten_sp}|{self.loai_sp}|{self.gia_nhap}|{self.gia_ban}|{self.so_luong}|{self.loi_nhuan}|{self.tong_gia_tri}|{self.trang_thai}"
    
    @staticmethod
    def from_string(line):
        parts = line.strip().split('|')
        if len(parts) == 9:
            return SanPham(parts[0], parts[1], parts[2], float(parts[3]), float(parts[4]), int(parts[5]))
        return None
    
    def hien_thi(self):
        print(f"Mã SP: {self.ma_sp}")
        print(f"Tên SP: {self.ten_sp}")
        print(f"Loại: {self.loai_sp}")
        print(f"Giá nhập: {self.gia_nhap:,.0f}")
        print(f"Giá bán: {self.gia_ban:,.0f}")
        print(f"Số lượng: {self.so_luong}")
        print(f"Lợi nhuận: {self.loi_nhuan:,.0f}")
        print(f"Tổng giá trị: {self.tong_gia_tri:,.0f}")
        print(f"Trạng thái: {self.trang_thai}")
        print("-" * 50)

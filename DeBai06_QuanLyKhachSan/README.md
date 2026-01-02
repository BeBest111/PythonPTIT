# ĐỀ BÀI 6: QUẢN LÝ KHÁCH SẠN

## MỤC TIÊU
Quản lý phòng và khách hàng của khách sạn.

## THÔNG TIN PHÒNG
- Mã phòng, Loại phòng (Đơn, Đôi, VIP)
- Giá phòng/đêm, Số đêm thuê
- Phụ thu dịch vụ, Giảm giá (%)
- Thành tiền = (Giá × Số đêm + Phụ thu) × (1 - Giảm giá/100)
- Trạng thái (Đang thuê / Trống)

## CÔNG THỨC
- Thành tiền = (Giá phòng × Số đêm + Phụ thu) × (100 - Giảm giá) / 100
- Trạng thái: Số đêm > 0 → "Đang thuê", = 0 → "Trống"

File: phong.txt

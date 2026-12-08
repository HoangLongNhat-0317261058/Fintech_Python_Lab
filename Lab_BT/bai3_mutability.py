# khai báo dữ liệu
vnm_prices = [68000, 68500, 0, 69000, 70000] # Phiên thứ 3 bị lỗi bằng 0

# chuẩn hóa dữ liệu
vnm_prices [2] = 68200

vnm_prices [3:5] = [69500, 71000]

print("Danh sách sau khi cập nhật:", vnm_prices)

gia_muc_tieu = 70000
gia_phien_cuoi = vnm_prices[-1]

if gia_phien_cuoi >= gia_muc_tieu:
  print("CẢNH BÁO: Giá đã đạt mục tiêu Chốt lời!")
else:
  print("TIẾP TỤC NẮM GIỮ")
# khai báo dữ liệu
vic_prices = [42000, 42500, 41800, 43000, 43500, 44000, 43800, 44500, 45000, 46000]

# chuẩn hóa dữ liệu
phien_dau = vic_prices[0:5]
phien_cuoi = vic_prices[-4:]
phien_chan = vic_prices[::2]

gia_tri_trung_binh = sum(phien_cuoi) / len(phien_cuoi)
gia_tb_10_phien = sum(vic_prices) / len(vic_prices)

# in kết quả
print("-" * 30)
print("==== KẾT QUẢ TÍNH TOÁN GIÁ ====")
print(f"4 phiên đầu: {phien_dau}")
print(f"4 phiên cuối: {phien_cuoi}")
print(f"4 phiên chẵn: {phien_chan}")
print(f"Giá trị trung bình (4 phiên cuối): {gia_tri_trung_binh:,.0f} ")
print(f"Giá trị trung bình (10 phiên): {gia_tb_10_phien:,.0f} ")

# so sanh giá trị trung bình
if gia_tri_trung_binh > gia_tb_10_phien:
    print("Giá trị trung bình (4 phiên cuối) lớn hơn giá trị trung bình (10 phiên)")
elif gia_tri_trung_binh < gia_tb_10_phien:
    print("Giá trị trung bình (4 phiên cuối) nhỏ hơn giá trị trung bình (10 phiên)")
else:
    print("Giá trị trung bình (4 phiên cuối) bằng giá trị trung bình (10 phiên)")
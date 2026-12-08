# khai báo dữ liệu
tai_san = [150000000, 162000000, 158000000, 170000000, 175000000, 180000000]

# chuẩn hóa dữ liệu
tong_so_thang = len(tai_san)
gia_tri_trung_binh = sum(tai_san) / tong_so_thang

gia_tri_cao_nhat = max(tai_san)
thang_cao_nhat = tai_san.index(gia_tri_cao_nhat) + 1

tang_truong = tai_san[-1] - tai_san[0]

# in kết quả
print("-" * 30)
print("==== KẾT QUẢ TÍNH TOÁN TÀI SẢN ====")
print(f"Tổng số tháng: {tong_so_thang} tháng")
print(f"Giá trị trung bình: {gia_tri_trung_binh:,.0f} VNĐ")
print(f"Giá trị cao nhất: {gia_tri_cao_nhat:,.0f} VNĐ")
print(f"Tháng cao nhất: tháng {thang_cao_nhat}")
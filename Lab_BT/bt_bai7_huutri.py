import math
import datetime
import random

# 1 nhập dữ liệu đầu vào
von_ban_dau = float(input("Nhập vốn đầu tư ban đầu: "))
so_nam = int(input("Nhập số năm đầu từ: "))

# 2 Tính ngày 
hom_nay = datetime.datetime.now()
ngay_tra = hom_nay.replace(year = hom_nay.year + so_nam)

# 3 mô phỏng monte carlo
ket_qua = []

for i in range(10):
    tai_san = von_ban_dau
    for j in range(so_nam):
        lai_suat = random.uniform(0.02, 0.12)
        tai_san = tai_san * (1 + lai_suat)
    ket_qua.append(tai_san)

# 4 Tính toán
thap_nhat = math.floor(min(ket_qua))
cao_nhat = math.ceil(max(ket_qua))

# 5 trả về kết quả
print("-" * 25)
print("==== BÁO CAO BIÊN LAI ====")
print("Ngày lập kế hoạch: " ,hom_nay.strftime("%d/%m/%y"))
print("Ngày kết thúc kế hoạch; " ,ngay_tra.strftime("%d/%m/%y"))
print("Tài sản thấp nhất: {:,.0f} VNĐ".format(thap_nhat))
print("Tài sản cao nhất: {:,.0f} VNĐ".format(cao_nhat))
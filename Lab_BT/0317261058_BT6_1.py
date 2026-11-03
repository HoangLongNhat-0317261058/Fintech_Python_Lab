# nhập dữ liệu
tien_vay = float(input("Nhập số tiền vay: "))
lai_nam = float(input("Nhập lãi suất năm (theo %): "))
lai_nam = lai_nam / 100
so_thang = int(input("Nhập số tháng: "))

# đóng gói hàm 
def tinh_emi(tien_vay:float, lai_nam:float, so_thang:int) -> float:
    """tính số tiền trả hàng tháng (EMI)
    Tham số: tiền vay là số tiền hiện có
            lai_nam là lãi suất năm (theo %)
            so_thang là số tháng vay
    Trả về: số tiền trả hàng tháng (EMI)
    """
    lai_thang = lai_nam / 12
    emi = tien_vay * (lai_thang * ((1 + lai_thang)**so_thang)) / (((1 + lai_thang)**so_thang) - 1)
    tong_tien_lai = (emi * so_thang) - tien_vay
    return emi, tong_tien_lai

# sử dụng unpacking
emi, tong_tien_lai = tinh_emi(tien_vay, lai_nam, so_thang)

# Trả về kết quả
print("-" * 30)

print(f"tiền trả hằng tháng: {emi:,.0f} VNĐ | Tổng lãi phải trả: {tong_tien_lai:,.0f} VNĐ")
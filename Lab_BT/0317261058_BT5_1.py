# Khởi tạo dữ liệu
tuoi = 25
so_du = 0
tien_gui = 60000000
lai_suat = 0.10
tang_tien_gui = 0.08
muc_tieu = 10000000000
nam = 1

# Tạo bảng
print("========== kế hoạch tích lũy hưu trí ==========".upper())
bang = f"{'Năm':<5} | {'Tuổi':<5} | {'Số tiền gửi mới':^15} | {'Tiền lãi trong năm':^15} | {'Tổng tài sản cuối năm':>5}"
print("Mục tiêu: 10 tỷ VNĐ")
print(bang)
print("-" * len(bang))

# Sử dụng vòng lập
while so_du < muc_tieu:
    tien_lai = so_du * lai_suat
    so_du += tien_gui + tien_lai
    print(f"{nam:<5} | {tuoi:<5} | {tien_gui:^15,.0f} VNĐ | {tien_lai:^15,.0f} VNĐ | {so_du:>5,.0f} VNĐ")
    tien_gui = tien_gui * (1 + tang_tien_gui)
    tuoi = tuoi + 1
    nam = nam + 1
print("-" * len(bang))
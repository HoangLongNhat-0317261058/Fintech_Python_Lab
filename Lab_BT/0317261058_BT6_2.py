# đóng gói hàm
def credit_score(income, credit_history_years, has_bad_debt = False):
    """
    tính điểm tín dụng dựa trên thu nhập
    tham số :
        income: thu nhập hàng tháng
        credit_history_years: số năm lịch sử tín dụng
        has_bad_debt: có nợ xấu hay không (mặc định là False)
    trả về: phân lại đổ uy tín
    """
    # sử dụng hàm if để phân loại
    if has_bad_debt == True:
        return "Reject"
    elif income < 10000000 or credit_history_years < 1:
        return "High Risk"
    elif income >= 20000000 and credit_history_years >= 3:
        return "VIP"
    else:
        return "Standard"

    # các trường hợp khác nhau
print("kết quả 1: ",credit_score(income = 50000000, credit_history_years = 2, has_bad_debt = True)) 
print("kết quả 2: ",credit_score(income = 9000000, credit_history_years = 3))
print("kết quả 3: ",credit_score(income = 17000000, credit_history_years = 5))
print("kết quả 4: ",credit_score(income = 30000000, credit_history_years = 4))
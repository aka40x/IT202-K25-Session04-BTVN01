bill = float(input("Nhập tổng tiền hóa đơn ban đầu: "))
discount = 0

if bill >= 500000:
    discount = bill * 0.1
else:
    discount = bill * 0
    
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print("Số tiền được giảm giá:",discount)
print("Tổng tiền khách hàng phải trả:", bill - discount)
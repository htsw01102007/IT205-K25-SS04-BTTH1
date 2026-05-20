money = int(input("Nhập tổng tiền hóa đơn ban đầu: "))
if money >= 500000:
    sale = money * 0.1
else:
    sale = 0
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {sale} VND")
print(f"Tổng tiền khách phải trả: {money - sale} VND")
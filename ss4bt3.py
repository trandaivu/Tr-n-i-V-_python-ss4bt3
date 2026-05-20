
total_bills = int(input("Nhập số lượng hóa đơn trong ca: "))
max_bill = 0
min_bill = 0

for index in range(1, total_bills + 1):
   
    bill_value = int(input(f"Nhập giá trị hóa đơn thứ {index}: "))
  
    if index == 1:
        max_bill = bill_value
        min_bill = bill_value

  
    if bill_value > max_bill:
        max_bill = bill_value

  
    if bill_value < min_bill:
        min_bill = bill_value

print("\n--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max_bill} VND")
print(f"Hóa đơn có giá trị thấp nhất: {min_bill} VND")
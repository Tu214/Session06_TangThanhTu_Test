# Câu 1: Khởi động - Phân loại tình trạng hàng hóa

quantity_stock = int(input("nhập vào Số lượng tồn kho: "))

if quantity_stock >= 50: 
    print("Tình trạng: Hàng đầy kho")
elif quantity_stock >= 10 and quantity_stock < 50:
    print("Tình trạng: Mức an toàn")
elif quantity_stock < 10:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")

# # Câu 2: Vận dụng - Thống kê hàng lỗi thu hồi
total_defective_items = 0

while True:
    total_items = int(input("nhập số lượng hàng lỗi: "))
    
    if total_items == -1:
        print("kết thúc")
        break
    else:
        total_defective_items += total_items
print(f"Tổng số hàng lỗi thu hồi trong ngày là: {total_defective_items}")

# Câu 3: Nâng cao - Xác thực lệnh xuất kho 
ton_kho = 100

while True:
    xuat_kho = int(input("Số lượng muốn xuất: "))

    if xuat_kho < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
    elif xuat_kho > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại!")
    else:
        ton_kho = ton_kho - xuat_kho
        print("=> Xuất kho thành công!")
        print(f"Tồn kho còn lại: {ton_kho}")
        break


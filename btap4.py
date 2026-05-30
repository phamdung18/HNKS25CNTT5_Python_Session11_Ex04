# (1) Phân tích và thiết kế giải pháp

# Phân tích Input/Output:
# - Chức năng 1: Input: không | Output: danh sách sản phẩm kèm trạng thái tồn kho
# - Chức năng 2: Input: mã SP, số lượng mua | Output: thông báo và tổng tiền
# - Chức năng 3: Input: mã SP, số lượng nhập | Output: thông báo thành công
# - Chức năng 4: Input: không | Output: báo cáo doanh thu và sản phẩm bán chạy nhất
# - Chức năng 5: Input: không | Output: thoát chương trình

# Đề xuất giải pháp:
# - Dùng vòng lặp while True để hiển thị menu liên tục
# - Dùng input().strip().upper() để chuẩn hóa mã sản phẩm
# - Dùng .isdigit() để kiểm tra số lượng nhập vào
# - Dùng vòng lặp for để tìm kiếm và xử lý sản phẩm

# Thiết kế thuật toán (Pseudocode):
"""
BẮT ĐẦU
    Khởi tạo product_list với 3 sản phẩm mẫu
    
    LẶP:
        HIỂN THỊ menu
        Nhập lựa_chọn
        
        NẾU lựa_chọn == "1":
            NẾU product_list rỗng:
                In "Danh sách sản phẩm hiện đang trống"
            NGƯỢC LẠI:
                In "Danh sách sản phẩm hiện tại:"
                Duyệt từng sản phẩm:
                    Xác định trạng thái dựa trên quantity
                    In thông tin sản phẩm
                    
        NẾU lựa_chọn == "2":
            Nhập mã SP -> strip() -> upper()
            Tìm sản phẩm theo mã
            NẾU không tìm thấy:
                In "Không tìm thấy sản phẩm cần bán"
            ELSE:
                Nhập số lượng mua -> kiểm tra số nguyên dương
                NẾU số lượng mua <= 0: In "Số lượng mua không hợp lệ"
                ELSE NẾU số lượng mua > quantity:
                    In "Số lượng trong kho không đủ để bán"
                ELSE:
                    Trừ quantity, cộng sold
                    Tính tiền = price * số_lượng_mua
                    In "Khách cần thanh toán: {tiền}"
                    
        NẾU lựa_chọn == "3":
            Nhập mã SP -> strip() -> upper()
            Tìm sản phẩm theo mã
            NẾU không tìm thấy:
                In "Không tìm thấy sản phẩm cần nhập kho"
            ELSE:
                Nhập số lượng nhập -> kiểm tra số nguyên dương
                NẾU số lượng nhập <= 0:
                    In "Số lượng nhập kho không hợp lệ"
                ELSE:
                    Cộng vào quantity
                    In "Nhập kho thành công"
                    
        NẾU lựa_chọn == "4":
            NẾU tổng_sold == 0:
                In "Chưa có doanh thu phát sinh"
            ELSE:
                Tính doanh thu từng SP = price * sold
                Tính tổng doanh thu
                Tìm sản phẩm có sold lớn nhất
                HIỂN THỊ báo cáo
                
        NẾU lựa_chọn == "5":
            In "Thoát chương trình"
            THOÁT
            
        NẾU lựa_chọn không phải 1-5:
            In "Lựa chọn không hợp lệ"
KẾT THÚC
"""

# (2) Triển khai code

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn: ")
    
    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for i in range(len(product_list)):
                sp = product_list[i]
                trang_thai = ""
                if sp["quantity"] == 0:
                    trang_thai = "Hết hàng"
                elif sp["quantity"] <= 5:
                    trang_thai = "Sắp hết hàng"
                else:
                    trang_thai = "Còn hàng"
                print(f"{i+1}. Mã SP: {sp['product_id']} | Tên: {sp['product_name']} | Giá: {sp['price']} | Tồn kho: {sp['quantity']} | Đã bán: {sp['sold']} | Trạng thái: {trang_thai}")
    
    elif choice == "2":
        print("\n--- BÁN SẢN PHẨM ---")
        ma_sp = input("Nhập mã sản phẩm khách muốn mua: ")
        ma_sp = ma_sp.strip().upper()
        
        tim_thay = False
        vi_tri = -1
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == ma_sp:
                tim_thay = True
                vi_tri = i
                break
        
        if not tim_thay:
            print("Không tìm thấy sản phẩm cần bán")
            continue
        
        so_luong_str = input("Nhập số lượng khách mua: ")
        if not so_luong_str.isdigit():
            print("Số lượng mua không hợp lệ")
            continue
        
        so_luong_mua = int(so_luong_str)
        if so_luong_mua <= 0:
            print("Số lượng mua không hợp lệ")
        elif so_luong_mua > product_list[vi_tri]["quantity"]:
            print("Số lượng trong kho không đủ để bán")
        else:
            product_list[vi_tri]["quantity"] -= so_luong_mua
            product_list[vi_tri]["sold"] += so_luong_mua
            thanh_tien = product_list[vi_tri]["price"] * so_luong_mua
            print(f"Khách cần thanh toán: {thanh_tien}")
    
    elif choice == "3":
        print("\n--- NHẬP THÊM HÀNG VÀO KHO ---")
        ma_sp = input("Nhập mã sản phẩm cần nhập thêm: ")
        ma_sp = ma_sp.strip().upper()
        
        tim_thay = False
        vi_tri = -1
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == ma_sp:
                tim_thay = True
                vi_tri = i
                break
        
        if not tim_thay:
            print("Không tìm thấy sản phẩm cần nhập kho")
            continue
        
        so_luong_str = input("Nhập số lượng nhập thêm: ")
        if not so_luong_str.isdigit():
            print("Số lượng nhập kho không hợp lệ")
            continue
        
        so_luong_nhap = int(so_luong_str)
        if so_luong_nhap <= 0:
            print("Số lượng nhập kho không hợp lệ")
        else:
            product_list[vi_tri]["quantity"] += so_luong_nhap
            print("Nhập kho thành công")
    
    elif choice == "4":
        print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
        
        tong_doanh_thu = 0
        max_sold = -1
        sp_ban_chay_nhat = ""
        
        for sp in product_list:
            if sp["sold"] > 0:
                doanh_thu = sp["price"] * sp["sold"]
                tong_doanh_thu += doanh_thu
                print(f"{sp['product_name']} | Đã bán: {sp['sold']} | Doanh thu: {doanh_thu}")
                
                if sp["sold"] > max_sold:
                    max_sold = sp["sold"]
                    sp_ban_chay_nhat = sp["product_name"]
        
        if tong_doanh_thu == 0:
            print("Chưa có doanh thu phát sinh.")
        else:
            print(f"\nTổng doanh thu: {tong_doanh_thu}")
            print(f"Sản phẩm bán chạy nhất: {sp_ban_chay_nhat}")
    
    elif choice == "5":
        print("Thoát chương trình")
        break
    
    else:
        print("Lựa chọn không hợp lệ")
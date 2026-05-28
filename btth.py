branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")
    
    chon = input("Nhập lựa chọn của bạn (1-4): ")
    
    match chon:
        case "4":
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break
            
        case "1":
            print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
            print("Tên Cơ Sở | Doanh Thu | Trạng Thái")
            print("-" * 60)
            
            for i in range(len(branch_names)):
                trang_thai_chu = "Đạt"
                if target_achieved[i] == False:
                    trang_thai_chu = "Không Đạt"

                print(f"{branch_names[i]} | {daily_revenues[i]} | {trang_thai_chu}")
                
            print("-" * 60)
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues)} VND")
            
        case "2":
            tien_cao = max(daily_revenues)
            tien_thap = min(daily_revenues)
            
            vi_tri_cao = daily_revenues.index(tien_cao)
            vi_tri_thap = daily_revenues.index(tien_thap)
            
            print("\n--- THỐNG KÊ CHI NHÁNH ---")
            print(f"Cao nhất: {branch_names[vi_tri_cao]} ({tien_cao} VND)")
            print(f"Thấp nhất: {branch_names[vi_tri_thap]} ({tien_thap} VND)")
            
        case "3":
            failed_branches = []
            for i in range(len(branch_names)):
                if target_achieved[i] == False:
                    failed_branches.append(branch_names[i])
                    
            print("\nDanh sách cơ sở không đạt chỉ tiêu:")
            print(failed_branches)
            
        case _:
            print("[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!")
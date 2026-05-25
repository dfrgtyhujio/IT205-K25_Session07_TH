raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ")
    
    if choice == "1":
        print(f"Chuỗi dữ liệu gốc: '{raw_input}'")
        
    elif choice == "2":
        full_name = raw_input.split(";")[0].strip().title()
        
        birth_year = int(raw_input.split(";")[1].strip())
        age = 2026 - birth_year
        
        print('[Kết quả chuẩn hóa dữ liệu]:')
        print(f"Họ và tên: {full_name}")
        print(f"Tuổi hiện tại: {age} tuổi")
        
    elif choice == "3":
        full_name = raw_input.split(";")[0].strip().lower()
        surname = full_name.split()[0]
        middle_name = full_name.split()[1]
        name = full_name.split()[2]
        
        birth_year = raw_input.split(";")[1].strip()

        
        email = f"{surname[0]}{middle_name[0]}{name}@company.com"
        
        id = f"{name}{birth_year[2:4]}"
        
        print("=====================================")
        print('          THẺ THÀNH VIÊN MỚI         ')
        print(f"Họ và Tên   : {full_name}")
        print(f"Mã ID       : {id}")
        print(f"Email       : {email}")
        print("=====================================")
        
    elif choice == "4":
        print("Chương trình đã dừng!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại.")
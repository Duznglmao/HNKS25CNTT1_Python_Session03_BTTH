is_running = True

while is_running:
    employee_count = int(input("\nNhập số lượng nhân viên: "))
    
    for i in range(employee_count):
        print(f"\nNhân viên {i + 1}")
        employee_name = input("Tên nhân viên: ")
        working_days = int(input("Số ngày đi làm: "))
    
        print(
            f"Tên {employee_name}\n"
            f"Số ngày đi làm: {working_days}\n"
            f"{'Nhân viên chuyên cần tốt' if working_days > 20 else 'Cần cải thiện chuyên cần'}"
        )
    
    user_choice = input("Tiếp tục chương trình? (y/n): ").lower() 
    if user_choice == "n":
        is_running = False
        print("Chương trình kết thúc")
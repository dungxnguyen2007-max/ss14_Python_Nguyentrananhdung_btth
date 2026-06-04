# Cấu trúc dữ liệu khởi tạo mẫu (Mock Data)
grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

# Chức năng 1: Xem bảng điểm học sinh
def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<6} | {'Tên Học Sinh':<18} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | {'ĐTB':<5}")
    print("-" * 71)
    
    for student in book:
        math = student["info"][0]
        english = student["info"][1]
        dtb = (math + english) / 2
        print(f"{student['id']:<6} | {student['name']:<18} | {math:<9.1f} | {english:<8.1f} | {dtb:<5.2f}")
    print("-" * 71)

# Chức năng 2: Thêm hồ sơ học sinh mới
def add_student(book):
    while True:
        student_id = input("Nhập mã học sinh mới: ").strip()
        
        # Kiểm tra trùng lặp ID
        id_exists = False
        for student in book:
            if student["id"] == student_id:
                id_exists = True
                break
                
        if id_exists:
            print(f"Lỗi: Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break
            
    name = input("Nhập tên học sinh: ").strip()
    
    try:
        math_score = float(input("Nhập điểm Toán: "))
        english_score = float(input("Nhập điểm Anh: "))
    except ValueError:
        print("Lỗi: Điểm số phải là một số hợp lệ. Thao tác thất bại!")
        return

    # Điểm số tạo thành một Tuple trước khi lưu vào Dictionary
    new_student = {
        "id": student_id,
        "name": name,
        "info": (math_score, english_score)
    }
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!")

# Chức năng 3: Cập nhật điểm số (Ghi đè Tuple)
def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ").strip()
    
    found_student = None
    for student in book:
        if student["id"] == student_id:
            found_student = student
            break
            
    if found_student:
        try:
            new_math = float(input("Nhập điểm Toán mới: "))
            new_english = float(input("Nhập điểm Anh mới: "))
        except ValueError:
            print("Lỗi: Điểm số phải là một số hợp lệ. Thao tác thất bại!")
            return
            
        # Vì Tuple là bất biến (immutable), ta tiến hành ghi đè bằng một Tuple mới hoàn toàn
        found_student["info"] = (new_math, new_english)
        print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")
    else:
        print(f"Lỗi: Không tìm thấy học sinh có mã {student_id}!")

# Chức năng 4: Xóa hồ sơ học sinh
def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ").strip()
    
    for i, student in enumerate(book):
        if student["id"] == student_id:
            del book[i]  # Xóa dictionary khỏi danh sách
            print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
            return
            
    print(f"Lỗi: Không tìm thấy học sinh có mã {student_id} để xóa!")

# Hàm main điều khiển menu hệ thống
def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_grades(grade_book)
        elif choice == '2':
            add_student(grade_book)
        elif choice == '3':
            update_scores(grade_book)
        elif choice == '4':
            delete_student(grade_book)
        elif choice == '5':
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 5.")

# Chạy chương trình
if __name__ == "__main__":
    main()
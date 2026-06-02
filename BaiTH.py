grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def is_valid_score(score_str):
    if score_str.count('.') <= 1 and score_str.replace('.', '', 1).isdigit():
        return True
    return False

def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<7} | {'Tên Học Sinh':<18} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | {'ĐTB':<5}")
    print("-" * 60)

    for student in book:
        student_id = student["id"]
        student_name = student["name"]
        math_score, english_score = student["info"]
        avg_score = (math_score + english_score) / 2

        print(f"{student_id:<7} | {student_name:<18} | {math_score:<9.1f} | {english_score:<8.1f} | {avg_score:<5.2f}")
    print("-" * 60)

def add_student(book):
    while True:
        new_student_id = input("Nhập mã học sinh mới: ").strip()

        is_exist = False
        for student in book:
            if student["id"] == new_student_id:
                is_exist = True
                break

        if is_exist:
            print(f"Lỗi: Mã học sinh {new_student_id} đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break

    new_student_name = input("Nhập tên học sinh: ").strip()

    math_score_input = input("Nhập điểm Toán: ").strip()
    if not is_valid_score(math_score_input):
        print("Lỗi: Điểm số phải là một số! Vui lòng nhập lại.")
        return
    
    english_score_input = input("Nhập điểm Anh: ").strip()
    if not is_valid_score(english_score_input):
        print("Lỗi: Điểm số phải là một số! Vui lòng nhập lại.")
        return
    
    math_score = float(math_score_input)
    english_score = float(english_score_input)

    new_student = {
        "id": new_student_id,
        "name": new_student_name,
        "info": (math_score, english_score)
    }
    
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {new_student_id} vào hệ thống!")

def update_scores(book):
    update_student_id = input("Nhập mã học sinh cần cập nhật: ").strip()
    
    find = None
    for student in book:
        if student["id"] == update_student_id:
            find = student
            break
            
    if find is None:
        print(f"Lỗi: Không tìm thấy học sinh có mã {update_student_id}!")
        return

    new_math_score_input = input("Nhập điểm Toán mới: ").strip()
    if not is_valid_score(new_math_score_input):
        print("Lỗi: Điểm số phải là một số! Vui lòng nhập lại.")
        return
        
    new_english_score_input = input("Nhập điểm Anh mới: ").strip()
    if not is_valid_score(new_english_score_input):
        print("Lỗi: Điểm số phải là một số! Vui lòng nhập lại.")
        return

    find["info"] = (float(new_math_score_input), float(new_english_score_input))
    print(f"Thành công: Đã cập nhật điểm cho học sinh {update_student_id}!")

def delete_student(book):
    delete_student_id = input("Nhập mã học sinh cần xóa: ").strip()
    
    for student in book:
        if student["id"] == delete_student_id:
            book.remove(student)
            print(f"Thành công: Đã xóa hồ sơ học sinh {delete_student_id} khỏi hệ thống!")
            return
            
    print(f"Lỗi: Không tìm thấy học sinh có mã {delete_student_id} để xóa!")

while True:
    print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
    print("1. Xem bảng điểm học sinh")
    print("2. Thêm hồ sơ học sinh mới")
    print("3. Cập nhật điểm số")
    print("4. Xóa hồ sơ học sinh")
    print("5. Thoát chương trình")
    print("================================")
    choice = input("Chọn chức năng (1-5): ").strip()
        
    if choice == "1":
        display_grades(grade_book)
    elif choice == "2":
        add_student(grade_book)
    elif choice == "3":
        update_scores(grade_book)
    elif choice == "4":
        delete_student(grade_book)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại từ 1 đến 5!")
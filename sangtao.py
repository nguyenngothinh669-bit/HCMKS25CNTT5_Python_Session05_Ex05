def get_valid_integer(prompt, allow_zero=False):
    while True:
        try:
            value = int(input(prompt))
            if allow_zero and value >= 0:
                return value
            elif not allow_zero and value > 0:
                return value
            else:
                if allow_zero:
                    print("Loi: Gia tri khong duoc la so am. Vui long nhap lai!")
                else:
                    print("Loi: Gia tri phai lon hon 0. Vui long nhap lai!")
        except ValueError:
            print("Loi: Vui long nhap vao mot so nguyen hop le!")


def process_statistics():
    print("\n--- BAT DAU NHAP DU LIEU THONG KE ---")
    num_branches = get_valid_integer("Nhap so luong chi nhanh cua Rikkei Education: ", allow_zero=False)

    max_students = -1
    top_branch_name = ""
    detailed_report = ""

    for i in range(1, num_branches + 1):
        branch_name = f"Chi nhanh {i}"
        print(f"\n[ Nhap du lieu cho {branch_name} ]")

        num_classes = get_valid_integer(f" Nhap so luong lop hoc cua {branch_name}: ", allow_zero=False)

        total_branch_students = 0
        low_attendance_classes = []

        for j in range(1, num_classes + 1):
            num_students = get_valid_integer(f"   + Nhap so hoc vien cua Lop thu {j}: ", allow_zero=True)

            total_branch_students += num_students

            if num_students < 10:
                low_attendance_classes.append(f"Lop {j} ({num_students} HV)")

        if total_branch_students > max_students:
            max_students = total_branch_students
            top_branch_name = branch_name

        if len(low_attendance_classes) > 0:
            class_status_output = ", ".join(low_attendance_classes)
        else:
            class_status_output = "Khong co lop nao duoi 10 hoc vien"


        detailed_report += f"\nBao cao {branch_name}:\n"
        detailed_report += f"   - Tong so hoc vien: {total_branch_students} hoc vien\n"
        detailed_report += f"   - Danh sach lop si so thap (<10): {class_status_output}\n"

    print("\n==================== BAO CAO THONG KE HOC VIEN ====================")
    print(detailed_report.strip())
    print("---------------------------------------------------------------------")
    print(f"Chi nhanh co tong so hoc vien cao nhat: {top_branch_name} ({max_students} hoc vien)")
    print("=====================================================================")





def display_help_guide():
    print("\n========================= HUONG DAN SU DUNG =========================")
    print("1. Quy trinh nhap lieu:")
    print("   - Buoc 1: Nhap tong so luong chi nhanh can thong ke.")
    print("   - Buoc 2: Voi moi chi nhanh, nhap so luong lop hoc dang van hanh.")
    print("   - Buoc 3: Nhap si so (so hoc vien) cu the cho tung lop.")
    print("2. Quy tac he thong:")
    print("   - So hoc vien nhap vao phai la so nguyen khong am (>= 0).")
    print("   - He thong tu dong canh bao cac lop co si so thap (duoi 10 hoc vien).")
    print("   - Cuoi bao cao, he thong se chi ra chi nhanh co quy mo lon nhat.")
    print("=====================================================================")


def main():
    while True:
        print("\n===== MENU =====")
        print("1. Nhập dữ liệu và xem báo cáo thống kê")
        print("2. Xem hướng dẫn sử dụng")
        print("3. Thoát chương trình")

        menu_choice = input("Nhập lựa chọn của bạn: ").strip()

        if menu_choice == "1":
            process_statistics()
        elif menu_choice == "2":
            display_help_guide()
        elif menu_choice == "3":
            print("\nCam on ban da su dung he thong. Thoat chuong trinh!")
            break
        else:
            print("Loi: Lua chon khong hop le! Vui long chi nhap tu 1 den 3.")

if __name__ == "__main__":
    main()

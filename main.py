# ============================================================
# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# ============================================================
#
# Dữ liệu kho máu được lưu dưới dạng List of Strings.
# Mỗi túi máu là một chuỗi theo định dạng:
# "Mã túi máu-Tên người hiến-Nhóm máu-Thể tích-Ngày hết hạn"
#
# Ví dụ:
# "BL001-Nguyen Van A-O+-250-31/12/2026"
#
# Không sử dụng Dictionary.
# Khi cần xử lý dữ liệu, dùng split("-") để tách chuỗi thành list.
# Khi cần cập nhật dữ liệu, sửa phần tử trong list tạm,
# sau đó dùng "-".join(...) để ghép lại thành chuỗi mới.
#
# ------------------------------------------------------------
# Hàm phụ trợ: find_blood_bag_index(inventory, blood_bag_id)
# Input:
#   inventory: list chứa các chuỗi thông tin túi máu
#   blood_bag_id: mã túi máu cần tìm
# Output:
#   Trả về index nếu tìm thấy
#   Trả về -1 nếu không tìm thấy
#
# Pseudocode:
# B1: Duyệt từng túi máu trong inventory
# B2: Tách chuỗi túi máu bằng split("-")
# B3: So sánh mã túi máu cần tìm với phần tử index 0
# B4: Nếu trùng thì trả về vị trí index
# B5: Nếu duyệt hết không thấy thì trả về -1
#
# ------------------------------------------------------------
# Hàm display_inventory(inventory)
# Input:
#   inventory: list chứa các chuỗi thông tin túi máu
# Output:
#   None, chỉ in danh sách túi máu và tổng thể tích ra màn hình
#
# Pseudocode:
# B1: Kiểm tra kho máu có rỗng không
# B2: Nếu rỗng thì in thông báo kho máu chưa có túi máu nào
# B3: Nếu có dữ liệu thì tạo biến total_volume = 0
# B4: Duyệt từng túi máu trong inventory
# B5: Tách chuỗi bằng split("-")
# B6: Ép thể tích sang int và cộng dồn vào total_volume
# B7: In thông tin từng túi máu dạng bảng
# B8: In tổng thể tích máu trong kho
#
# ------------------------------------------------------------
# Hàm add_blood_bag(inventory)
# Input:
#   inventory: list chứa các chuỗi thông tin túi máu
# Output:
#   None, thêm túi máu mới vào inventory và in thông báo
#
# Pseudocode:
# B1: Nhập mã túi máu
# B2: Chuẩn hóa mã bằng strip().upper()
# B3: Kiểm tra mã rỗng
# B4: Kiểm tra mã có bị trùng không bằng find_blood_bag_index()
# B5: Nhập tên người hiến và chuẩn hóa bằng strip().title()
# B6: Kiểm tra tên rỗng
# B7: Nhập nhóm máu và chuẩn hóa bằng strip().upper()
# B8: Nhập thể tích
# B9: Kiểm tra thể tích phải là số nguyên lớn hơn 0
# B10: Nhập ngày hết hạn
# B11: Đưa các thông tin vào list tạm
# B12: Dùng "-".join(...) để ghép thành chuỗi
# B13: Thêm vào inventory bằng append()
#
# ------------------------------------------------------------
# Hàm update_expiry(inventory)
# Input:
#   inventory: list chứa các chuỗi thông tin túi máu
# Output:
#   None, cập nhật ngày hết hạn của túi máu và in thông báo
#
# Pseudocode:
# B1: Nhập mã túi máu cần cập nhật
# B2: Chuẩn hóa mã bằng strip().upper()
# B3: Kiểm tra mã rỗng
# B4: Tìm vị trí túi máu bằng find_blood_bag_index()
# B5: Nếu không tìm thấy thì báo lỗi
# B6: Nếu tìm thấy thì tách chuỗi túi máu bằng split("-")
# B7: Nhập ngày hết hạn mới
# B8: Gán ngày mới vào phần tử index 4
# B9: Ghép list tạm lại bằng "-".join(...)
# B10: Gán đè chuỗi mới vào vị trí cũ trong inventory
#
# ------------------------------------------------------------
# Hàm remove_blood_bag(inventory)
# Input:
#   inventory: list chứa các chuỗi thông tin túi máu
# Output:
#   None, xóa túi máu khỏi inventory và in thông báo
#
# Pseudocode:
# B1: Nhập mã túi máu cần xuất hoặc hủy
# B2: Chuẩn hóa mã bằng strip().upper()
# B3: Kiểm tra mã rỗng
# B4: Tìm vị trí túi máu bằng find_blood_bag_index()
# B5: Nếu không tìm thấy thì báo lỗi
# B6: Nếu tìm thấy thì xóa bằng pop(index)
# B7: In thông báo xuất túi máu thành công
#
# ------------------------------------------------------------
# Hàm main()
# Input:
#   Không có
# Output:
#   None, chạy menu chính bằng while True
#
# Pseudocode:
# B1: Hiển thị menu
# B2: Nhập lựa chọn từ người dùng
# B3: Dùng match case để gọi chức năng tương ứng
# B4: Nếu chọn 5 thì in thông báo và thoát chương trình
# B5: Nếu nhập ngoài 1-5 thì báo lỗi


blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def find_blood_bag_index(inventory, blood_bag_id):
    """
    Function: Find the index of a blood bag by ID.

    Args:
        inventory: List of blood bag strings.
        blood_bag_id: Blood bag ID to search for.

    Returns:
        The index if found, otherwise -1.
    """
    for i in range(len(inventory)):
        bag_detail = inventory[i].split("-")
        if bag_detail[0] == blood_bag_id:
            return i
    return -1


def display_inventory(inventory):
    """
    Function: Display all blood bags and total volume.

    Args:
        inventory: List of blood bag strings.

    Returns:
        None.
    """
    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    total_volume = 0

    print("--- DANH SÁCH KHO MÁU ---")
    print(f"{'Mã Túi':<7} | {'Người Hiến':<15} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | Ngày Hết Hạn")
    print("-" * 62)

    for i in range(len(inventory)):
        bag_detail = inventory[i].split("-")
        total_volume += int(bag_detail[3])

        print(f"{bag_detail[0]:<7} | {bag_detail[1]:<15} | {bag_detail[2]:<8} | {bag_detail[3]} ml{'':<3} | {bag_detail[4]}")

    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    """
    Function: Add a new blood bag to the inventory.

    Args:
        inventory: List of blood bag strings.

    Returns:
        None.
    """
    print("--- NHẬP TÚI MÁU MỚI ---")

    blood_bag_id = input("Nhập mã túi máu mới: ").strip().upper()

    if blood_bag_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    if find_blood_bag_index(inventory, blood_bag_id) != -1:
        print(f"Lỗi: Mã túi máu {blood_bag_id} đã tồn tại! Vui lòng nhập mã khác.")
        return

    donor_name = input("Nhập tên người hiến: ").strip().title()

    if donor_name == "":
        print("Lỗi: Tên người hiến không được để trống!")
        return

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    volume = input("Nhập thể tích (ml): ").strip()

    if not volume.isdigit() or int(volume) <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    bag_info = [blood_bag_id, donor_name, blood_type, volume, expiry_date]
    new_blood_bag = "-".join(bag_info)

    inventory.append(new_blood_bag)

    print(f"Thành công: Đã nhập túi máu {blood_bag_id} vào kho!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu vào list là:")
    print(new_blood_bag)


def update_expiry(inventory):
    """
    Function: Update the expiry date of a blood bag.

    Args:
        inventory: List of blood bag strings.

    Returns:
        None.
    """
    print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    blood_bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

    if blood_bag_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, blood_bag_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {blood_bag_id} trong kho!")
        return

    new_expiry_date = input("Nhập ngày hết hạn mới: ").strip()

    bag_detail = inventory[index].split("-")
    bag_detail[4] = new_expiry_date

    inventory[index] = "-".join(bag_detail)

    print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {blood_bag_id}!")


def remove_blood_bag(inventory):
    """
    Function: Remove a blood bag from the inventory.

    Args:
        inventory: List of blood bag strings.

    Returns:
        None.
    """
    print("--- XUẤT / HỦY TÚI MÁU ---")

    blood_bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if blood_bag_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, blood_bag_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {blood_bag_id} trong kho!")
        return

    inventory.pop(index)

    print(f"Thành công: Đã xuất túi máu {blood_bag_id} khỏi kho!")


def main():
    """
    Function: Run the blood bank management menu.

    Args:
        None.

    Returns:
        None.
    """
    while True:
        print("""
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình 
======================================== 
""")

        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                display_inventory(blood_inventory)
            case "2":
                add_blood_bag(blood_inventory)
            case "3":
                update_expiry(blood_inventory)
            case "4":
                remove_blood_bag(blood_inventory)
            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


if __name__ == "__main__":
    main()

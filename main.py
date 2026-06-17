import re

class MenuItem:
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__base_price = base_price
        self.__is_available = True

    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, value):
        if value > 0:
            self.__base_price = value
        else:
            print("Giá đồ uống phải lớn hơn 0!")

    @property
    def is_available(self):
        return self.__is_available

    def toggle_availability(self):
        self.__is_available = not self.__is_available

    def calculate_selling_price(self):
        return self.__base_price * (1 + MenuItem.service_charge)

    @classmethod
    def update_service_charge(cls, new_rate):
        cls.service_charge = new_rate

    @staticmethod
    def is_valid_item_id(item_code):
        return bool(re.match(r'^[A-Z]{2}\d{2}$', item_code))

# --- Khởi tạo dữ liệu ---
menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000)
]

# --- Vòng lặp điều hướng (Terminal UI) ---
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem thực đơn & Giá niêm yết\n2. Thêm món mới vào menu\n3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
    print("4. Điều chỉnh giá gốc của món\n5. Cập nhật phụ phí dịch vụ toàn hệ thống\n6. Thoát chương trình")
    choice = input("Chọn chức năng (1-6): ")

    if choice == '1':
        print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")
        for i, item in enumerate(menu_db, 1):
            status = "Đang bán" if item.is_available else "HẾT HÀNG"
            price = item.calculate_selling_price()
            print(f"{i}. Mã: {item.item_id} | Tên: {item.item_name:<15} | Trạng thái: {status} | Giá niêm yết: {int(price):,} VNĐ")

    elif choice == '2':
        code = input("Nhập mã món: ")
        if not MenuItem.is_valid_item_id(code):
            print("\nMã món không hợp lệ! Mã món phải gồm 2 chữ cái in hoa và 2 chữ số.")
        elif any(i.item_id == code for i in menu_db):
            print("Mã món đã tồn tại!")
        else:
            name = input("Nhập tên món: ")
            price = float(input("Nhập giá gốc: "))
            menu_db.append(MenuItem(code, name, price))
            print("\nThêm món mới thành công!")

    elif choice == '3':
        code = input("Nhập mã món cần cập nhật: ")
        item = next((i for i in menu_db if i.item_id == code), None)
        if item:
            item.toggle_availability()
            status = "ĐANG BÁN" if item.is_available else "HẾT HÀNG"
            print(f">> Đã cập nhật {item.item_name} thành {status}!")
        else:
            print("Không tìm thấy món.")

    elif choice == '4':
        code = input("Nhập mã món cần đổi giá: ")
        item = next((i for i in menu_db if i.item_id == code), None)
        if item:
            new_price = float(input("Nhập giá tiền mới: "))
            old_price = item.base_price
            item.base_price = new_price
            if item.base_price != old_price:
                print("Cập nhật giá gốc thành công!")
        else:
            print("Không tìm thấy món.")

    elif choice == '5':
        print(f"Phụ phí hiện tại: {MenuItem.service_charge * 100:.0f}%")
        new_rate = float(input("Nhập phụ phí mới (Ví dụ 0.1): "))
        MenuItem.update_service_charge(new_rate)
        print("Cập nhật phụ phí dịch vụ thành công!")

    elif choice == '6':
        print("Cảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
        break
from abc import ABC, abstractmethod
class Product:
    def __init__(self, product_id, name, price, quantity_sold, discount):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""
        self.calculate_revenue()
        self.classify_revenue()
    def calculate_revenue(self):
        self.total_revenue = self.price * self.quantity_sold - self.discount
        if self.total_revenue < 0:
            self.total_revenue = 0
    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"
class ProductManager:
    def __init__(self):
        self.products = []
    def add_product(self):
        add_id = input("Nhập mã sản phẩm muốn thêm: ").strip()

        if not add_id:
            print("Mã sản phẩm không được rỗng!")
            return

        for p in self.products:
            if p.id == add_id:
                print("Mã sản phẩm đã tồn tại!")
                return

        add_name = input("Nhập tên sản phẩm mới: ").strip()

        if not add_name:
            print("Tên sản phẩm không được rỗng!")
            return

        add_price = float(input("Nhập giá bán cho sản phẩm: "))

        if add_price < 0:
            print("Giá bán phải lớn hơn hoặc bằng 0!")
            return

        quantity_sold = int(input("Nhập số lượng sản phẩm đã bán: "))

        if quantity_sold < 0 or quantity_sold > 10000:
            print("Số lượng bán phải nằm trong khoảng từ 0 đến 10000!")
            return

        add_discount = float(input("Nhập giảm giá cho sản phẩm: "))

        if add_discount < 0:
            print("Giảm giá phải lớn hơn hoặc bằng 0!")
            return

        new_product = Product(
            add_id,
            add_name,
            add_price,
            quantity_sold,
            add_discount
        )

        self.products.append(new_product)

        print("Đã thêm sản phẩm thành công!")
    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return
        print("-" * 90)
        print(f"{'ID':<10}{'Tên sản phẩm':<25}{'Giá':<12}{'SL bán':<10}{'Giảm giá':<12}{'Doanh thu':<15}{'Loại'}")
        print("-" * 90)
        for product in self.products:
            print(f"{product.id:<10}"
                  f"{product.name:<25}"
                  f"{product.price:<12.0f}"
                  f"{product.quantity_sold:<10}"
                  f"{product.discount:<12.0f}"
                  f"{product.total_revenue:<15.0f}"
                  f"{product.revenue_type}")
    def update_product(self):
        update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip()
        found = None
        for product in self.products:
            if product.id == update_id:
                found = product
                break
        if found is None:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return
        update_price = float(input("Nhập giá mới cho sản phẩm: "))
        if update_price < 0:
            print("Giá bán phải lớn hơn hoặc bằng 0!")
            return
        update_quantity_sold = int(input("Nhập số lượng đã bán mới: "))
        if update_quantity_sold < 0 or update_quantity_sold > 10000:
            print("Số lượng bán phải nằm trong khoảng từ 0 đến 10000!")
            return
        update_discount = float(input("Nhập giảm giá mới: "))
        if update_discount < 0:
            print("Giảm giá phải lớn hơn hoặc bằng 0!")
            return
        found.price = update_price
        found.quantity_sold = update_quantity_sold
        found.discount = update_discount
        found.calculate_revenue()
        found.classify_revenue()
        print("Cập nhật sản phẩm thành công!")
    def delete_product(self):
        delete_id = input("Nhập mã sản phẩm cần xóa: ").strip()
        found = None
        for product in self.products:
            if product.id == delete_id:
                found = product
                break
        if found is None:
            print("Không tìm thấy sản phẩm cần xóa!")
            return
        delete_choice = input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").upper()
        if delete_choice == "Y":
            self.products.remove(found)
            print("Xóa sản phẩm thành công!")
        elif delete_choice == "N":
            print("Đã hủy thao tác xóa!")
        else:
            print("Lựa chọn không hợp lệ!")
    def search_product(self):
        keyword = input("Nhập từ khóa tìm kiếm: ").strip().lower()
        found = False
        for product in self.products:
            if keyword in product.name.lower():
                if not found:
                    print("-" * 90)
                    print(f"{'ID':<10}{'Tên sản phẩm':<25}{'Giá':<12}{'SL bán':<10}{'Giảm giá':<12}{'Doanh thu':<15}{'Loại'}")
                    print("-" * 90)
                print(f"{product.id:<10}"
                      f"{product.name:<25}"
                      f"{product.price:<12.0f}"
                      f"{product.quantity_sold:<10}"
                      f"{product.discount:<12.0f}"
                      f"{product.total_revenue:<15.0f}"
                      f"{product.revenue_type}")
                found = True
        if not found:
            print("Không tìm thấy sản phẩm phù hợp!")
    def statistics(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return
        low = 0
        medium = 0
        fairly = 0
        high = 0
        for product in self.products:
            if product.revenue_type == "Thấp":
                low += 1
            elif product.revenue_type == "Trung bình":
                medium += 1
            elif product.revenue_type == "Khá":
                fairly += 1
            elif product.revenue_type == "Cao":
                high += 1
        print("\n===== THỐNG KÊ SẢN PHẨM =====")
        print(f"Thấp       : {low} sản phẩm")
        print(f"Trung bình : {medium} sản phẩm")
        print(f"Khá        : {fairly} sản phẩm")
        print(f"Cao        : {high} sản phẩm")
def print_menu():
    manager = ProductManager()
    while True:
        print("================ MENU ================")
        print("1. Hiển thị danh sách sản phẩm")
        print("2. Thêm sản phẩm mới")
        print("3. Cập nhật sản phẩm")
        print("4. Xóa sản phẩm")
        print("5. Tìm kiếm sản phẩm")
        print("6. Thoát")
        choice = int(input("Nhập lựa chọn của bạn: "))
        if choice == 1:
            manager.show_all()
        elif choice == 2:
            manager.add_product()
        elif choice == 3:
            manager.update_product()
        elif choice == 4:
            manager.delete_product()
        elif choice == 5:
            manager.search_product()
        elif choice == 6:
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
            break
        else:
            print("Lựa chọn không hợp lệ!")
if __name__ == "__main__":
    print_menu()
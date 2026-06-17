class CoffeeOrder:

    # Thuộc tính lớp
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    # Thêm món vào hóa đơn
    def add_item(self, price):

        if price > 0:
            self.__total_amount += price

    # Chỉ cho phép đọc tổng tiền
    @property
    def total_amount(self):
        return self.__total_amount

    # Tính hóa đơn sau VAT
    def calculate_final_bill(self):

        return (
            self.__total_amount
            + self.__total_amount * CoffeeOrder.vat_rate
        )

    # Cập nhật VAT cho toàn bộ hệ thống
    @classmethod
    def update_vat_rate(cls, new_rate):

        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate


# KIỂM CHỨNG HỆ THỐNG

# Tạo hóa đơn cho 2 bàn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món
order_table1.add_item(50000)
order_table2.add_item(30000)

# Không thể sửa trực tiếp thông qua property
try:
    order_table1.total_amount = 0
except AttributeError:
    print("Không thể sửa trực tiếp tổng tiền hóa đơn!")

# Cập nhật VAT cho toàn bộ hệ thống
CoffeeOrder.update_vat_rate(0.08)

# Hiển thị kết quả
print(
    f"Tổng tiền gốc Bàn 1: "
    f"{order_table1.total_amount} VNĐ"
)

print(
    f"Tổng tiền Bàn 1 (sau VAT): "
    f"{order_table1.calculate_final_bill()} VNĐ"
)

print(
    f"Thuế VAT đang áp dụng cho Bàn 1: "
    f"{order_table1.vat_rate}"
)

print(
    f"Thuế VAT đang áp dụng cho Bàn 2: "
    f"{order_table2.vat_rate}"
)
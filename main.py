# (1) PHÂN TÍCH LỖI - CODE REVIEW
# -------------------------------------------------
# Lỗi AttributeError ở dòng print(f"Chiến binh {w1.name}...")
# Nguyên nhân: Trong __init__ của Warrior, lập trình viên không gọi super().__init__(...)
# => Các thuộc tính name, hp, attack_power của lớp cha Character không được khởi tạo.
#
# Cú pháp đúng cần có:
# super().__init__(name, hp, attack_power)
#
# Nếu không dùng super(), có thể gọi trực tiếp:
# Character.__init__(self, name, hp, attack_power)
# (cách này chạy được nhưng không khuyến khích vì thiếu tính linh hoạt).
#
# Sau khi sửa lỗi kế thừa, chương trình sẽ gặp lỗi khác ở dòng if w1 > w2:
# Lỗi này là TypeError: '>' not supported between instances of 'Warrior' and 'Warrior'.
# Nguyên nhân: Python không tự biết cách so sánh hai đối tượng phức tạp bằng dấu >.
#
# Để dấu > hoạt động, cần định nghĩa thêm Dunder method __gt__(self, other).
# Hàm này nhận vào 2 tham số: self và other (đối tượng còn lại).
# Trong hàm, ta sẽ so sánh dựa trên get_total_power().

# (2) SỬA LỖI - REFACTORING
# -------------------------------------------------

# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        # Gọi hàm khởi tạo của lớp cha để kế thừa thuộc tính
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    # Nạp chồng toán tử >
    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()

# --- KỊCH BẢN MATCHMAKING SAU KHI SỬA ---
w1 = Warrior("Arthur", 1000, 150, 50)   # Tổng sức mạnh: 200
w2 = Warrior("Lancelot", 900, 180, 10)  # Tổng sức mạnh: 190

print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")

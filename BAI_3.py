from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        val = other if isinstance(other, (int, float)) else other.get_combat_power()
        return self.get_combat_power() + val

    def __radd__(self, other): # Hỗ trợ khi cộng số trước đối tượng (0 + champion)
        return self.__add__(other)

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()

class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return (self.base_atk * 2) + self.shield_bonus

class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power

# --- QUẢN LÝ HỆ THỐNG ---
champion_pool = {
    "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 250)
}

def show_pool():
    print(f"{'Mã':<7} | {'Tên tướng':<18} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<15} | {'Chiến lực'}")
    print("-" * 100)
    for c in champion_pool.values():
        extra = f"Armor: {c.shield_bonus}" if isinstance(c, Warrior) else f"Mana: {c.ability_power}"
        system = "Warrior" if isinstance(c, Warrior) else "Mage"
        print(f"{c.champion_id:<7} | {c.name:<18} | {system:<8} | {c.base_hp:<5} | {c.base_atk:<5} | {extra:<15} | {int(c.get_combat_power())}")

def main():
    while True:
        print("\n--- RIKKEI RPG MANAGER ---")
        print("1. Hiển thị bể tướng | 2. Thêm tướng | 3. So sánh | 4. Tổng chiến lực đội hình | 5. Thoát")
        choice = input("Chọn: ")
        
        match choice:
            case '1':
                show_pool()
            
            case '2':
                # Logic thêm tướng
                sys_type = input("Chọn hệ (1-Warrior, 2-Mage): ")
                cid = input("Mã tướng: ")
                if cid in champion_pool:
                    print("Lỗi: Mã đã tồn tại!")
                    continue
                name = input("Tên: ")
                hp = int(input("HP: ")); atk = int(input("ATK: "))
                if sys_type == '1':
                    shield = int(input("Armor: "))
                    champion_pool[cid] = Warrior(cid, name, hp, atk, shield)
                else:
                    mana = float(input("Mana: "))
                    champion_pool[cid] = Mage(cid, name, hp, atk, mana)
                print("Thêm thành công!")
            
            case '3':
                # Logic so sánh
                id1 = input("Mã 1: "); id2 = input("Mã 2: ")
                if id1 in champion_pool and id2 in champion_pool:
                    c1, c2 = champion_pool[id1], champion_pool[id2]
                    winner = c1 if c1 > c2 else c2
                    print(f"Kết quả: {winner.name} mạnh hơn!")
                else:
                    print("Mã tướng không hợp lệ!")
            
            case '4':
                # Logic tính tổng
                ids = input("Nhập mã tướng (cách nhau dấu phẩy): ").split(',')
                total = 0
                for champ in ids:
                    champ = champ.strip()
                    if champ in champion_pool:
                        total += champion_pool[i]
                    else:
                        print(f"Mã tướng {champ} không hợp lệ, bỏ qua!")
                print(f"Tổng chiến lực: {int(total)}")
            
            case '5':
                print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
                break
            
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn từ 1-5.")
if __name__ == "__main__":
    main()
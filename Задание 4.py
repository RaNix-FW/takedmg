class Monster:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def take_damage(self, damage):
        self.hp -= damage
        print(f"{self.name} получил {damage} урона. Осталось HP: {self.hp}")

class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

    def use(self, monster):
        print(f"\nПрименяется {self.name} против {monster.name}!")
        monster.take_damage(self.damage) # Вызов без лишних self

# Конкретные виды оружия
class SilverSword(Weapon):
    def __init__(self):
        super().__init__("Серебряный меч", 30)

class HolyWater(Weapon):
    def __init__(self):
        super().__init__("Святая вода", 20)

class CrossbowBolt(Weapon):
    def __init__(self):
        super().__init__("Арбалет с болтом", 25)

class Hunter:
    def __init__(self, name):
        self.__name = name
        self.__hp = 100
        self.__weapons = []

    def get_name(self):
        return self.__name

    def get_hp(self):
        return self.__hp

    def set_hp(self, value):
        if value < 0:
            self.__hp = 0
        else:
            self.__hp = value

    def add_weapon(self, weapon):
        self.__weapons.append(weapon)
        print(f"В инвентарь добавлено: {weapon.name}")

    def show_inventory(self):
        print(f"\nИнвентарь охотника {self.__name}:")
        for i, weapon in enumerate(self.__weapons):
            print(f"{i}. {weapon.name} (Урон: {weapon.damage})")

    def attack(self, weapon_index, monster):
        if 0 <= weapon_index < len(self.__weapons):
            chosen_weapon = self.__weapons[weapon_index]
            chosen_weapon.use(monster)
        else:
            print("Ошибка: Оружия с таким номером нет в инвентаре!")

    def is_alive(self):
        return self.__hp > 0


hero = Hunter("Ван Хельсинг")

hero.add_weapon(SilverSword())
hero.add_weapon(HolyWater())
hero.add_weapon(CrossbowBolt())

hero.show_inventory()

zombie = Monster("Зомби", 100)

hero.attack(0, zombie)
hero.attack(1, zombie)
hero.attack(2, zombie)

print(f"\nИмя героя: {hero.get_name()}")
print(f"Здоровье героя: {hero.get_hp()}")
print(f"Жив ли герой? {hero.is_alive()}")
import random

class Monster:
    def __init__(self, name, hp, dmg):
        self.name = name
        self.hp = hp
        self.dmg = dmg

    def take_damage(self, damage):
        self.hp -= damage

    def attack_hunter(self, hunter):
        hunter.hp -= self.dmg
        print(f"{self.name} атакует охотника и наносит {self.dmg} урона!")

class Zombie(Monster):
    def __init__(self, name):
        super().__init__(name, 120, 10)

    def take_damage(self, damage):
        print(f"{self.name} теряет конечность!")
        super().take_damage(damage)
        print(f"Получено: {damage}. HP: {self.hp}")

class Vampire(Monster):
    def __init__(self, name):
        super().__init__(name, 80, 15)

    def take_damage(self, damage):
        absorbed = 5
        actual_damage = damage - absorbed
        print(f"{self.name} поглощает {absorbed} урона!")
        super().take_damage(actual_damage)
        print(f"Получено: {actual_damage}. HP: {self.hp}")

class Ghost(Monster):
    def __init__(self, name):
        super().__init__(name, 60, 20)

    def take_damage(self, damage):
        if random.random() < 0.3:
            print(f"{self.name} уклонился от удара!")
        else:
            super().take_damage(damage)
            print(f"{self.name} получил {damage} урона. HP: {self.hp}")

class Werewolf(Monster):
    def __init__(self, name):
        super().__init__(name, 100, 25)
        self.is_transformed = False

    def take_damage(self, damage):
        super().take_damage(damage)
        print(f"{self.name} получил {damage} урона. HP: {self.hp}")
        if self.hp < 50 and not self.is_transformed:
            self.is_transformed = True
            print(f"Внимание! При снижении здоровья меньше 50 HP {self.name} трансформируется в огромного волка!")

class Weapon:
    def __init__(self, name):
        self.name = name

    def use(self, monster):
        pass

class SilverSword(Weapon):
    def __init__(self):
        super().__init__("Серебряный меч")
        self.damage = 30

    def use(self, monster):
        print(f"\nОхотник делает взмах: {self.name}")
        monster.take_damage(self.damage)

class HolyWater(Weapon):
    def __init__(self):
        super().__init__("Святая вода")
        self.damage = 20

    def use(self, monster):
        print(f"\nОхотник бросает: {self.name}")
        monster.take_damage(self.damage)

class CrossbowBolt(Weapon):
    def __init__(self):
        super().__init__("Арбалет с болтом")
        self.damage = 25

    def use(self, monster):
        print(f"\nОхотник стреляет: {self.name}")
        monster.take_damage(self.damage)


weapons = [SilverSword(), HolyWater(), CrossbowBolt()]
zombie = Zombie("Зомби")
for w in weapons:
    w.use(zombie)


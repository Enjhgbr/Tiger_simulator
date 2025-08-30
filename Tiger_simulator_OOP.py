import random
import time

class Tiger:
    def __init__(self):
        self.state = "Выследить добычу" #Состояние Тигра
        self.x = 0 #координаты передвижения
        self.y = 0
        self.successful_attack_prob = 0.5 # шанс на удачную атаку, то-есть 50 процентов

    def update_state(self, rabbits): # обновление состояния тигра
        if self.state == "Выследить добычу": # действия, которые проиходят при состоянии "Выследить жертву"
            print("Тигр выслеживает добычу!")
            self.move_randomly()  # случайное передвижение
            if any(self.is_near_rabbit(rabbit) for rabbit in rabbits):  #  проверка на то, есть ли по близости зайцы
                self.state = "Атаковать добычу" # смена состояния при ранее упомянутом условии
        elif self.state == "Атаковать добычу":  #  действия, совершаемые при состоянии "Атаки"
            if random.random() < self.successful_attack_prob: # проверка на то, появился ли шанс на успешную атаку
                print("Тигр успешно атаковал зайца!")

                for rabbit in rabbits: # пробежка по всем зайцам
                    if self.is_near_rabbit(rabbit):
                        rabbit.to_capture()

                self.state = "Бежать домой" # замена состояния на "бежать домой"
            else:
                print("Тигр промахнулся!")
        elif self.state == "Бежать домой": # обнуление координат при условии если состояние равно "бежать домой"
            self.x, self.y = 0, 0

    def move_randomly(self): # рандомное передвижение
        self.x += random.choice([-1, 0, 1])
        self.y += random.choice([-1, 0, 1])
        self.x = max(0, min(self.x, 4))
        self.y = max(0, min(self.y, 4))

    def is_near_rabbit(self, rabbit): # метод для проверки нахождения зайца по близости
        return abs(self.x - rabbit.x) <= 1 and abs(self.y - rabbit.y) <= 1

    def __str__(self): # выведение координат Тигра
        return f"T (тигр): ({self.x}, {self.y})"


class Rabbit:
    def __init__(self, x, y):
        self.x = x # координаты для зайца
        self.y = y
        self.captured = False # пойман ли заяц, если  False - то нет, а если True - то да

    def to_capture(self):
        self.captured = True # смена capture на True

    def __str__(self):
        return f"З (заяц): ({self.x}, {self.y})" # Выведение координат зайца


def field(tiger, rabbits): # выведение поля на экран
    final_ = []
    for i in range(5): # цикл для добавления 5 клеток в строку
        row = []
        for j in range(5): # цикл для копирования строки с 5 клетками 5 раз, тем самым делая поле 5X5
            row.append("0 ")
        final_.append(row)
    final_[tiger.x][tiger.y] = "T " # Добавление тигра на поле
    for rabbit in rabbits:
        if not rabbit.captured:
            final_[rabbit.x][rabbit.y] = "З " # добавление Зайцев на поле
    for row in final_:
        print("".join(row))


def start_game():
    tiger = Tiger()
    rabbit1 = Rabbit(random.randint(1, 4), random.randint(1, 4)) # случайное передвижение 2-ух зайцев
    rabbit2 = Rabbit(random.randint(1, 4), random.randint(1, 4))
    rabbits_list = [rabbit1, rabbit2]

    while tiger.state != "Бежать домой": # работа кода, до тех пор, пока состояние не будет равно "Бежать домой"
        time.sleep(2)
        print(tiger)
        for rabbit in rabbits_list:
            print(rabbit)
            print()
        field(tiger, rabbits_list)
        tiger.update_state(rabbits_list)
    print(tiger)

    for rabbit in rabbits_list:
        print(rabbit)
        print()
    field(tiger, rabbits_list)
    tiger.update_state(rabbits_list)
    print("Тигр вернулся домой")


start_game()

input("Нажмите Enter Для выхода")

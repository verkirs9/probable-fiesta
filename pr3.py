class Rival:
    def __init__(self):
        self.life = 3
    def attack(self):
        print('Ouch')
        self.life -=1
    def checkLife(self):
        if self.life<=0:
            print('You won!')
        else:
            print(self.life)
thanos = Rival()
magneto = Rival()
thanos.attack()
thanos.attack()
thanos.attack()
thanos.checkLife()
magneto.checkLife()

import datetime
x = datetime.datetime.now()
print(x.year,x.month,x.day)

from datetime import date as d
birthday = d(2017, 6, 1)
print(birthday)

class SoyuzDocking:
    def __init__(self):
        self.distance = 200 # Расстояние до "Салют 7" в метрах
        self.speed = 50 # Скорость к "Салют 7" в м/с
        self.fuel = 100 # Количество топлива
    def perform_burn(self, burn_amount):
        self.speed = max(self.speed - burn_amount, 0)
        self.fuel = max(self.fuel - burn_amount, 0)
    def update_distance(self):
        self.distance = max(self.distance - self.speed, 0)
    def has_docked(self):
        return self.distance <= 0
docking_sequence = SoyuzDocking()
print('Добро пожаловать в симуляцию стыковки Союз Т-6!')
print('Ваша миссия – стыковка со станцией Салют-7.') 
print('Вы можете управлять скоростью космического корабля сжигая топливо.')
print('Каждая единица сожженного топлива замедляет космический корабль на 1 м/с.')
print('Удачи экипажу!\n')
while not docking_sequence.has_docked():
    print(f'Расстояние до Салют-7: {docking_sequence.distance} метров')
    print(f'Скорость: {docking_sequence.speed} м/с')
    print(f'Топливо: {docking_sequence.fuel} кг')
    if docking_sequence.fuel <= 0:
        print('Кончилось топливо!')
        break
    if docking_sequence.distance<11:
        autopilot = input('До станции Салют-7 осталось менее 11 метров. Активировать режим автопилота для автоматической стыковки? (да/нет):')
        if autopilot.lower() == 'да':
            print('Автопилот активирован.')
            break
    burn_amount = input('Сколько сжечь топлива для снижения скорости: ')
    burn_amount = int(burn_amount)
    docking_sequence.perform_burn(burn_amount)
    docking_sequence.update_distance()
if docking_sequence.distance<=11 and docking_sequence.speed<=docking_sequence.distance:
    print('Стыковка подтверждена. Поздравляем экипаж!')
else:
    print('Миссия провалена. Союз Т-6 не смог состыковаться с Салют-7.')

def openCinema():
        print('Кинотеатр открыт')
class Cinema:
    def __init__(self,name):
        self._name=name
    @property
    def Name(self):
        return self._name
    @Name.setter
    def Name(self,name):
        self._name=name
    def AddSchedule(self,movie,room,time):
        if isinstance(movie,Movie) and isinstance(room,Room):
            print(f'{movie.name} в {room.name} в {time}')
    def schedule(self,movie):
        movie.playMovie()
class Room:
    def __init__(self,name,capacity):
        self._name=name
        self.capacity=capacity
    @property
    def name(self):
        return self._name
    @name.setter
    def Name(self,value):
        self._name=value
class Ticket:
    def __init__(self,movie,seat):
        self.movie=movie
        self.seat=seat
    def info(self):
        return f'Билет для {self.movie.name}, {self.seat}'
class VipTicket(Ticket):
    def __init__(self, movie, seat):
        super().__init__(movie, seat)
        self.vipaccess=True
    def info(self):
            return f'VIP билет для {self.movie},{self.seat}'
class Movie:
    def __init__(self,name,lenght):
        self.name=name
        self.lenght=lenght
    def playMovie(self):
        print(f'{self.name} играет')
p=Cinema('kino')
m=Movie('film1',230)
r=Room('b2',100)
t=Ticket(m,'b10')
print(p.Name)
openCinema()
print(t.info())
p.AddSchedule(m,r,'1300')
m.playMovie()
p.Name='kinoteatr'
print(p.Name)
    
    
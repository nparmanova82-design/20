# OOP Bo‘yicha 20 ta Amaliy Masala
# 1. Car klassi yaratilsin: model va yil qabul qilsin, ma’lumot chiqaruvchi metod yozilsin.
# 2. Student klassi: ism va yosh qabul qilsin, obyekt qiymatlarini chiqaring.
# 3. Rectangle klassi: uzunlik va kenglik olsin, area() maydonni qaytarsin.
# 4. Phone klassi: model va xotira qabul qilsin, konstruktor “Telefon yaratildi” deb chiqarsin.
# 5. BankAccount klassi: balans olsin, construktor “Hisob ochildi” deb chiqarsin.
# 6. Store klassi: class atributi tax=12, obyekt atributlari nomi va mahsulotlar soni.
# 7. School klassi: class atributi country='Uzbekistan', obyekt atributlari nomi va o‘quvchilar soni.
# 8. Worker klassi: class atributi company, obyekt atributlari ism va lavozim.
# 9. Car klassi: class atributi count=0, har yangi obyekt countni +1 qilsin.
# 10. University klassi: class atributi max_students=1000, obyekt atributlari talaba nomi va yo‘nalishi.
# 11. MathOp klassi: multiply(a, b=1) metodi yozilsin.
# 12. Employee klassi: update_salary(percent=10) metodi bo‘lsin.
# 13. User klassi: ban(reason='unknown') metodi bo‘lsin.
# 14. Temperature klassi: increase(value=1) bilan harorat oshirilsin.
# 15. Calculator klassi: add(a, b=0) metodi yozilsin.
# 16. Bus klassi: class atributi max_seats=50, add_passenger(count=1) metodi yozilsin.
# 17. Restaurant klassi: class atributi service_fee=5, order(price, fee=service_fee) metodi yozilsin.
# 18. Computer klassi: class atributi default_os='Linux', obyekt os agar berilmasa default bo‘lsin.
# 19. Team klassi: class atributi max_players=11, add_player(name, role='player') metodi yozilsin.
# 20. Library klassi: class atributi default_limit=3, add_book(name, limit=default_limit) metodi bilan limit tekshirilsin.

class Car:
    def init(self,brand,model,color,year=2012):
        self.brand=brand
        self.model=model
        self.color=color
        self.year=year
    
    def qol(self, owner='Islombek'):
        return f'Salom, {self.model} mashina egasi {owner}'
car1=Car("GM","Malibu","Qora",2022)
print(car1.brand,car1.model,car1.color,car1.year)
car2=Car("GM","Jentra","Oq")
print(car2.brand,car2.model,car2.color,car2.year)
#2
class Student:
    
    school = "najot talim"

    def __init__(self, name, age, course):
        self.name=name
        self.age=age
        self.course=course

    def student_info(self):
        return (f"ism {self.name}\n"
                f"yosh {self.age}\n"
                f"kurs {self.course}\n"
                f"oquv Joyi {Student.school}")


student1 = Student("Islombek", 13, "IT")
print(student1.student_info())
print("\nkurs ozgartirildi\n")
student1.course = "backend shu yilda"


print(student1.student_info())  
#3
class Rectangle:
    def __init__(self, uzunlik, kenglik):
        self.uzunlik = uzunlik
        self.kenglik = kenglik

    def maydon(self):
        return self.uzunlik * self.kenglik

tortburchak = Rectangle(5, 3)
print("Maydon:", tortburchak.maydon())
#4
class Phone:
    generation=5
    def __init__(self,brand,model,xotira):
        self.brand=brand
        self.model=model
        self.xotira=xotira
phone1=Phone("Telefon yaratildi")
print(phone1.brand)
print(phone1.model) 
print(phone1.xotira)
print(Phone.generation)
#5
class BankAccount:
    def __init__(self, balans=0):
        self.balans=balans
        print("Hisob Ochildi")

    def deposit(self, summa):
        self.balans+=summa

    def withdraw(self, summa):
        if summa <= self.balans:
            self.balans -= summa
        else:
            print("Yetarli pul yoq")
account=BankAccount(10000)
print("Balans:", account.balans)
#6
class Store:
    tax=12
    def init(self,kiwi,ananas):
        self.kiwi=kiwi
        self.ananas=ananas
store1=Store(4,5)
print(Store.tax, store1.kiwi, store1.ananas)
#7
class School:
    country="Uzbekistan"

    def __init__(self, nomi, oquvchilar_soni):
        self.nomi=nomi
        self.oquvchilar_soni=oquvchilar_soni

school1=School("127-maktab", 3000)
print(school1.nomi, school1.oquvchilar_soni, School.country)
#8
class Worker:
    company="IskooComp"
    def __init__(self, ism, lavozim):
        self.ism=ism
        self.lavozim=lavozim
    
worker1=Worker("Islombek", "IT oquvchisi")
print(worker1.ism, worker1.lavozim, Worker.company)
#9
class Car:
    count = 0
    def __init__(self, model):
        self.model=model
        Car.count += 1 

car3=Car("Malibu")
car4=Car("Jentra")
print("Moshinalar Soni:", Car.count)
#10
class University:
    max_students=1000
    def __init__(self, talaba_nomi, yonalish ):
        self.talaba_nomi=talaba_nomi
        self.yonalish=yonalish
    
student2 = University("Islombek", "IT")
print(student2.talaba_nomi, student2.yonalish, University.max_students)

#11

#13
class User:
    def __init__(self, ism):
        self.ism=ism
        self.banned=False
        self.reason=None

    def ban(self, reason="Unknown"):
        self.banned=True
        self.reason=reason
        print(f"{self.ism} bloklandi. Sabab: {reason}")

#14
class Temperature:
    def __init__(self, degree=20):
        self.degree=degree

    def increase(self, value=1):
        self.degree += value

#15
class Calculator:
    def add(self, a, b=0):
        return a+b
    
#16
class bus:
    max_seats=50
    def __init__(self):
        self.passenger=0

    def add_passenger(self, count=1):
        if self.passenger+count <= bus.max_seats:
            self.passenger+=count
        else:
            print("Joy yetarli emas!")

#17
class resturant:
    servise_fee = 5

    def order(self, price, fee=servise_fee):
        return price + fee
    
#18

    

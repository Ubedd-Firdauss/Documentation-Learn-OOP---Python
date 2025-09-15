# Python classes are like blueprints for creating objects.
# They encapsulate data for the object and methods to manipulate that data.
#--------------------------------------------------------
#Programming paradigma 
#1. Procedural Programming
#di eksekusi secara berurutan (basic basic python)
#2. Object-Oriented Programming (OOP)
#dieksekusi berdasarkan perintah penggunaan (tidak seperti diatas)
#-----------------------------------------------------------
#Kerangka kerja OOP :
#1. Class : template/blueprint untuk membuat object
#2. Object : instance dari class
#3. Attributes : variabel yang menyimpan data pada class
#4. Methods : fungsi yang mendefinisikan perilaku dari class
#5. Inheritance : kemampuan untuk membuat class baru berdasarkan class yang sudah ada
#6. Encapsulation : pembungkusan data dan metode dalam satu unit (class)
#7. Polymorphism : kemampuan untuk menggunakan metode yang sama pada objek yang berbeda
#-----------------------------------------------------------
#1. definisikan constructor + isi constructor
#2. buat objek dari class
#3. panggil pake fungsi/methods
#4. print
#------------------------------------------------------------
#Kesimpulan sederhana:
#Constructor: otomatis sekali saat objek dibuat.
#Method: dieksekusi sesuai panggilan
#Print: cuma buat nampilin hasil di layar.

print("===========OOP (Object Oriented Programming) PART 1===========")
print("===========classes and objects===========")
class character: #pengumpulan dari beberapa variabel dan fungsi/template
    def __init__(self, name, health, attack, defense, damage, speed, armor): # Konstruktor(pembangun) utk Atribut dari object
    #instance variables (atribut dari object)
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        self.damage = damage
        self.speed = speed
        self.armor = armor
    def introduce(self):
        print(f"Hello, my name is {self.name}. I have {self.health} health, {self.attack} attack, {self.defense} defense, {self.damage} damage, and {self.speed} speed.")
    def attack_enemy(self, enemy,):
        print(f"{self.name} attacks {enemy.name} for {self.damage} damage!")
        enemy.health -= self.damage
        print(f"{enemy.name}'s health is now {enemy.health}.")
    def double_damage(self):
        return self.damage * 2
    def level_up(self):
        self.health += 10
        self.attack += 5
        self.defense += 3
        self.damage += 2
        self.speed += 1
    def minus_health(self, amount):
        self.health -= amount
    def getHealth(self):
        return self.health
    def getSpeed(self):  
        self.speed += 1
        print(f"{self.name}'s speed increased to {self.speed}")
    def perkenalanKedua(self):
        print(f'Hello Kondisi Nyawa Ku Sekarang {self.health}, Tapi Aku memperoleh nyawa tambahan {self.getHealth()}')
    #METHODS void function :
    #1. ARGUMENTS
    #2. RETURN VALUE
    #3. NO ARGUMENTS
#OBJECTS
warrior = character("Warrior", 100, 20, 15, 25, 10, 100)
ninja = character("Ninja", 80, 25, 10, 30, 15, 200)

# TESTING/EXCECUTION
print("Character Details:")
warrior.introduce()
ninja.introduce()
print("=======================================")

print("Warrior's Health Details:")
print("Warrior's Health:", warrior.health)
print("Ninja's Health Details:")
print("Ninja's Health:", ninja.health)

print('=======================================')
print("Warrior Attacks Ninja:")
warrior.attack_enemy(ninja)

print('=========================================')
print("Methods in Action:")
ninja.double_damage()
warrior.level_up()
ninja.getSpeed()
print("Warrior's Level Up Health:", warrior.health)
print("Warrior's Double Damage:", ninja.double_damage())

print('==============================================')
print('Kondisi Terbaru Seorang Warrior :')
warrior.perkenalanKedua()
print('==============================================')
print('=========OOP (Object Oriented Programming) END PART 1=========')
print('///////////////////////////////////////////////////////////////')
print("===========OOP (Object Oriented Programming) PART 2===========")
#__dict__ adalah melihat apa saja yang ada dalam objek
class Games:
    def __init__ (self, name, health, attackPower, defensePower):
        self.name = name
        self.health = health
        self.attackPower = attackPower
        self.defensePower = defensePower
    def introduceHero (self): #methods dengan return saja
        return f'Hello My Name Is {self.name}, My Health Is {self.health}, I Have Attack Power {self.attackPower}, and i have defense power {self.defensePower}'
    def attack_musuh (self, musuh): #methods dengan argumen dan return
        return f'{self.name}, Menyerang sebesar {self.attackPower} power attack, kepada {musuh.name}'
        musuh.health -= self.attackPower
moonton = Games("Moonton", 100, 50, 85)
garena = Games("Garena", 200, 100, 50)

print('============== Characters/Hero Details ========================')
print('Introduce My Hero First :', moonton.introduceHero())
print('Introduce My Hero Second :', garena.introduceHero())
print('===============================================================')
print('============== Attack Garena To Moonton =================')
print((garena.attack_musuh(moonton)))

# 1
# class Avto:
#     def __init__(self,madel,yil):
#         self.madel = madel
#         self.yil = yil
#     def get_info(self):
#         return f"Madel-{self.madel}\nyil-{self.yil}"
# class Mersedenz(Avto):
#     def __init__(self, madel, yil,probeg, rang):
#         super().__init__(madel, yil)
#         self.probeg = probeg
#         self.rang = rang
#     def info(self):
#         return f"Madel - {self.madel}\nYili - {self.yil}\nProbegi - {self.probeg}km\nRangi - {self.rang}"
# car = Mersedenz("Cobalt",2025,1000,"Qora")
# print(car.info())
# 2
# class Ota:
#     def __init__(self,yosh,ism):
#         self.yosh = yosh
#         self.ism = ism
#     def info(self):
#         return f"Ismi - {self.ism}\nYoshi - {self.yosh}"
# class Bola(Ota):
#     def __init__(self, yosh, ism,maktab_nomi):
#         super().__init__(yosh, ism)
#         self.maktab_nomi = maktab_nomi
#     def get_info(self):
#         return f"Ismi - {self.ism}\nYoshi - {self.yosh}\nMaktab nomi - {self.maktab_nomi}"
# boy = Bola("Aslbek",11,"To'lqin FM")
# print(boy.get_i
# 3
# class Hayvon:
#     def __init__(self,turi):
#         self.turi = turi
#     def info(self):
#         return f"aAyvon turi - {self.turi}"

# class It(Hayvon):
#     def __init__(self, turi,yoshi):
#         super().__init__(turi)
#         self.yoshi = yoshi
#     def get(self):
#         return f"It yoshi {self.yoshi} va u {self.turi} ga mavjud"
    
# a = It("Sut emizuvchilar",10)
# print(a.get())
# class Mushuk(Hayvon):
#     def __init__(self, turi,yoshi):
#         super().__init__(turi)
#         self.yoshi = yoshi
#     def get(self):
#         return f"Mushuk yoshi {self.yoshi} va u {self.turi} turiga mavjud"
# a = Mushuk("sutemizuvchilar",12)
# print(a.get())
# 4
# class Avto:
#     def __init__(self, marka, model, yil):
#         self.marka = marka
#         self.model = model
#         self.yil = yil
    
#     def info(self):
#         print(f"Avto: {self.marka} {self.model}, Yil: {self.yil}")


# class ElektroAvto(Avto):
#     def __init__(self, marka, model, yil, batareya_quvvati):
#         super().__init__(marka, model, yil)
#         self.batareya_quvvati = batareya_quvvati
    
#     def info(self):
#         print(f"Elektro avto: {self.marka} {self.model}, Yil: {self.yil}")
#         print(f"Batareya quvvati: {self.batareya_quvvati} kWh")
# avto1 = Avto("Toyota", "Camry", 2020)
# avto1.info()
# print()
# elektro1 = ElektroAvto("Tesla", "Model 3", 2023, 75)
# elektro1.info()
# 5
# class Talaba:
#     def __init__(self, ism, familiya, id_raqam):
#         self.ism = ism
#         self.familiya = familiya
#         self.id_raqam = id_raqam
    
#     def tanishish(self):
#         print(f"Men {self.ism} {self.familiya}, ID: {self.id_raqam}")


# class Bakalavr(Talaba):
#     def __init__(self, ism, familiya, id_raqam, kurs):
#         super().__init__(ism, familiya, id_raqam)
#         self.kurs = kurs
#         self.daraja = "Bakalavr"
    
#     def tanishish(self):
#         super().tanishish()
#         print(f"Daraja: {self.daraja}, {self.kurs}-kurs talabasi")


# class Magistr(Talaba):
#     def __init__(self, ism, familiya, id_raqam, ilmiy_ish):
#         super().__init__(ism, familiya, id_raqam)
#         self.ilmiy_ish = ilmiy_ish
#         self.daraja = "Magistr"
    
#     def tanishish(self):
#         super().tanishish()
#         print(f"Daraja: {self.daraja}")
#         print(f"Ilmiy ish mavzusi: {self.ilmiy_ish}")
# bakalavr1 = Bakalavr("Ali", "Valiyev", "B001", 3)
# bakalavr1.tanishish()
# print()
# magistr1 = Magistr("Dilfuza", "Karimova", "M002", "Sun'iy intellekt")
# magistr1.tanishish()
# 6
# class Ustoz:
#     def __init__(self, ism, familiya, tajriba):
#         self.ism = ism
#         self.familiya = familiya
#         self.tajriba = tajriba
    
#     def dars_berish(self):
#         print(f"{self.ism} {self.familiya} dars bermoqda...")
    
#     def malumot(self):
#         print(f"Ustoz: {self.ism} {self.familiya}")
#         print(f"Tajriba: {self.tajriba} yil")


# class InformatikaUstoz(Ustoz):
#     def __init__(self, ism, familiya, tajriba, dasturlash_tillari):
#         super().__init__(ism, familiya, tajriba)
#         self.dasturlash_tillari = dasturlash_tillari
    
#     def dars_berish(self):
#         super().dars_berish()
#         print(f"Dasturlash tillari: {', '.join(self.dasturlash_tillari)}")
    
#     def kod_yozish(self):
#         print(f"{self.ism} kod yozmoqda va o'qitmoqda...")
# info_ustoz = InformatikaUstoz("Bobur", "Tursunov", 5, ["Python", "Java", "C++"])
# info_ustoz.malumot()
# print()
# info_ustoz.dars_berish()
# info_ustoz.kod_yozish()
# 7
# class Texnika:
#     def __init__(self, nomi):
#         self.nomi = nomi
#     def add_info(self):
#         return f"Texnika nomi - {self.nomi}"
# class Kompyuter(Texnika):
#     def __init__(self, nomi,malumotlari):
#         super().__init__(nomi)
#         self.malumotlari = malumotlari
#     def get_info(self):
#         return f"Kompyuter nomi: {self.nomi}\nKompyuter malumotlari: {self.malumotlari}"
# q = Kompyuter("ACER","Xotirasi - 512/8Gb , Ekrani - 1080")
# print(q.get_info())
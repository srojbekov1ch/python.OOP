# 1
# class Talaba:
#     def __init__(self, ism, kurs):
#         self.ism = ism
#         self.kurs = kurs
#     def malumot(self):
#         return f"Talabaning ismi-{self.ism} \n Talabaning kursi-{self.kurs}"
# talaba1 = Talaba("Zafarbek" , 4)
# print(talaba1.malumot())
# 2
# class Mashina:
#     def __init__(self,model,rangi,yili):
#         self.model = model
#         self.rangi = rangi
#         self.yili = yili
#     def malumot(self):
#         return f"Mashina modeli-{self.model} \n Mashina rangi-{self.rangi} \n Mashina yili-{self.yili}"
# mashina = Mashina("Malibu","qora",2025)
# print(mashina.malumot())
# 3
# import math
# class Doira:
#     def __init__(self,radius):
#         self.radius = radius
#     def yuza_hisobla(self):
#         S = math.pi * math.pow(self.radius,2)
#         return f"{self.radius} li doira yuzasi {S} ga teng"
#     def uzunlik_hisobla(self):
#         L = 2 * math.pi * self.radius
#         return f"{self.radius} li doira uzunligi {L}ga teng"
# doira = Doira(10)
# print(doira.yuza_hisobla() , doira.uzunlik_hisobla())
# 4
# class Hisoblsh:
#     def __init__(self,son1,son2):
#         self.son1 = son1
#         self.son2 = son2
#     def Qoshish(self):
#         return f"{self.son1+self.son2}"
#     def Ayirish(self):
#         return f"{self.son1-self.son2}"
#     def Kopaytirish(self):
#         return f"{self.son1*self.son2}"
#     def Bolish(self):
#         return f"{self.son1/self.son2}"
# javob = Hisoblsh(10,10)
# print(javob.Kopaytirish())
# 5
# class Talaba:
#     def __init__(self,baho):
#         self.baho = baho
#     def yangilash(self,yangi_bahosi):
#         self.yangi_bahosi = yangi_bahosi
#         self.baho = self.yangi_bahosi
#     def malumot(self):
#         return f"{self.baho} - talabaning bahosi"
# baho1 = Talaba(4)
# baho1.yangilash(5)
# print(baho1.malumot())
# 7
# class Ishchi:
#     def __init__(self,kun,kunlik,kechki):
#         self.kun = kun
#         self.kunlik = kunlik
#         self.kechki = kechki
#     def narx(self):
#         if self.ish_vaqti==12 and self.kunlik=="kunlika":
#             return f"{self.kun * self.kunlik} - ishchining gunlik oyligi"
#         elif self.ish_vaqti==12 and self.kechki=="kecha":
#             return f"{self.kun * self.kunlik} - ishchining kechgi ishlash oyligi"
# ishchi1 = Ishchi(12 ,30000 ,40000)
# print(ishchi1.narx())
# 11
# class Telefon:
#     def __init__(self,model,nomi,rangi,yili,xotira,kamera,batareya,narx):
#         self.model = model
#         self.nomi = nomi
#         self.rangi = rangi
#         self.yili = yili
#         self.xotira = xotira
#         self.kamera = kamera
#         self.batareya = batareya
#         self.narx = narx
#     def malumot(self):
#         return f"Telefon modeli- {self.model} \n Telefon nomi- {self.nomi} \n Telefon rangi- {self.rangi} \n Telefon yili- {self.yili} \n Telefon xotirasini hajmi- {self.xotira} GB \n Telefon kamera- {self.kamera} MP \n Telefon batareya- {self.batareya} mAh \n Telefon narx- {self.narx} $"
# telefon = Telefon("Samsung","Samsung Gallaxy A55","qora",2023,128,100,5000,300)
# print(telefon.malumot())
# 20.10.2025
# 1
# class Student:
#     def __init__(self,ism,yosh,baho):
#         self.ism = ism
#         self.yosh = yosh
#         self.baho = baho
#     def info(self):
#         return f"Student ismi- {self.ism} \n Student yoshi- {self.yosh} \n Student bahosi- {self.baho}"
# student = Student("Zafarbek",20,5)
# print(student.info())
# 2
# class Avto:
#     def __init__(self,model,rangi,yili):
#         self.model = model
#         self.rangi = rangi
#         self.yili = yili
#     def info(self):
#         return f"Avto modeli- {self.model} \n Avto rangi- {self.rangi} \n Avto yili- {self.yili}"
# avto = Avto("Malibu","qora",2025)
# print(avto.info())
# 3
# class BankHisobi:
#     def __init__(self,balans=0):
#         self.balans = balans
#     def pul_qoshish(self,miqdor):
#         self.balans += miqdor
#         return f"Sizning ballasingizda {self.balans} miqdorda pul bor va yana hisobingizga {self.pul_qoshish} miqdorda pul qo'shildi"
#     def pul_yechish(self,miqdor):
#         self.balans -= miqdor
#         return f"BankHisobi balans- {self.balans}"
#     def get_info(self):
#         return f"Sizning hisob raqaminggizda {self.balans} miqdoeda pul bor"
# bank = BankHisobi(100000)
# print(bank.pul_qoshish(5000))
# print(bank.pul_yechish(2000))
#                                   22.10.2025
# 5
# class Kompaniya:
#     def __init__(self,ismi,Tugilgan_sanasi):
#         self.ismi = ismi
#         self.tugilgan_sanasi = Tugilgan_sanasi
#         self.list = []
#     def add_worker(self):
#         self.jamlanma = self.ismi,self.tugilgan_sanasi
#         self.list.append(self.jamlanma)
#     def get_info(self):
# 6
# class Mashina:
#     def __init__(self,model,tezlik,kopayish,pasayish):
#         self.model = model
#         self.tezlik = tezlik
#         self.kopayish = kopayish
#         self.pasayish = pasayish
#     def tezlikni_oshirish(self):
#         return f"Avtobobil ryusumi {self.model}  tezlik - {self.kopayish} unga {self.tezlik + self.kopayish} km/h tezlik qo'shildi!"
#     def tezlikni_pasaytirish(self):
#         return f"Avtomobil ryusumi {self.model}  tezlik - {self.tezlik}  undan {self.tezlik - self.pasayish} km/h tezlik ayirildi!"
#     def get_info(self):
#         return f"Avtomobil ryusumi {self.model}   Avtomobil tezligi-{self.tezlik}"
# avto1 = Mashina("Malibu",20,10,23)
# print(avto1.get_info())
# print(avto1.tezlikni_oshirish())
# print(avto1.tezlikni_pasaytirish())
# 7
# import time
# class Telefon:
#     def __init__(self,nomi,brendi,batareya):
#         self.nomi = nomi
#         self.brendi = brendi
#         self.batareya = batareya
#     def zaryadla(self):
#         while True:
#             self.batareya+=1
#             time.sleep(3)
#             print(f"Telefoningiz zaryadi {self.batareya}% va u - {()}")
                                                                    # 24.10.2025
# 8
# class Oqituvchi:
#     def __init__(self,ismi,fani,tajriba):
#         self.ismi = ismi
#         self.fani = fani
#         self.tajriba = tajriba
#     def get_info(self):
#         return f"  O'qituvchi ismi - {self.ismi} \n  O'qituvchi {self.fani} fani dan dars beradi \n  O'qituvchi {self.tajriba} , {self.tajriba} sertifikatlarini olgan"
# ustoz = Oqituvchi("Yulduz","Ingliz tili","IELTS")
# print(ustoz.get_info())
# 9
# class Kompyuter:
#     def __init__(self,RAM,HDD,CPU):
#         self.RAM = RAM
#         self.HDD = HDD
#         self.CPU = CPU
#     def info(self):
#         return f" RAM - {self.RAM} \n HDD - {self.HDD} \n CPU - {self.CPU}"
# noutbook = Kompyuter(8,15,1080)
# print(noutbook.info())
# 10
# class Sinf:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.oquvchilar_royhati = []
#     def oquvchi_qoshish(self, ism):
#         self.oquvchilar_royhati.append(ism)
#         return f"{ism} sinfga qoshildi."
#     def royxatni_korish(self):
#         return f"{self.oquvchilar_royhati} sinfidagi oquvchilar:"
# sinf1 = Sinf("8-B")
# sinf1.oquvchi_qoshish("Zafarbek")
# sinf1.oquvchi_qoshish("Umidjon")
# sinf1.oquvchi_qoshish("Bexruz")
# print(sinf1.royxatni_korish())
# ismda harfni aniqlash
# ism = input("Ism: ")
# print(f"Sizning ismingizda {len(set)()} ta harf bor.")
# 11
# class Shaxs:
#     def __init__(self,ism,yosh):
#         self.ism = ism
#         self.yosh = yosh
#     def tanishish(self):
#         return f" Ism-{self.ism} \n yosh-{self.yosh}"
# shaxs = Shaxs("Zafarbek" , 14)
# print(shaxs.tanishish())
# 12
# class Maktab:
#     def __init__(self,sinflar):
#         self.sinflar = sinflar
#         self.royhat = []
#     def sinf_qosh(self):
#         self.royhat.append(self.sinflar)
#         classes = "\n".join(self.royhat)
#         return f"Bu maktabda {classes} - sinf bor"
# m_1 = Maktab("8-B")
# m_1 = Maktab("8-A")
# print(m_1.sinf_qosh())
# 13
# class Kitob:
#     def __init__(self, nom, muallif, sahifa_soni):
#         self.nom = nom
#         self.muallif = muallif
#         self.sahifa_soni = sahifa_soni
    
#     def info(self):
#         return f"Kitob: {self.nom}\nMuallif: {self.muallif}\nSahifalar: {self.sahifa_soni}"
# kitob1 = Kitob("O'tkan kunlar","Abdulla Qahhor",1)
# print(kitob1.info())
# 14
# class Kutubxona:
#     def __init__(self, nom):
#         self.nom = nom
#         self.kitoblar = []
#     def kitob_qoshish(self, kitob):
#         self.kitoblar.append(kitob)
#         print(f"'{kitob.nom}' kutubxonaga qo'shildi")
#     def barcha_kitoblar(self):
#         print(f"\n{self.nom} kutubxonasidagi kitoblar:")
#         for kitob in self.kitoblar:
#             print(f"  - {kitob.info()}")
# 15
# class Mahsulot:
#     def __init__(self, nom, narx, miqdor):
#         self.nom = nom
#         self.narx = narx
#         self.miqdor = miqdor
#     def info(self):
#         return f"{self.nom} - {self.narx} so'm (miqdor: {self.miqdor})"
# class Dokon:
#     def __init__(self, nom):
#         self.nom = nom
#         self.mahsulotlar = []
#     def mahsulot_qoshish(self, mahsulot):
#         self.mahsulotlar.append(mahsulot)
#         print(f"{mahsulot.nom} do'konga qo'shildi")
#     def mahsulotlar_royxati(self):
#         print(f"\n{self.nom} do'konidagi mahsulotlar:")
#         for m in self.mahsulotlar:
#             print(f"  - {m.info()}")
# 16

# 17
# class Uy:
#     def __init__(self, manzil, xonalar_soni):
#         self.manzil = manzil
#         self.xonalar_soni = xonalar_soni
#     def info(self):
#         return f"Uy manzili: {self.manzil}\nXonalar soni: {self.xonalar_soni}"
# uy = Uy("Xorazm,tuproqqal'a tumani,Archa ko'chasi-31",10)
# print(uy.info())
# 18
# class Shaxs:
#     def __init__(self, ism, yosh):
#         self.ism = ism
#         self.yosh = yosh
#     def info(self):
#         return f"Ismi-{self.ism}\nyoshi-{self.yosh}"
# class Oila:
#     def __init__(self, familiya):
#         self.familiya = familiya
#         self.azolar = []
#     def azo_qoshish(self, shaxs):
#         self.azolar.append(shaxs)
#     def oila_info(self):
#         print(f"\n{self.familiya} oilasi:")
#         for azo in self.azolar:
#             print(f"  - {azo.info()}")
# oila = Oila("Karimovlar")
# oila.azo_qoshish(Shaxs("Alisher", 45, "Ota"))
# oila.azo_qoshish(Shaxs("Malika", 40, "Ona"))
# oila.azo_qoshish(Shaxs("Javohir", 18, "O'g'il"))
# oila.oila_info()
# print(oila.azo_qoshish())
# 19
# class Sportchi:
#     def __init__(self, ism, sport_turi, natija):
#         self.ism = ism
#         self.sport_turi = sport_turi
#         self.natija = natija
#     def info(self):
#         return f"Sportchi ismi-{self.ism}\nSportchi turi-{self.sport_turi}\nnatija: {self.natija}"
# odam = Sportchi("Abduvaid","Bo'qs","Jahon chempioni")
# print(odam.info())
# 20
# class Stadion:
#     def __init__(self, nom):
#         self.nom = nom
#         self.sportchilar = []
#     def sportchi_qoshish(self, sportchi):
#         self.sportchilar.append(sportchi)
#     def sportchilar_royxati(self):
#         print(f"\n{self.nom} stadionidagi sportchilar:")
#         for s in self.sportchilar:
#             print(f"  - {s.info()}")
# 21
# class Ishchi:
#     def __init__(self, ism, lavozim, maosh):
#         self.ism = ism
#         self.lavozim = lavozim
#         self.maosh = maosh
#     def info(self):
#         return f"{self.ism} - {self.lavozim} (maosh: {self.maosh} so'm)"
# class Kompaniya:
#     def __init__(self, nom):
#         self.nom = nom
#         self.ishchilar = []
#     def ishchi_qoshish(self, ishchi):
#         self.ishchilar.append(ishchi)
#         print(f"{ishchi.ism} kompaniyaga qabul qilindi")
#     def ishchilar_royxati(self):
#         print(f"\n{self.nom} kompaniyasidagi ishchilar:")
#         for i in self.ishchilar:
#             print(f"  - {i.info()}")
# print("\n" + "=" * 50)
# print("21. KOMPANIYA VA ISHCHILAR")
# print("=" * 50)
# kompaniya = Kompaniya("Uzinfocom")
# kompaniya.ishchi_qoshish(Ishchi("Sardor", "Dasturchi", 8000000))
# kompaniya.ishchi_qoshish(Ishchi("Zilola", "Dizayner", 6000000))
# kompaniya.ishchilar_royxati()
# print("\n" + "=" * 50)
# 22
# class Kino:
#     def __init__(self, nom, janr, davomiylik):
#         self.nom = nom
#         self.janr = janr
#         self.davomiylik = davomiylik
#     def info(self):
#         return f"kino nomi - {self.nom}\nkino janri - {self.janr}\nKino davomiyligi - {self.davomiylik} daqiqa"
# kino = Kino("Porno","Porno metraj",10)
# print(kino.info())
# # 23
# class KinoTeatr:
#     def __init__(self, nom):
#         self.nom = nom
#         self.kinolar = []
#     def kino_qoshish(self, kino):
#         self.kinolar.append(kino)
#     def repertuar(self):
#         print(f"\n{self.nom} kinoteatridagi filmlar:")
#         for k in self.kinolar:
#             print(f"  - {k.info()}")
# print("\n" + "=" * 50)
# print("22-23. KINOTEATR")
# print("=" * 50)
# kinoteatr = KinoTeatr("Amir Temur")
# kinoteatr.kino_qoshish(Kino("Avengers", "Fantastika", 142))
# kinoteatr.kino_qoshish(Kino("Terminator", "Action", 107))
# kinoteatr.repertuar()
# 24
# class Oqituvchi:
#     def __init__(self, ism, fan, tajriba):
#         self.ism = ism
#         self.fan = fan
#         self.tajriba = tajriba
#     def info(self):
#         return f"{self.ism} - {self.fan} fani ({self.tajriba} yil tajriba)"
# class Maktab:
#     def __init__(self, nom, raqam):
#         self.nom = nom
#         self.raqam = raqam
#         self.oqituvchilar = []
#     def oqituvchi_qoshish(self, oqituvchi):
#         self.oqituvchilar.append(oqituvchi)
#     def oqituvchilar_royxati(self):
#         print(f"\n{self.raqam}-maktabdagi o'qituvchilar:")
#         for o in self.oqituvchilar:
#             print(f"  - {o.info()}")
# oqituvchi = Oqituvchi("Yulduz","ingliz tili","IELTS-9")
# print(oqituvchi.info())
# 25
class Fakultet:
    def __init__(self, nom, talabalar_soni):
        self.nom = nom
        self.talabalar_soni = talabalar_soni
    def info(self):
        return f"{self.nom} fakulteti\ntalabalar soni: {self.talabalar_soni})"
class Universitet:
    def __init__(self, nom):
        self.nom = nom
        self.fakultetlar = []
    def fakultet_qoshish(self, fakultet):
        self.fakultetlar.append(fakultet)
    def fakultetlar_royxati(self):
        print(f"\n{self.nom} universitetidagi fakultetlar:")
        for f in self.fakultetlar:
            print(f"  - {f.info()}")
# 26
# class Avto:
#     def __init__(self, marka, model, yil, narx):
#         self.marka = marka
#         self.model = model
#         self.yil = yil
#         self.narx = narx

#     def info(self):
#         return f"{self.marka} {self.model} ({self.yil}-yil) - ${self.narx}"
# class Avtosalon:
#     def __init__(self, nom):
#         self.nom = nom
#         self.avtomobillar = []
#     def avto_qoshish(self, avto):
#         self.avtomobillar.append(avto)
#     def avtolar_royxati(self):
#         print(f"\n{self.nom} avtosalonidagi mashinalar:")
#         for a in self.avtomobillar:
#             print(f"  - {a.info()}")
# 27
# class Shifokor:
#     def __init__(self, ism, mutaxassislik, tajriba):
#         self.ism = ism
#         self.mutaxassislik = mutaxassislik
#         self.tajriba = tajriba
#     def info(self):
#         return f"Dr. {self.ism} - {self.mutaxassislik} ({self.tajriba} yil tajriba)"
# class Kasalxona:
#     def __init__(self, nom):
#         self.nom = nom
#         self.shifokorlar = []
#     def shifokor_qoshish(self, shifokor):
#         self.shifokorlar.append(shifokor)
#     def shifokorlar_royxati(self):
#         print(f"\n{self.nom} kasalxonasidagi shifokorlar:")
#         for s in self.shifokorlar:
#             print(f"  - {s.info()}")
# 28
# class Oyinchi:
#     def __init__(self, ism, level=1, ball=0):
#         self.ism = ism
#         self.level = level
#         self.ball = ball
#     def ball_qoshish(self, qoshimcha_ball):
#         self.ball += qoshimcha_ball
#         if self.ball >= self.level * 100:
#             self.level += 1
#             print(f"{self.ism} {self.level}-levelga ko'tarildi!")
#     def info(self):
#         return f"{self.ism} - Level: {self.level}, Ball: {self.ball}"
# 29
# class Oyin:
#     def __init__(self, nom):
#         self.nom = nom
#         self.oyinchilar = []
#     def oyinchi_qoshish(self, oyinchi):
#         self.oyinchilar.append(oyinchi)
#         print(f"{oyinchi.ism} o'yinga qo'shildi")
#     def reytinglar(self):
#         print(f"\n{self.nom} o'yini reytinglari:")
#         sorted_players = sorted(self.oyinchilar, key=lambda x: x.ball, reverse=True)
#         for i, o in enumerate(sorted_players, 1):
#             print(f"  {i}. {o.info()}")
# # 30. Restoran class
# class Restoran:
#     def __init__(self, nom):
#         self.nom = nom
#         self.taomlar = []
#     def taom_qoshish(self, taom_nomi, narx):
#         self.taomlar.append({"nom": taom_nomi, "narx": narx})
#     def menyu(self):
#         print(f"\n{self.nom} restorani menyusi:")
#         for i, taom in enumerate(self.taomlar, 1):
#             print(f"  {i}. {taom['nom']} - {taom['narx']} so'm")
# # ===== MISOLLAR =====
# if __name__ == "__main__":
#     print("=" * 50)
#     print("13-14. KUTUBXONA VA KITOBLAR")
#     print("=" * 50)
#     kutubxona = Kutubxona("Alisher Navoiy kutubxonasi")
#     kitob1 = Kitob("O'tkan kunlar", "Abdulla Qodiriy", 400)
#     kitob2 = Kitob("Mehrobdan chayon", "Abdulla Qahhor", 320)
#     kutubxona.kitob_qoshish(kitob1)
#     kutubxona.kitob_qoshish(kitob2)
#     kutubxona.barcha_kitoblar()
    
#     print("\n" + "=" * 50)
#     print("15. DO'KON VA MAHSULOTLAR")
#     print("=" * 50)
#     dokon = Dokon("Korzinka")
#     dokon.mahsulot_qoshish(Mahsulot("Non", 3000, 50))
#     dokon.mahsulot_qoshish(Mahsulot("Sut", 12000, 30))
#     dokon.mahsulotlar_royxati()
    
#     print("\n" + "=" * 50)
#     print("16. HAYVONLAR")
#     print("=" * 50)
#     it = Hayvon("Rex", "It")
#     mushuk = Hayvon("Murka", "Mushuk")
#     print(it.ovoz_chiqarish())
#     print(mushuk.ovoz_chiqarish())
    
#     print("\n" + "=" * 50)
#     print("17. UY MA'LUMOTLARI")
#     print("=" * 50)
#     uy = Uy("Toshkent sh., Yunusobod tumani, 5-mavze", 4)
#     print(uy.info())
    
#     print("\n" + "=" * 50)
#     print("18. OILA")
#     print("=" * 50)
#     oila = Oila("Karimovlar")
#     oila.azo_qoshish(Shaxs("Alisher", 45, "Ota"))
#     oila.azo_qoshish(Shaxs("Malika", 40, "Ona"))
#     oila.azo_qoshish(Shaxs("Javohir", 18, "O'g'il"))
#     oila.oila_info()
    
#     print("\n" + "=" * 50)
#     print("19-20. STADION VA SPORTCHILAR")
#     print("=" * 50)
#     stadion = Stadion("JAR")
#     stadion.sportchi_qoshish(Sportchi("Eldor Shomurodov", "Futbol", "25 gol"))
#     stadion.sportchi_qoshish(Sportchi("Akmal Paiziev", "Boks", "20 g'alaba"))
#     stadion.sportchilar_royxati()
    
#     print("\n" + "=" * 50)
#     print("21. KOMPANIYA VA ISHCHILAR")
#     print("=" * 50)
#     kompaniya = Kompaniya("Uzinfocom")
#     kompaniya.ishchi_qoshish(Ishchi("Sardor", "Dasturchi", 8000000))
#     kompaniya.ishchi_qoshish(Ishchi("Zilola", "Dizayner", 6000000))
#     kompaniya.ishchilar_royxati()
    
#     print("\n" + "=" * 50)
#     print("22-23. KINOTEATR")
#     print("=" * 50)
#     kinoteatr = KinoTeatr("Amir Temur")
#     kinoteatr.kino_qoshish(Kino("Avengers", "Fantastika", 142))
#     kinoteatr.kino_qoshish(Kino("Terminator", "Action", 107))
#     kinoteatr.repertuar()
    
#     print("\n" + "=" * 50)
#     print("28-29. O'YIN VA O'YINCHILAR")
#     print("=" * 50)
#     oyin = Oyin("Legends Battle")
#     oyinchi1 = Oyinchi("Player1", 1, 0)
#     oyinchi2 = Oyinchi("Player2", 1, 0)
#     oyin.oyinchi_qoshish(oyinchi1)
#     oyin.oyinchi_qoshish(oyinchi2)
    
#     oyinchi1.ball_qoshish(150)
#     oyinchi2.ball_qoshish(80)
#     oyin.reytinglar()
    
#     print("\n" + "=" * 50)
#     print("30. RESTORAN")
#     print("=" * 50)
#     restoran = Restoran("Osh Markazi")
#     restoran.taom_qoshish("Osh", 25000)
#     restoran.taom_qoshish("Lag'mon", 22000)
#     restoran.taom_qoshish("Manti", 18000)
#     restoran.menyu()
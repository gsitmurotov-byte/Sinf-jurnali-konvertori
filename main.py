import csv
import json


# O'quvchi klassi
class Oquvchi:
    def __init__(self, ism):
        self.ism = ism
        self.baholar = {}

    def baho_qoshish(self, fan, baho):
        self.baholar[fan] = int(baho)

    def ortacha_baho(self):
        if len(self.baholar) == 0:
            return 0
        return sum(self.baholar.values()) / len(self.baholar)


# Sinf jurnali klassi
class SinfJurnali:
    def __init__(self):
        self.oquvchilar = {}

    def oquvchi_qoshish(self, oquvchi):
        self.oquvchilar[oquvchi.ism] = oquvchi

    # CSV fayldan o'qish
    def csv_oqish(self, fayl_nomi):
        self.oquvchilar = {}

        with open(fayl_nomi, "r", encoding="utf-8") as fayl:
            oqish = csv.DictReader(fayl)

            for qator in oqish:
                ism = qator["Ism"]
                fan = qator["Fan"]
                baho = int(qator["Baho"])

                if ism not in self.oquvchilar:
                    self.oquvchilar[ism] = Oquvchi(ism)

                self.oquvchilar[ism].baho_qoshish(fan, baho)

        print("CSV fayldan ma'lumotlar o'qildi!")

    # JSON faylga saqlash
    def json_saqlash(self, fayl_nomi):
        malumot = []

        for o in self.oquvchilar.values():
            malumot.append({
                "ism": o.ism,
                "baholar": o.baholar,
                "ortacha": round(o.ortacha_baho(), 2)
            })

        with open(fayl_nomi, "w", encoding="utf-8") as fayl:
            json.dump(malumot, fayl, ensure_ascii=False, indent=4)

        print("JSON fayl yaratildi!")

    # JSON fayldan o'qish
    def json_oqish(self, fayl_nomi):
        self.oquvchilar = {}

        with open(fayl_nomi, "r", encoding="utf-8") as fayl:
            malumot = json.load(fayl)

        for qator in malumot:
            o = Oquvchi(qator["ism"])

            for fan, baho in qator["baholar"].items():
                o.baho_qoshish(fan, baho)

            self.oquvchi_qoshish(o)

        print("JSON fayldan ma'lumotlar o'qildi!")

    # CSV faylga qayta saqlash
    def csv_saqlash(self, fayl_nomi):
        with open(fayl_nomi, "w", newline="", encoding="utf-8") as fayl:
            yozish = csv.writer(fayl)

            yozish.writerow(["Ism", "Fan", "Baho"])

            for o in self.oquvchilar.values():
                for fan, baho in o.baholar.items():
                    yozish.writerow([o.ism, fan, baho])

        print("CSV fayl yaratildi!")

    # Jurnalni ekranga chiqarish
    def chiqarish(self):
        print("\n====== SINF JURNALI ======")

        for o in self.oquvchilar.values():
            print("\nO'quvchi:", o.ism)

            for fan, baho in o.baholar.items():
                print(fan, ":", baho)

            print("O'rtacha baho:",
                  round(o.ortacha_baho(), 2))


# Dastur boshlanishi

# Namuna uchun CSV fayl yaratish
with open("jurnal.csv", "w", newline="", encoding="utf-8") as fayl:
    yozish = csv.writer(fayl)

    yozish.writerow(["Ism", "Fan", "Baho"])

    ismlar = [
        "Kamola", "Shabnam", "Lobar", "Zarnigor",
        "Dilbar", "Zulayho", "Sevinch", "Chinora"
    ]

    baholar = [
        [5, 4, 5],
        [4, 5, 5],
        [5, 5, 4],
        [5, 4, 4],
        [4, 4, 5],
        [5, 5, 5],
        [4, 5, 4],
        [5, 4, 5]
    ]

    fanlar = ["Matematika", "Ingliz tili", "Ona tili"]

    for ism, baholar_royxati in zip(ismlar, baholar):
        for fan, baho in zip(fanlar, baholar_royxati):
            yozish.writerow([ism, fan, baho])


# CSV dan JSON ga o'tkazish
jurnal = SinfJurnali()

jurnal.csv_oqish("jurnal.csv")
jurnal.chiqarish()
jurnal.json_saqlash("jurnal.json")

# JSON dan CSV ga qayta o'tkazish
yangi_jurnal = SinfJurnali()

yangi_jurnal.json_oqish("jurnal.json")
yangi_jurnal.csv_saqlash("jurnal_qayta.csv")

print("\nBarcha ishlar muvaffaqiyatli bajarildi!")

  

#24
class Talaba:
    def __init__(self, ism):
        self.ism = ism

    def oqish(self):
        print("O'qimoq", end=" ")


class ITtalaba(Talaba):
    def oqish(self):
        super().oqish()
        print(", Dasturlash o‘qimoqda")


t1 = Talaba("Ali")
i1 = ITtalaba("Vali")

t1.oqish()
i1.oqish()


#25
class Shahar:
    def __init__(self, nomi):
        self.nomi = nomi

    def info(self):
        print("Shahar mavjud", end=" ")


class Poytaxt(Shahar):
    def info(self):
        super().info()
        print(", Bu poytaxt")


s1 = Shahar("Urganch")
p1 = Poytaxt("Toshkent")

s1.info()
p1.info()

# 9-m
class Kompyuter:
    def __init__(self, nomi):
        self.nomi = nomi

    def yoqish(self):
        print("Yoqildi")


class Noutbuk(Kompyuter):
    def yoqish(self):
        super().yoqish()
        print("Noutbuk ishga tushdi")

n1 = Noutbuk("HP")
n2 = Noutbuk("Dell")

n1.yoqish()
print("----")
n2.yoqish()

# 10-m
class Ustoz:
    def __init__(self, ism):
        self.ism = ism

    def dars(self):
        print("Dars o‘tmoqda", end=" ")


class MatematikaUstoz(Ustoz):
    def dars(self):
        super().dars()
        print("Matematika darsi")

m = MatematikaUstoz("Ali")
m.dars()

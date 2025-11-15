# Bosqich 7: OOP (Object-Oriented Programming) - Kengaytirilgan

## Vazifa 7.1: Bank Hisob Klassi

**Vazifa:**
Bank hisob klassi yozing. Foydalanuvchi:
- Hisob yaratish (ism, boshlang'ich balans)
- Pul yechish (withdraw)
- Pul qo'yish (deposit)
- Balansni ko'rish
- Tranzaksiyalar tarixini ko'rish

**Talablar:**
- `__init__` - hisob yaratish
- `deposit(amount)` - pul qo'yish
- `withdraw(amount)` - pul yechish (balans yetarli bo'lishi kerak)
- `get_balance()` - balansni ko'rish
- `get_history()` - tranzaksiyalar tarixi
- `__str__` - hisob haqida ma'lumot

**Misol:**
```python
hisob = BankHisob("Ali", 100000)
hisob.deposit(50000)
hisob.withdraw(30000)
print(hisob.get_balance())  # 120000
print(hisob.get_history())
```

---

## Vazifa 7.2: Transport Klasslari (Meros)

**Vazifa:**
Transport klasslari yozing. Asosiy `Transport` klassi va uning vorislari:
- `Mashina` - tezlik, yoqilg'i
- `Velosiped` - pedal tezligi
- `Avtobus` - yo'lovchilar soni

**Talablar:**
- Asosiy `Transport` klassi (nom, tezlik)
- `Mashina` - `Transport` dan meros oladi
- `Velosiped` - `Transport` dan meros oladi
- `Avtobus` - `Transport` dan meros oladi
- Har bir klassda `harakat()` metodi (har xil xabar)

**Misol:**
```python
mashina = Mashina("Toyota", 120, "Benzin")
velosiped = Velosiped("BMX", 20, 5)
avtobus = Avtobus("Isuzu", 80, 40)

mashina.harakat()  # "Toyota 120 km/h tezlikda harakatlanmoqda"
velosiped.harakat()  # "BMX 5 marta pedal bosilmoqda"
```

---

## Vazifa 7.3: Shaxs Klasslari (Polimorfizm)

**Vazifa:**
Shaxs klasslari yozing. Asosiy `Shaxs` klassi va vorislari:
- `Talaba` - o'qish, ball
- `O'qituvchi` - o'qitish, fan
- `Xodim` - ish, maosh

**Talablar:**
- Asosiy `Shaxs` klassi (ism, yosh)
- `Talaba`, `O'qituvchi`, `Xodim` - `Shaxs` dan meros oladi
- Har bir klassda `ma_lumot()` metodi (polimorfizm)
- `__str__` metodi har bir klassda

**Misol:**
```python
talaba = Talaba("Ali", 20, "Informatika", 85)
oqituvchi = O'qituvchi("Vali", 35, "Matematika")
xodim = Xodim("Hasan", 28, "Dasturchi", 5000000)

for shaxs in [talaba, oqituvchi, xodim]:
    print(shaxs.ma_lumot())  # Har biri o'z xabarini ko'rsatadi
```

---

## Vazifa 7.4: Do'kon Boshqaruv Tizimi (To'liq OOP)

**Vazifa:**
Do'kon boshqaruv tizimi yozing:
- `Mahsulot` klassi (nom, narx, miqdor)
- `Do'kon` klassi (mahsulotlar ro'yxati)
- `Xaridor` klassi (savatcha, balans)
- `Buyurtma` klassi (xaridor, mahsulotlar)

**Talablar:**
- `Mahsulot` - nom, narx, miqdor
- `Do'kon` - mahsulotlar qo'shish, qidirish, ko'rish
- `Xaridor` - savatchaga qo'shish, balans tekshirish
- `Buyurtma` - buyurtma yaratish, hisob-kitob

**Misol:**
```python
do'kon = Do'kon()
do'kon.mahsulot_qosh("Olma", 10000, 50)
do'kon.mahsulot_qosh("Banan", 15000, 30)

xaridor = Xaridor("Ali", 100000)
xaridor.savatchaga_qosh("Olma", 5, do'kon)
xaridor.savatchaga_qosh("Banan", 3, do'kon)

buyurtma = Buyurtma(xaridor, do'kon)
buyurtma.yaratish()
```

---

## Qanday ishlaymiz?

1. **Siz vazifani tanlaysiz** (7.1, 7.2, 7.3, 7.4)
2. **Kod yozasiz** - `vazifa_7_X.py` nomida
3. **Men tekshiraman** - kodni ko'rib, tuzatishlar va yaxshilashlar taklif qilaman
4. **Yaxshilaymiz** - birgalikda kodni yaxshilaymiz

**Boshlash uchun:** Vazifa 7.1 dan boshlang! 🚀


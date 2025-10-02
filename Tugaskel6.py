import random

pilihan = ["batu", "gunting", "kertas"]

print("=== Game Suit Sederhana ===")
print("Pilih salah satu: batu / gunting / kertas")
manusia = input("Pilihan kamu: ").lower()
komputer = random.choice(pilihan)

print(f"Komputer memilih: {komputer}")

if manusia == komputer:
    print("Hasil: Seri!")
elif (manusia == "batu" and komputer == "gunting") or \
     (manusia == "gunting" and komputer == "kertas") or \
     (manusia == "kertas" and komputer == "batu"):
    print("Hasil: Kamu Menang!")
else:
    print("Hasil: Kamu Kalah!")
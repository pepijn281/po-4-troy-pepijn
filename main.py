tafel = int(input("Welke tafel wil je zien? "))

if tafel > 10:
    print("Dit getal is groter dan 10")
elif tafel < 1:
    print("Dit getal is kleiner dan 1")

for i in range(1, 31):
    print(i, "x", tafel, "=", i * tafel)

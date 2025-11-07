import random

droga = random.randint(1,1000)
cenaPaliwa = float(input("Podaj aktualną cenę paliwa: "))
spalanie = float(input("Podaj średnie spalanie: "))

zużycie = droga * spalanie/100
koszt = zużycie * cenaPaliwa

print(f'Wylosowana droga to {droga}km. Przewidywane zużycie paliwa: {zużycie}l, koszt: {koszt}zł')
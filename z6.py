droga = float(input("Podaj ilość przejechanych kilometrów"))
spalanie = float(input("Podaj średnie spalanie"))
cenaPaliwa = 6.5

zużycie = droga * spalanie/100
koszt = zużycie * cenaPaliwa

print(f'Przewidywane zużycie paliwa: {zużycie}l, koszt: {koszt}zł')
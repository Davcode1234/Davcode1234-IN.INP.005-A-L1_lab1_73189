# A

# Dodawanie liczb
print("1", type(1+2)) 

# dodawanie int + float
print("2", type(1+4.5)) 

# Dzielenie zmiennoprzecinkowe - zwraca float
print("3", type(3/2)) 

#dzielenie zmienno przecinkowe - też zwraca float 2.0
print("4", type(4/2)) 

#dzielenie całkowite - zwraca liczbe całkowitą zaokrągloną w dół --> 1
print("5", type(3//2)) 

#dzielenie całkowite --> -2
print("6", type(-3//2)) 

#reszta z dzielenia
print("7", type(11%2)) 

#potęgowanie --> 1024
print("8", type(2**10)) 

#potęgowanie
print("9", type(8**1/3)) 


# B

#przekształcenie z float na int, do liczby całkowitej
print(int(3.0))

#przekształcenie z int na float, do liczby zmiennoprzecinkowej
print(float(3))

#przekształcenie stringa na float, do liczby zmiennoprzecinkowej
print(float('3'))

#przekształcenie float na string
print(str(12.4))

#typ danych boolean czyli true or false, false mogą być 0, pusty string "", [], {}, w JS mogą być jeszcze np undefinde, NaN czy null
print(bool(0))

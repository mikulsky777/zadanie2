def dodaj(x, y):
    return x + y

def odejmij(x, y):
    return x - y

def pomnoz(x, y):
    return x * y

def podziel(x, y):
    if y == 0:
        return "Blad"
    return x / y

print("--- Prosty Kalkulator ---")
print("Wybierz operacje:")
print("1. Dodawanie")
print("2. Odejmowanie")
print("3. Mnozenie")
print("4. Dzielenie")

while True:
    wybor = input("\nWybierz opcje (1/2/3/4) lub wpisz 'q', aby wyjsc: ")

    if wybor.lower() == 'q':
        print("Zamykanie kalkulatora.")
        break

    if wybor in ('1', '2', '3', '4'):
        try:
            liczba1 = float(input("Podaj pierwsza liczbe: "))
            liczba2 = float(input("Podaj druga liczbe: "))
        except ValueError:
            print("Błąd: Wprowadzono nieprawidlowa wartosc.")
            continue

        if wybor == '1':
            print(f"Wynik: {liczba1} + {liczba2} = {dodaj(liczba1, liczba2)}")
        elif wybor == '2':
            print(f"Wynik: {liczba1} - {liczba2} = {odejmij(liczba1, liczba2)}")
        elif wybor == '3':
            print(f"Wynik: {liczba1} * {liczba2} = {pomnoz(liczba1, liczba2)}")
        elif wybor == '4':
            print(f"Wynik: {liczba1} / {liczba2} = {podziel(liczba1, liczba2)}")
            
    else:
        print("Nieprawidlowy wybor. Wybierz numer od 1 do 4.")
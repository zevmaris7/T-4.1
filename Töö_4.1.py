while True:
    print("Tee valik:")
    print("1. while-tsükkel")
    print("2. while True ja break")
    print("3. for-tsükkel")
    print("4. summa ja keskmine")
    print("5. loendamine ja suurim")
    print("0. Välju")

    valik = input("Vali tegevus: ")

    if valik == "0":
        break

    elif valik == "1":
        # Ül 1. while-tsükkel
        arvud = []  # Loob tühja nimekirja
        x = 0

        while x < 30:
            if x % 2 == 0:
                arvud.append(x)  # Lisab paarisarvu nimekirja
            x += 1

        print("Paarisarvud:")
        print(arvud)  # Väljastab nimekirja

    elif valik == "2":
        # Ül 2. while True ja break
        arvud = []  # Loob tühja nimekirja
        x = 0

        while True:
            if x % 2 == 1:
                arvud.append(x)  # Lisab paaritu arvu nimekirja

            if x == 30:
                break  # Lõpetab tsükli

            x += 1

        print("Paaritud arvud:")
        print(arvud)  # Väljastab nimekirja

    elif valik == "3":
        # Ül 3. for-tsükkel
        arvud = list(range(1, 31, 2))  # Loob paaritute arvude nimekirja

        print("Paaritud arvud:")
        print(arvud)

    elif valik == "4":
        # Ül 4. Summa ja keskmine
        N = int(input("N: "))
        arvud = list(range(1, N + 1))  # Loob arvude nimekirja

        summa = sum(arvud)  # Leiab arvude summa
        keskmine = summa / N  # Leiab keskmise

        print("Summa:", summa)
        print("Keskmine:", keskmine)

    elif valik == "5":
        # Ül 5. Loendamine ja suurim
        arvud = []  # Loob tühja nimekirja

        for i in range(5):
            arv = float(input(f"{i + 1}. arv: "))
            arvud.append(arv)  # Lisab arvu nimekirja

        kogus = 0

        for arv in arvud:
            if arv > 0:
                kogus += 1  # Loendab positiivseid arve

        suurim = max(arvud)  # Leiab suurima arvu

        print("Positiivseid arve:", kogus)
        print("Suurim arv:", suurim)

    else:
        print("Vale valik!")




# Ül 16
    sisnimi=str(input("sisesta nimi: "))
    if sisnimi.isalpha():
        print("tere", sisnimi.capitalize())
        arv=len(sisnimi)
        print("tähed nimes: ",arv)
        taishaalikud = "aeiouõäöü"
        taishaalikuid = 0
        kaashaalikuid = 0
        for taht in sisnimi.lower():
                if taht in taishaalikud:
                    taishaalikuid += 1
                else:
                    kaashaalikuid += 1
        print("Täishäälikuid:", taishaalikuid)
        print("Kaashäälikuid:", kaashaalikuid)
        tahed = sorted(set(sisnimi.lower()))
        print("Tähed tähestiku järjekorras:", tahed)
        break
    else:
         print("ei tohi  sisestata numbried")
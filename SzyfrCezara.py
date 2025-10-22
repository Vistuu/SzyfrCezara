def szyfr_cezara(tekst, klucz):
    wynik = ""
    klucz = klucz % 26  

    for znak in tekst:
        if znak == ' ':
            wynik += ' '  
        else:
            przesuniety = ((ord(znak) - ord('a') + klucz + 26) % 26) + ord('a')
            wynik += chr(przesuniety)
    return wynik



tekst = input("Podaj tekst jawny (małe litery i spacje): ")
klucz = int(input("Podaj klucz (liczba całkowita): "))

zaszyfrowany = szyfr_cezara(tekst, klucz)
print("Tekst zaszyfrowany:", zaszyfrowany)

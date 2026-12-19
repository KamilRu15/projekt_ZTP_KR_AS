import re
def wlasny_parser(plik,drzewo):

    #wyciągniecie z pliku drzewa
    if  plik!=None:
        with open(plik) as f:
            drzewo=f.read()

    #----- Sprowdzanie poprawności newick -----

    #Sprawdzanie liczby drzew
    if  1 != drzewo.count(";"):
        raise ValueError("Musisz podać dokładnie jedno drzewo z ; na końcu")

    #Sprawdzanie czy drzewo nie jest puste
    if not drzewo.strip():
        raise ValueError("Pusty plik")

    #Sprawdzenie czy na końcu jest ";"
    if drzewo[-1] != ";":
        raise ValueError("Brak średnika")

    #Sprawdzanie poprawności nawiasów
    licznik = 0
    for i in drzewo:
        if i == "(":
            licznik += 1
        elif i == ")":
            licznik -= 1
        if licznik < 0:
            raise ValueError("Niepoprawna kolejność nawiasów")

    if licznik != 0:
        raise ValueError("Niepoprawne nawiasy")

    #Sprawdzanie pustych liści
    drzewo_kopia= drzewo.strip()
    if re.search(r'\(\s*,|,\s*,|,\s*\)', drzewo_kopia):
        raise ValueError("Pusty liść")

          
    return stworz_drzewo(drzewo[:-1])


#Funkcja rekurencyjna tworząca drzewo w postaci listy
def stworz_drzewo(drzewo):

    if drzewo[0] != "(":
        return drzewo

    drzewo = drzewo[1:-1]

    lista = []
    element = ""
    licznik = 0

    for i in drzewo:
        if i == "(":
            licznik += 1
        elif i == ")":
            licznik -= 1

        if i == "," and licznik == 0:
            lista.append(stworz_drzewo(element))
            element = ""
        else:
            element += i

    lista.append(stworz_drzewo(element))

    return lista

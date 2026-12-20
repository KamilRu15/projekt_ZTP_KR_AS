import sys
from parsowanie_drzewa_biopython import parser_drzewa
import pytest
from parsowanie_argumentów import parser
from io import StringIO
from etykiety_liści import zmień_etykietę
from zapis_drzewa import zapisz_drzewo
from własny_parser import wlasny_parser


#----Testy parsowania argumentów----


#Ogólny test sprawdzający wczytanie argumentu -f- wynik argument
def test_argument_filename(monkeypatch,tmp_path):    
    plik = tmp_path / "przyklad.txt"
    plik.write_text("(A,B);")
    monkeypatch.setattr(sys,"argv",["program.py","-f", str(plik)])
    wynik=parser()
    assert wynik.filename == str(plik)
    assert wynik.tree == None

#Ogólny test sprawdzający wczytanie argumentu -t -wynik argument
def test_argument_tree(monkeypatch,tmp_path):
    monkeypatch.setattr(sys,"argv",["program.py","-t","(a(b,c));"])
    wynik=parser()
    assert wynik.filename == None
    assert wynik.tree == "(a(b,c));"

#Podanie dwóch argumentów na raz- wynik assert
def test_oba_argumenty(monkeypatch,tmp_path):    
    plik = tmp_path / "przyklad.txt"
    plik.write_text("(A,B);")
    monkeypatch.setattr(sys,"argv",["program.py","-t","(a(b,c));","-f", str(plik)])
    with pytest.raises(AssertionError):
        parser()

#Nie podanie argumentów - wynik assert
def test_brak_argumentów(monkeypatch) :
    monkeypatch.setattr(sys,"argv",["program.py"])
    with pytest.raises(AssertionError):
        parser()



#----Testy parsera drzewa biopythonowego----


#Ogólny test sprawdzający czy działa tworzenie drzewa z tekstu - wynik tworzy drzewo
def test_tworzenie_drzewa_z_txt_biopython():  
    wynik =parser_drzewa(None,"(A,B);")
    assert wynik != None

#Ogólny test sprawdzający czy działa tworzenie drzewa z pliku - wynik tworzy drzewo
def test_tworzenie_drzewa_z_pliku_biopython(tmp_path):   
    plik = tmp_path / "drzewo1.txt"
    plik.write_text("(A,B);")
    wynik = parser_drzewa(plik,None)
    assert wynik is not None


#Tworzenie drzewa z nieistniejącego pliku-wynik Exception 
def test_tworzenie_drzewa_z_nieistniejącego_pliku_biopython(): 
    with pytest.raises(Exception):
        wynik =parser_drzewa('plik',None)


#W pliku jest więcej niż jedno drzewo-wynik valueError 
def test_wiecej_niz_1_drzewo_pliku_biopython(tmp_path): 
    plik = tmp_path / "plik"
    plik.write_text("(A,B);\n(C,D);\n")
    with pytest.raises(ValueError):
        parser_drzewa(plik, None)

#Tworzenie drzewa z niepoprawnego formatu newick - wynik Exception
@pytest.mark.parametrize("plik, drzewo", [(None,"(A,b,);"),(None,"(A,B;"),(None,")(A,B);")])
def test_niepoprawny_newick(plik,drzewo):
    with pytest.raises(Exception):
        wynik =parser_drzewa(plik, drzewo)



#----Testy własnego parsera----

#Ogólny test sprawdzający czy działa tworzenie drzewa z tekstu - wynik tworzy drzewo
def test_tworzenie_drzewa_z_txt_własny_parser():  
    wynik =wlasny_parser(None,"(A,B);")
    assert wynik != None

#Ogólny test sprawdzający czy działa tworzenie drzewa z pliku - wynik tworzy drzewo
def test_tworzenie_drzewa_z_pliku_własny_parser(tmp_path):   
    plik = tmp_path / "drzewo1.txt"
    plik.write_text("(A,B);")
    wynik = wlasny_parser(plik,None)
    assert wynik is not None

#Tworzenie drzewa z nieistniejącego pliku-wynik Exception 
def test_tworzenie_drzewa_z_nieistniejącego_pliku_własny_parser(): 
    with pytest.raises(Exception):
        wynik =wlasny_parser('plik',None)

#W pliku jest więcej niż jedno drzewo-wynik valueError 
def test_wiecej_niz_1_drzewo_pliku_własny_parser(tmp_path): 
    plik = tmp_path / "plik"
    plik.write_text("(A,B);\n(C,D);\n")
    with pytest.raises(ValueError):
        wlasny_parser(plik, None)

#Tworzenie drzewa z niepoprawnego formatu newick - wynik Exception
@pytest.mark.parametrize("plik, drzewo", [(None,"(A,b,);"),(None,"(A,B;"),(None,")(A,B);")])
def test_niepoprawny_newick_własny_parser(plik,drzewo):
    with pytest.raises(Exception):
        wynik=wlasny_parser(plik, drzewo)



#----Testy zapisu i wizualizacji drzewa----

def test_zapis_drzewa_do_pliku(tmp_path):
    drzewo = parser_drzewa(None, "((z,c),b);")
    ścieżka = tmp_path / "drzewo.png"
    
    zapisz_drzewo(drzewo, str(ścieżka))
    
    #sprawdzanie czy plik powstał i nie jest pusty
    assert ścieżka.exists()
    assert ścieżka.stat().st_size > 0
    
def test_wypisywanie_drzewa_na_stdout(monkeypatch):
    drzewo = parser_drzewa(None, "((z,c),b);")
    bufor = StringIO()
    monkeypatch.setattr(sys, "stdout", bufor)
    #podmiana sys.stdout na pusty bufor StringIO, przechwytuje to co byłoby wydrukowane na ekran
    zapisz_drzewo(drzewo, None)

#sprawdza czy na wyjściu standardowym pojawiły się etykiety liści oraz _ rysunku ASCII
    wyjście = bufor.getvalue()
    assert "z" in wyjście
    assert "c" in wyjście
    assert "b" in wyjście
    assert "_" in wyjście


#----Testy nowych flag w parserze----

def test_flag_o_n_output(monkeypatch, tmp_path):
    plik_wyjściowy = tmp_path / "drzewo.png"
    monkeypatch.setattr(
    sys,
    "argv",
    ["program.py", "-t", "((a,c),b);", "-o", "a", "-n", "z", "-output", str(plik_wyjściowy)],
    )
    args = parser()
    #symulacja uruchomienia programu w konsoli
	
    #sprawdza czy args zapisało oczekiwane wartości
    assert args.tree == "((a,c),b);"
    assert args.old == "a"
    assert args.new == "z"
    assert args.output == str(plik_wyjściowy)
	
#parametrize, żeby odpalić ten sam test z różnymi argumentami
@pytest.mark.parametrize(
    "argv",
    [
        ["program.py", "-t", "((a,c),b);", "-o", "a"], #brak -n
        ["program.py", "-t", "((a,c),b);", "-n", "z"], #brak -o
    ],
)
def test_niekompletne_flagi(monkeypatch, argv):
    monkeypatch.setattr(sys, "argv", argv)

    #test przechodzi tylko gdy parser() zablokuje wywołanie AssertionError
    with pytest.raises(AssertionError):
        parser()


#----Testy zmiany etykiety liścia----

def test_zmiana_etykiety():
    drzewo = parser_drzewa(None, "((a,c),b);")
    zmienione = zmień_etykietę(drzewo, "a", "z")

    nazwy_liści = [liść.name for liść in zmienione.get_terminals()]

    #sprawdza czy zmień_etykietę() poprawnie zmieniło nazwy danych liści
    assert nazwy_liści == ["z", "c", "b"]
	
def test_zmiany_nieistniejącej_etykiety():
    #sprawdza czy próba zmiany etykiety, której nie było w drzewie, nie popsuje drzewa
    drzewo = parser_drzewa(None, "((a,c),b);")
    zmienione = zmień_etykietę(drzewo, "x", "z")

    nazwy_liści = [liść.name for liść in zmienione.get_terminals()]
    assert nazwy_liści == ["a", "c", "b"]

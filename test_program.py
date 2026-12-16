import sys
from parsowanie_drzewa_biopython import parser_drzewa
import pytest
from parsowanie_argumentów import parser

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
        wynik =parser_drzewa(plik,None)


#W pliku jest więcej niż jedno drzewo-wynik valueError 
def test_wiecej_niz_1_drzewo_pliku_biopython(tmp_path): 
    plik = tmp_path / "plik"
    plik.write_text("(A,B);\n(C,D);\n")
    with pytest.raises(ValueError):
        parser_drzewa(plik, None)
    
#Ogólny test sprawdzający czy działa tworzenie drzewa z tekstu - wynik tworzy drzewo
def test_tworzenie_niepoprawnych_danych_tekstowych():  
    wynik =parser_drzewa(None,"(A,B);")
    assert wynik != None

#Tworzenie drzewa z niepoprawnego formatu newick - wynik Exception
@pytest.mark.parametrize("plik, drzewo", [(None,"(A,b,);"),(None,"(A,B;"),(None,")(A,B);")])
def test_niepoprawny_newick(plik,drzewo):
    with pytest.raises(Exception):
        wynik =parser_drzewa(plik, drzewo)

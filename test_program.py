import sys
from program import main
import pytest
def test_oba_argumenty(monkeypatch):   #Sprawdzanie czy wystapi asercja po wpisaniu 2 argumentów
    monkeypatch.setattr(sys,"argv",["program.py","-t","(a(b,c))","-f", "plik.txt"])
    with pytest.raises(AssertionError):
        main()

def test_brak_argumentów(monkeypatch) :   #Sprawdzanie czy wystąpi asercja po nie wpisaniu argumentó
    monkeypatch.setattr(sys,"argv",["program.py"])
    with pytest.raises(AssertionError):
        main()

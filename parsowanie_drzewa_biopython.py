from Bio import Phylo
from io import StringIO
def  parser_drzewa(plik,drzewo):
    if plik!=None:
        wynik= Phylo.read(plik, "newick")
    else:
        wynik= Phylo.read(StringIO(drzewo), "newick")

    for lisc in wynik.get_terminals():
        if not lisc.name or not lisc.name.strip():
            raise ValueError("Podaj nazwę dla każdego liścia")
    
    #Sprawdzenie czy na końcu jest ";"
    if plik != None:
        with open(plik) as f:
            drzewo = f.read()

    if drzewo[-1] != ";":
        raise ValueError("Brak średnika")

    return wynik

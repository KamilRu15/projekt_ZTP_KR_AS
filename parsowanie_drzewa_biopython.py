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

    return wynik
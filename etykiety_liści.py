from Bio import Phylo

def zmień_etykietę(drzewo, stara_etykieta, nowa_etykieta):
    """funkcja zmieniająca etykiety wskazanych liści na nowe"""
    for lisc in drzewo.get_terminals():
        if lisc.name == stara_etykieta:
            lisc.name = nowa_etykieta
    return drzewo

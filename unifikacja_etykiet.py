from io import StringIO
from Bio import Phylo

def parsuj_etykiete_gatunku(etykieta):
    """wyciąganie nazwy gatunku z etykiety liścia"""
    if not etykieta or not etykieta.strip():
        raise ValueError("etykieta liścia nie może być pusta!")
    return etykieta.strip().split("_", 1)[0]
    
def unifikuj_etykiety_lisci(drzewo):
    """unifikuje etykiety wszystkich liści drzewa do nazw gatunków"""
    for lisc in drzewo.get_terminals():
        lisc.name = parsuj_etykiete_gatunku(lisc.name)
    return drzewo

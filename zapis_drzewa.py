import sys
import matplotlib.pyplot as plt
import networkx as nx
from Bio import Phylo

def zapisz_drzewo(drzewo, plik=None):
    """funkcja zapisuje wizualizację drzewa do wskazanego pliku 
    lub wypisuje drzewo na standardowe wyjście"""
    if not plik:
        Phylo.draw_ascii(drzewo, file=sys.stdout)
        return

    graf = Phylo.to_networkx(drzewo)
    
    etykiety={}
    for wezel in graf.nodes:
        if wezel.name:
            etykiety[wezel]=(wezel.name)

    nx.draw(graf, labels=etykiety, with_labels = True, node_color="lightblue")
    plt.savefig(plik)

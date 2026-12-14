import argparse
from Bio import Phylo
from io import StringIO

def  parsowanie_drzewa_biopython(plik,drzewo):
    if plik!=None:
        return Phylo.read(plik, "newick")
    else:
        return Phylo.read(StringIO(drzewo), "newick")

def main():
    parser = argparse.ArgumentParser(prog='programy.py')
    parser.add_argument('-f', '--filename')
    parser.add_argument('-t',"--tree")
    args = parser.parse_args()

    assert (args.filename is None) != (args.tree is None), \
        "Podaj dokładnie jeden argument: -f albo -t"
    
    plik=args.filename
    drzewo_newick=args.tree
    wlasny_parser=False

    wynik=parsowanie_drzewa_biopython(plik,drzewo_newick)



if __name__ == "__main__":
    main()
              

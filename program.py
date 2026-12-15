from parsowanie_drzewa_biopython import parser_drzewa
from parsowanie_argumentów import parser

def main():
    #parser-funkcja parsująca argumenty podane przy uruchamianiu programu
    args = parser()
    #przypisanie argumentów do zmiennych
    plik=args.filename
    drzewo_newick=args.tree
    
    wlasny_parser=False
    #parser_drzewa - funkcja tworząca drzewo z podanych danych wejściowych
    wynik=parser_drzewa(plik,drzewo_newick)

if __name__ == "__main__":
    main()
              

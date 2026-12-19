from parsowanie_drzewa_biopython import parser_drzewa
from parsowanie_argumentów import parser
from własny_parser import wlasny_parser
from etykiety_liści import zmień_etykietę
from zapis_drzewa import zapisz_drzewo

def main():
    #parser-funkcja parsująca argumenty podane przy uruchamianiu programu
    args = parser()
    #przypisanie argumentów do zmiennych
    plik=args.filename
    drzewo_newick=args.tree
    własny_parser=True

	#Jeżeli zmienna własny_parser jest True to wypisze liste reprezentującą drzewo 
    if własny_parser:
        print(wlasny_parser(plik,drzewo_newick))
    wynik=parser_drzewa(plik,drzewo_newick)
    
    if args.old is not None and args.new is not None:
        wynik = zmień_etykietę(wynik, args.old, args.new)
        #jeśli podano opcje -o, -n uruchomi się funkcja zmień_etykietę
		
    zapisz_drzewo(wynik, args.output)
    #drzewo zostanie zapisane do pliku lub wydrukowane na ekran

if __name__ == "__main__":
    main()
              

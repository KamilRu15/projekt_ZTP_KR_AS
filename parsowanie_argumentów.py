import argparse

#Funkcja parsująca argumenty podane przy uruchamianiu programu    
def parser():
    parser = argparse.ArgumentParser(prog='program.py')
    parser.add_argument('-f', '--filename')
    parser.add_argument('-t',"--tree")
    parser.add_argument('-o', '--old')
    parser.add_argument("-n", "--new")
    parser.add_argument('-r', '--remove', help="ścieżka do pliku z etykietami liści do usunięcia")
    parser.add_argument('-u', '--unify', action="store_true")
    parser.add_argument('-output', '--output')
    args = parser.parse_args()

    assert (args.filename is None) != (args.tree is None), \
        "Podaj dokładnie jeden argument: -f albo -t"
    assert (args.old is None) == (args.new is None), "Opcje -o oraz -n należy podać razem"
    
    return args

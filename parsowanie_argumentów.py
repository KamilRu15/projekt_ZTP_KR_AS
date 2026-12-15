import argparse

#Funkcja parsująca argumenty podane przy uruchamianiu programu    
def parser():
    parser = argparse.ArgumentParser(prog='program.py')
    parser.add_argument('-f', '--filename')
    parser.add_argument('-t',"--tree")
    args = parser.parse_args()

    assert (args.filename is None) != (args.tree is None), \
        "Podaj dokładnie jeden argument: -f albo -t"

    return args

import argparse
def main():
    parser = argparse.ArgumentParser(prog='programy.py')
    parser.add_argument('-f', '--filename')
    parser.add_argument('-t',"--tree")
    args = parser.parse_args()

    assert (args.filename is None) != (args.tree is None), \
        "Podaj dokładnie jeden argument: -f albo -t"



if __name__ == "__main__":
    main()
              

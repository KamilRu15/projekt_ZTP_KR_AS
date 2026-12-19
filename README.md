# Praca z drzewami filogenetycznymi
Program do wczytywania drzew filogenetycznych w formacie Newick, opcjonalnie zmiana etykiety podanych liści oraz wypisywanie/zapisywanie wizualizacji drzewa do pliku.

## wymagania i instalacja
Do uruchomienia programu oraz testów jednostkowych wymagany jest Python 3.

Program wykorzystuje następujące biblioteki:
* biopython
* networkx
* matplotlib
* pytest

Możesz je zainstalować poleceniem:
```
pip install biopython networkx matplotlib pytest
```
## Obsługa

### parsowanie argumentów i walidacja
Program obsługuje argumenty wiersza poleceń za pomocą argparse.

Opcje poleceń:
* źródło drzewa (-f lub -t): należy podać dokładnie jeden z tych argumentów
* zmiana etykiety (-o oraz -n): opcje opisujące starą oraz nową etykietę liścia, należy podać obie razem albo żadną
* plik wyjściowy (-output): opcjonalnie zapis wizualizacji do podanego pliku; jeśli nie został podany, wynik jest wypisywany na standardowe wyjście

Pełna lista flag:
* -f, --filename <plik> wczytuje drzewo Newick z podanego pliku
* -t, --tree "<newick>" przyjmuje drzewo Newick podany bezpośrednio jako ciąg znaków
* -o, --old <etykieta> stara etykieta liści do zamiany (należy podać również -n)
* -n, --new <etykieta> nowa etykieta liści (wymaga również -o)
* -output, --output <ścieżka> zapisuje wizualizację drzewa do podanego pliku

### parsowanie i zmiana etykiety liścia
Program wykorzystuje dwie metody parsowania drzewa:
1. parser Biopython (*parser_drzewa*): wczytuje drzewo w formacie Newick z pliku lub ciągu znaków, za pomocą Bio.Phylo.read
2. własny parser (*wlasny_parser*, *stworz_drzewo*): tworzy strukturę drzewa jako zagnieżdżoną listę; jeżeli zmienna wlasny_parser jest ustawiona na True, w main wywoła wypisanie listy reprezentującej drzewo, a następnie wykona parser_drzewa do dalszej wizualizacji 

* zmiana etykiet liści (*zmień_etykietę*): po podaniu jednocześnie opcji -o i -n, zamieni etykiety ze starą wartością na nową, zachowując strukturę drzewa

### sposób zapisu i wizualizacji drzewa
Program obsługuje dwa tryby wizualizacji wyniku, w zależności od flagi -output:
1. domyślny (bez -output): tworzy drzewo w postaci rysunku ASCII za pomocą Bio.Phylo.draw_ascii na wyjściu standardowym
2. po podaniu -output <ścieżka>: przekształca drzewo w graf, wykorzystując Bio.Phylo.to_networkx, rysuje graf przy pomocy networkx oraz matplotlib.pyplot i zapisuje wizualizację do wskazanego pliku (np. w formacie .png, .pdf, .jpg)

## przykłady użycia
```
python3 program.py -t "((a,c),b);"
```
```
python3 program.py -t "((a,c),b);" -o a -n z
```
```
python3 program.py -t "((a,c),b);" -o a -n z -output drzewo.png
```

**Testy jednostkowe można wywołać przy pomocy:**
```
pytest
```

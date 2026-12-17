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
```bash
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

### sposób zapisu i wizualizacji drzewa

## przykłady użycia

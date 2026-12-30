from Bio import Phylo

def wczytaj_liste_etykiet(sciezka_pliku):
    """wczytuje pełne etykiety liści do usunięcia z podanego pliku"""
    etykiety = set()
    with open(sciezka_pliku, encoding="utf-8") as f:
        for linia in f:
            etykieta = linia.strip()
            if etykieta:
                etykiety.add(etykieta)
    return etykiety
    
def _zwin_wezly(wezel, czy_korzen):
    """rekurencyjne zwijanie węzłów wewnętrznych mających dokładnie jedno dziecko, modyfikuje drzewo w miejscu"""
    for dziecko in list(wezel.clades):
        if not dziecko.is_terminal():
            _zwin_wezly(dziecko, czy_korzen=False)
            #jesli dane dziecko nie jest liściem, najpierw zwijamy poddrzewo

    nowe_dzieci = []
    for dziecko in wezel.clades:
        if not dziecko.is_terminal() and len(dziecko.clades) == 1:
        #jeżeli dziecko nie jest liściem i ma dokładnie jednego swojego potomka to podpinamy tego potomka
            potomek = dziecko.clades[0]
            potomek.branch_length = None #usuwanie długości gałęzi
            nowe_dzieci.append(potomek)
        else:
            dziecko.branch_length = None
            nowe_dzieci.append(dziecko)
    wezel.clades = nowe_dzieci
    
    if czy_korzen and len(wezel.clades) == 1 and not wezel.clades[0].is_terminal():
    #jezeli sam korzeń ma jedno dziecko, które ma swoje dzieci, to podciągamy je pod korzeń, żeby nie było zbędnych nawiasów wokół całości
        wezel.clades = wezel.clades[0].clades
        for dziecko in wezel.clades:
            dziecko.branch_length = None

def usun_liscie(drzewo, etykiety_do_usuniecia):
    """usuwanie z drzewa liści o podanych pełnych etykietach, zwraca drzewo"""
    if not etykiety_do_usuniecia:
        return drzewo #jeśli nie ma etykiet do usunięcia to zwracamy bez zmian

    def _sprawdz(wezel):
        if wezel.is_terminal():
        #jeśli funkcja trafila na liść, sprawdza czy jest w etykietach do usunięcia i zwraca None jeśli tak lub ten liść jeśli nie (czyli ma on zostać)
            return None if wezel.name in etykiety_do_usuniecia else wezel
            
        pozostale = []
        #jeśli mamy węzeł wewn to sprawdzamy każde jego dziecko
        for dziecko in wezel.clades:
            wynik = _sprawdz(dziecko)
            if wynik is not None:
                pozostale.append(wynik)
                #na listę trafiaja dzieci które nie zwróciły None
        wezel.clades = pozostale
        return wezel
        
    korzen = _sprawdz(drzewo.root)
    if korzen is None:
        raise ValueError("usunięto wszystkie liście drzewa!")
    _zwin_wezly(drzewo.root, czy_korzen =True) #pozbycie się jednodzietnych węzłów
    return drzewo

import time
import pandas as pd


def wczytaj_macierz(nazwa_pliku):
    tabela = pd.read_excel(nazwa_pliku, index_col=0)
    tabela = tabela.dropna(how="all", axis=0).dropna(how="all", axis=1)
    tabela = tabela.fillna(0)  # pusta przekątna jako 0
    return tabela.values.tolist()


def tour_length(trasa, d):
    suma = 0
    for i in range(len(trasa) - 1):
        suma += d[trasa[i]][trasa[i + 1]]
    suma += d[trasa[-1]][trasa[0]]  # powrót do startu
    return suma


def nearest_neighbor(d, start):
    trasa = [start]
    nieodwiedzone = list(range(len(d)))
    nieodwiedzone.remove(start)

    while nieodwiedzone:
        obecne = trasa[-1]
        najblizsze = nieodwiedzone[0]
        min_droga = d[obecne][najblizsze]

        for kandydat in nieodwiedzone:
            if d[obecne][kandydat] < min_droga:
                min_droga = d[obecne][kandydat]
                najblizsze = kandydat

        trasa.append(najblizsze)
        nieodwiedzone.remove(najblizsze)

    return trasa


d = wczytaj_macierz("Przykład_TSP_29.xlsx")

wyniki = []
najlepsza_trasa = None
najlepszy_wynik = float("inf")

t0 = time.time()

# Sprawdzamy każdy możliwy punkt startowy (indeksy od 0)
for start in range(len(d)):
    trasa = nearest_neighbor(d, start)
    dlugosc = tour_length(trasa, d)
    wyniki.append(dlugosc)

    if dlugosc < najlepszy_wynik:
        najlepszy_wynik = dlugosc
        najlepsza_trasa = trasa

czas = time.time() - t0

# +1 żeby numery miast zgadzały się z Excelem (od 1 zamiast od 0)
najlepsza_trasa_excel = [m + 1 for m in najlepsza_trasa]

print("MIN:", min(wyniki))
print("AVG:", round(sum(wyniki) / len(wyniki), 2))
print("MAX:", max(wyniki))
print("Czas [s]:", round(czas, 5))
print("Najlepsza trasa:", najlepsza_trasa_excel)
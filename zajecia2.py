import random
import pandas as pd
import math
import time

#zadanie 2

def wczytaj_macierz(nazwa_pliku):
    tabela = pd.read_excel(nazwa_pliku, index_col=0)
    tabela = tabela.dropna(how="all", axis=0).dropna(how="all", axis=1)
    tabela = tabela.fillna(0) 
    return tabela.values.tolist()

d = wczytaj_macierz("Przykład_TSP_29")

def f(s, d):
    suma = 0
    for i in range(len(s)):
        suma += d[s[i - 1]][s[i]]
    return suma

def swap(s, i, j):
    n = s[:]
    n[i], n[j] = n[j], n[i]
    return n

def insert(s, i, j):
    n = s[:]
    miasto = n.pop(i)
    n.insert(j, miasto)
    return n

def invert(s, i, j):
    n = s[:]
    n[i:j+1] = reversed(n[i:j+1])
    return n


def sasiedzi(s, ruch):
    for i in range(len(s)):
        for j in range(len(s)):
            if ruch == insert:
                if i != j:
                    yield ruch(s, i, j)
            else:
                if i < j:
                    yield ruch(s, i, j)

def hc(s, d, ruch):
    wynik = f(s, d)
    poprawa = True
    while poprawa:
        poprawa = False
        for n in sasiedzi(s, ruch):
            nowy = f(n, d)
            if nowy < wynik:
                s = n
                wynik = nowy
                poprawa = True
                break
    return s, wynik

def losowa_trasa(ile):
    s = list(range(ile))
    random.shuffle(s)
    return s

def ihc(k, d, ruch):
    best = None
    best_wynik = float("inf")
    for i in range(k):
        s, wynik = hc(losowa_trasa(len(d)), d, ruch)
        if wynik < best_wynik:
            best = s
            best_wynik = wynik
    return best, best_wynik

random.seed(0)
start = losowa_trasa(len(d))

s, wynik = hc(start, d, swap)
print("swap", wynik)

s, wynik = hc(start, d, insert)
print("insert", wynik)

s, wynik = hc(start, d, invert)
print("invert", wynik)

s, wynik = ihc(20, d, swap)
print("IHC swap", wynik, s)

s, wynik = ihc(20, d, insert)
print("IHC insert", wynik, s)

s, wynik = ihc(20, d, invert)
print("IHC invert", wynik, s)


#zadanie 3
def sa(s, d, T0, alfa, L, Tmin):
    T = T0
    best = s
    while T > Tmin:
        for k in range(L):
            i, j = sorted(random.sample(range(len(s)), 2))
            n = invert(s, i, j)
            delta = f(n, d) - f(s, d)
            if delta <= 0 or random.random() < math.exp(-delta / T):
                s = n
            if f(s, d) < f(best, d):
                best = s
        T = alfa * T
    return best, f(best, d)

random.seed(0)
poczatek = time.time()
s, wynik = sa(losowa_trasa(len(d)), d, 580, 0.99, 200, 0.001)
czas = time.time() - poczatek
print("SA ziarno 1 wynik", wynik, "czas", round(czas, 2), "s")
print(s)
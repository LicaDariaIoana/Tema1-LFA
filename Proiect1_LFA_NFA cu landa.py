f = open("date.in")
g = open("date.out", "w")

N = int(f.readline())
starile = [i for i in f.readline().split()]

M = int(f.readline())
tranziti = {}
alf = set()

for i in range(M):
    start, stop, litera = f.readline().strip().split()
    if start not in tranziti:
        tranziti[start] = {}
    if litera not in tranziti[start]:
        tranziti[start][litera] = []
    tranziti[start][litera].append(stop)
    if litera != "lambda":
        alf.add(litera)

g.write(f"alfabetul aici este {alf}\n")
print(tranziti)
stare_init = f.readline().strip()

nr_stari_finale = int(f.readline())
stari_finale = set(f.readline().split())

nr_cuv = int(f.readline())
cuvinte = [i for i in f.read().split()]


def lambda_inchidere(stari, tranziti):
    capat = set(stari)
    stiva = list(stari)

    while stiva:
        stare = stiva.pop()
        for str_urmatoare in tranziti.get(stare, {}).get("lambda", []):
            if str_urmatoare not in capat:
                capat.add(str_urmatoare)
                stiva.append(str_urmatoare)

    return capat

for cuv in cuvinte:
    stari_curente = lambda_inchidere({stare_init}, tranziti)

    for litera in cuv:
        stari_noi = set()
        for stare in stari_curente:
            stari_noi.update(tranziti.get(stare, {}).get(litera, []))
        stari_curente = lambda_inchidere(stari_noi, tranziti)

    if stari_curente & stari_finale:
        g.write("DA\n")
    else:
        g.write("NU\n")

f.close()
g.close()

f = open("date.in")
g = open("date.out", "w")

N = int(f.readline())
starile = [i for i in f.readline().split()]

M = int(f.readline())
tranziti = {}

alf = set()

for i in range(M):
    start, stop, litera = f.readline().strip().split()
    tranziti[start, litera] = stop
    alf.add(litera)

g.write(f"alfabetul aici este {alf}\n")
print(tranziti)

stare_init = f.readline().strip()

nr_stari_finale = int(f.readline())
stari_finale = f.readline().split()

nr_cuv = int(f.readline())
cuvinte = [i for i in f.read().split()]

for cuv in cuvinte:
    stare_curenta = stare_init
    aux = True
    for litera in cuv:
        if (stare_curenta, litera) not in tranziti:
            g.write("NU\n")
            aux = False
            break
        else:
            stare_curenta = tranziti[(stare_curenta, litera)]

    if aux:
        if stare_curenta in stari_finale:
            g.write("DA\n")
        else:
            g.write("NU\n")

f.close()
g.close()

import matplotlib.pyplot as plt
from sympy import primerange

def calculer_densite_et_cardinal_premiers(start, end, step=100):
    intervals = []
    densities = []
    cardinals = []

    for i in range(start, end + 1, step):
        upper = min(i + step, end + 1)  # borne supérieure exclusive
        primes = list(primerange(i, upper))
        count = len(primes)
        taille_intervalle = upper - i
        density = count / taille_intervalle * 100
        intervals.append(f"{i}-{upper - 1}")
        densities.append(density)
        cardinals.append(count)

    return intervals, densities, cardinals

def tracer_densite(intervals, densities):
    plt.figure(figsize=(10, 5))
    plt.plot(intervals, densities, marker='o', linestyle='-')
    plt.title("Densité des nombres premiers par intervalles")
    plt.xlabel("Intervalle")
    plt.ylabel("Densité (%)")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def demander_entier(prompt, val_min=None, val_max=None):
    while True:
        try:
            val = int(input(prompt))
            if (val_min is not None and val < val_min) or (val_max is not None and val > val_max):
                print(f"Veuillez entrer un entier entre {val_min} et {val_max}.")
                continue
            return val
        except ValueError:
            print("Veuillez entrer un entier valide.")

def main():
    print("Calcul de la densité et du cardinal des nombres premiers dans une plage donnée.")
    start = demander_entier("Entrez la borne inférieure (entier >= 1) : ", val_min=1)
    end = demander_entier(f"Entrez la borne supérieure (entier >= {start}) : ", val_min=start)
    step = demander_entier("Entrez la taille des sous-intervalles (entier >= 1) : ", val_min=1)

    intervals, densities, cardinals = calculer_densite_et_cardinal_premiers(start, end, step)

    for interval, density, cardinal in zip(intervals, densities, cardinals):
        print(f"Intervalle {interval} : {cardinal} nombres premiers, densité = {density:.2f}%")

    tracer_densite(intervals, densities)

if __name__ == "__main__":
    main()

# dictionnaires, slide 31
C = [
    {"nom": "compte1", "solde": 3000},
    {"nom": "compte2", "solde": 500},
    {"nom": "compte3", "solde": 1000},
    {"nom": "compte4", "solde": 150},
]


def _montant_valide(somme) -> bool:
    # Validation du montant : un nombre strictement positif
    # conditions slides 35-36 et opérateurs logiques slide 34
    return isinstance(somme, (int, float)) and not isinstance(somme, bool) and somme > 0


#fonctions + typage slides 41-42
def deposer(c: dict, somme: float) -> dict:
    if not _montant_valide(somme):  # condition, slides 35-36
        return {"erreur": "montant invalide", "compte": c["nom"], "solde": c["solde"]}
    c["solde"] += somme  # passage par référence slide 41
    return {"compte": c["nom"], "solde": c["solde"]}


def retirer(c: dict, somme: float) -> dict:
    if not _montant_valide(somme):
        return {"erreur": "montant invalide", "compte": c["nom"], "solde": c["solde"]}
    if somme > c["solde"]: 
        return {"erreur": "solde insuffisant", "compte": c["nom"], "solde": c["solde"]}
    c["solde"] -= somme
    return {"compte": c["nom"], "solde": c["solde"]}


def afficher(c: list) -> dict:
    total = 0
    for compte in c:  # boucle slide 38
        total += compte["solde"]
    return {"total": total}


def filtre1000(c: list) -> list:
    # List comprehension slide 40 et condition slides 35-36
    return [{"compte": x["nom"], "solde": x["solde"]} for x in c if x["solde"] >= 1000]


def trier(c: list) -> list:
    # sorted + fonction anonyme lambda slide 43
    tries = sorted(c, key=lambda x: x["solde"], reverse=True)
    return [{"compte": x["nom"], "solde": x["solde"]} for x in tries]


# structure d'un programme slide 56
if __name__ == "__main__":
    print(deposer(C[0], 500))
    print(retirer(C[1], 100))
    print(retirer(C[3], 9999))   # erreur : solde insuffisant
    print(deposer(C[2], -5))     # erreur : montant invalide
    print(afficher(C))
    print(filtre1000(C))
    print(trier(C))

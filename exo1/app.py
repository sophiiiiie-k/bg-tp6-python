
# listes slide 26, tuples slide 28
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3),
]

# seuil d'admission (variables et constantes slide 24)
SEUIL_ADMISSION = 10


# Fonction typée slide 42 
def B(note: float) -> bool:
    # Opérateur rationnel >= slide 34
    return note >= SEUIL_ADMISSION


def A(students: list) -> list:
    # Liste de dictionnaires slide 32
    resultats = []
    # Boucles slide 38
    for (mat, nom, prenom, note, coef) in students:
        # Condition if / else slides 35-36 ; A appelle B
        if B(float(note)):
            statut = "ADMIS"
        else:
            statut = "AJOURNE"
        # Dictionnaire clé:valeur slide 31
        resultats.append({"mat": mat, "result": statut})
    return resultats


def C() -> None:
    for (mat, nom, prenom, note, coef) in students:  # boucle slide 38
        statut = "ADMIS" if B(float(note)) else "AJOURNE"  # condition slides 35-36
        print(f"{mat}: {statut}")


# Structure d'un programme Python slide 56
if __name__ == "__main__":
    print(A(students))  
    C()

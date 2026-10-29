
class Livre:
    """Un livre du catalogue."""
<<<<<<< HEAD
    def __init__(self, isbn, titre, auteur):
=======
def __init__(self, isbn, titre, auteur):
>>>>>>> b950696 (feat: ajoute la disponinilité d'un livre (emprunter/rendre))
        self.isbn = isbn
        self.titre = titre
        self.auteur = auteur
        self.disponible = True

<<<<<<< HEAD
    def emprunter(self):
        if not self.disponible:
                raise ValueError(f"Livre déjà emprunté : {self.titre}")
        self.disponible = False
    def rendre(self):
        self.disponible = True
    def __str__(self):

        marque = "+" if self.disponible else "-"
        return f"[{marque}] {self.titre} - {self.auteur}"



=======
def emprunter(self):
    if not self.disponible:
        raise ValueError(f"Livre déjà emprunté : {self.titre}")
    self.disponible = False
def rendre(self):
    self.disponible = True
def __str__(self):
    statut = "disponible" if self.disponible else "emprunté"
    return f"{self.titre} ({self.auteur}) - {statut}"
>>>>>>> b950696 (feat: ajoute la disponinilité d'un livre (emprunter/rendre))

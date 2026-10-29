class Bibliotheque:
    """Catalogue de livres."""
    def __init__(self):
        self._livres = []
<<<<<<< HEAD

    def ajouter(self, livre):
        self._livres.append(livre)

    def rechercher_par_isbn(self, isbn):
        for livre in self._livres:
            if livre.isbn == isbn:
                return livre
        return None

    def rechercher_par_auteur(self, auteur):
        return [l for l in self._livres if l.auteur.lower() == auteur.lower()]

    @property
    def livres(self):
        return list(self._livres)

    def __len__(self):
        return len(self._livres)

    def rechercher_par_titre(self, mot):
        mot = mot.lower()
        return [l for l in self._livres if mot in l.titre.lower()]

def nombre_disponibles(self):
    return sum(1 for l in self._livres if l.disponible)

def trier_par_titre(self, inverse=False):
    return sorted(self._livres, key=lambda l: l.titre, reverse=inverse)
=======
    def ajouter(self, livre):
        self._livres.append(livre)
    def rechercher_par_isbn(self, isbn):
     for livre in self._livres:
      if livre.isbn == isbn:
       return livre
     return None
    def rechercher_par_auteur(self, auteur):
      return [l for l in self._livres if l.auteur.lower() == auteur.lower()]
    @property
    def livres(self):
     return list(self._livres)
    def __len__(self):
     return len(self._livres)
    def rechercher_par_titre(self, mot):
     mot = mot.lower()
     return [l for l in self._livres if mot in l.titre.lower()]
<<<<<<< HEAD
>>>>>>> 9da0e78 (feat: ajoute la recherche par titre)
=======
    def nombre_disponibles(self):
     return sum(1 for l in self._livres if l.disponible)
   
>>>>>>> f7bac1c (feat: ajoute le nombre de livres disponibles)

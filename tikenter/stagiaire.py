import json
import re

class exception(Exception):
    pass

class Stagiaire:
    def __init__(self, nom, prenom, groupe):
        if not re.match(r'^[A-Za-zÀ-ÿ\- ]+$', nom):
            raise ValueError("Erreur : vérifiez votre nom")
        self.nom = nom
        if not re.match(r'^[A-Za-zÀ-ÿ\- ]+$', prenom):
            raise ValueError("Erreur : vérifiez votre prénom")
        self.prenom = prenom
        self.groupe = groupe

    def __str__(self):
        return f"nom : {self.nom}, prenom : {self.prenom}, groupe : {self.groupe}"

    def to_dict(self):
        return {
            "type": "Stagiaire",
            "nom": self.nom,
            "prenom": self.prenom,
            "groupe": self.groupe
        }

class StagiaireSpecialise(Stagiaire):
    def __init__(self, nom, prenom, groupe, option):
        super().__init__(nom, prenom, groupe)
        self.option = option

    def __str__(self):
        return f"{super().__str__()}, option : {self.option}"

    def to_dict(self):
        d = super().to_dict()
        d["type"] = "StagiaireSpecialise"
        d["option"] = self.option
        return d

class GestionStagiaires:
    def __init__(self):
        self.stagiaires = []

    def ajouter_stagiaire(self, stagiaire):
        self.stagiaires.append(stagiaire)
        print(f"Stagiaire {stagiaire.nom} {stagiaire.prenom} ajouté au groupe {stagiaire.groupe}.")

    def supprimer_stagiaire(self, nom, prenom, groupe):
        for stagiaire in self.stagiaires:
            if stagiaire.nom == nom and stagiaire.prenom == prenom and stagiaire.groupe == groupe:
                self.stagiaires.remove(stagiaire)
                print(f"Stagiaire {stagiaire.nom} {stagiaire.prenom} supprimé du groupe {stagiaire.groupe}.")
                break
        else:
            raise exception(f"Stagiaire {nom} {prenom} du groupe {groupe if groupe else ''} non trouvé.")

    def sauvegarder_json(self, fichier="stagiaires.json"):
        try:
            with open(fichier, "w", encoding="utf-8") as f:
                json.dump([s.to_dict() for s in self.stagiaires], f, indent=4)
        except Exception as e:
            print(f"Erreur lors de la sauvegarde : {e}")

    def charger_json(self, fichier="stagiaires.json"):
        try:
            with open(fichier, "r", encoding="utf-8") as f:
                data = json.load(f)
                for d in data:
                    if d.get("type") == "Stagiaire":
                        self.ajouter_stagiaire(Stagiaire(d["nom"], d["prenom"], d["groupe"]))
                    elif d.get("type") == "StagiaireSpecialise":
                        self.ajouter_stagiaire(StagiaireSpecialise(d["nom"], d["prenom"], d["groupe"], d["option"]))
        except FileNotFoundError:
            print("Fichier de sauvegarde non trouvé, aucun stagiaire chargé.")
        except json.JSONDecodeError as e:
            print(f"Erreur de décodage JSON : {e}")
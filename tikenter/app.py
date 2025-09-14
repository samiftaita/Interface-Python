import json
import re
from stagiaire import *
import tkinter as tk
from tkinter import messagebox

class Application:
    def __init__(self, root):
        self.gestion = GestionStagiaires()
        self.root = root
        self.root.title("Gestion des Stagiaires")

        # Champs de saisie
        self.nom_entry = self.create_entry("Nom")
        self.prenom_entry = self.create_entry("Prénom")
        self.groupe_entry = self.create_entry("Groupe")
        self.option_entry = self.create_entry("Option (facultatif)")

        # Boutons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="Ajouter", command=self.ajouter).grid()
        tk.Button(btn_frame, text="Supprimer", command=self.supprimer).grid()
        tk.Button(btn_frame, text="Sauvegarder", command=self.sauvegarder).grid()

        # Liste des stagiaires
        self.listebox = tk.Listbox(root, width=60)
        self.listebox.pack(pady=10)

        # Charger les données
        self.gestion.charger_json()
        self.actualiser_liste()

    def create_entry(self, label):
        frame = tk.Frame(self.root)
        frame.pack()
        tk.Label(frame, text=label + ":").pack(side="left")
        entry = tk.Entry(frame)
        entry.pack(side="left")
        return entry

    def valider_saisie(self, nom, prenom, groupe):
        """Valide les champs obligatoires et le format."""
        if not nom or not prenom or not groupe:
            raise ValueError("Nom, prénom et groupe sont obligatoires.")
        if not re.match(r"^[A-Za-zÀ-ÿ\- ]+$", nom):
            raise ValueError("Le nom contient des caractères invalides.")
        if not re.match(r"^[A-Za-zÀ-ÿ\- ]+$", prenom):
            raise ValueError("Le prénom contient des caractères invalides.")
        if not re.match(r"^[A-Za-z0-9\- ]+$", groupe):
            raise ValueError("Le groupe contient des caractères invalides.")

    def ajouter(self):
        try:
            nom = self.nom_entry.get().strip()
            prenom = self.prenom_entry.get().strip()
            groupe = self.groupe_entry.get().strip()
            option = self.option_entry.get().strip()

            self.valider_saisie(nom, prenom, groupe)

            if option:
                s = StagiaireSpecialise(nom, prenom, groupe, option)
            else:
                s = Stagiaire(nom, prenom, groupe)

            self.gestion.ajouter_stagiaire(s)
            self.actualiser_liste()
            messagebox.showinfo("Succès", "Stagiaire ajouté avec succès.")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def supprimer(self):
        try:
            nom = self.nom_entry.get().strip()
            prenom = self.prenom_entry.get().strip()
            groupe=self.groupe_entry.get().strip()
            if not nom or not prenom:
                raise ValueError("Veuillez saisir le nom et le prénom du stagiaire à supprimer.")
            self.gestion.supprimer_stagiaire(nom, prenom,groupe)
            self.actualiser_liste()
            messagebox.showinfo("Succès", "Stagiaire supprimé avec succès.")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def sauvegarder(self):
        try:
            self.gestion.sauvegarder_json()
            messagebox.showinfo("Sauvegarde", "Les stagiaires ont été sauvegardés.")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de la sauvegarde : {e}")

    def actualiser_liste(self):
        self.listebox.delete(0, tk.END)
        for s in self.gestion.stagiaires:
            self.listebox.insert(tk.END, str(s))

if __name__ == "__main__":
    root = tk.Tk()
    app = Application(root)
    root.mainloop()
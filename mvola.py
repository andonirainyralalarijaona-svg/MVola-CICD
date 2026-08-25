class Mvola:
    def __init__(self, solde, num):
        self.solde = solde
        self.num = num

    def afficher_solde(self):
        return f"Le numéro {self.num}, votre solde est: {self.solde} Ar"

    def debiter(self, montant):
        # Correction : utilisation de 'and' au lieu de '&', et mise à jour réelle du solde
        if 0 < montant <= self.solde:
            self.solde -= montant
            return f"Opération réussie. Montant débité: {montant} Ar. Nouveau solde: {self.solde} Ar"
        else:
            return "Votre solde est insuffisant ou le montant est invalide!!!"

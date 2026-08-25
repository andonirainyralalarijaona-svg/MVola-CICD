from mvola import Mvola

def test_solde_initial():
    compte = Mvola(800000, "+261383748512")
    assert compte.solde == 800000
    assert compte.num == "+261383748512"

def test_debit_reussi():
    compte = Mvola(10000, "+261340000000")
    resultat = compte.debiter(3000)
    assert compte.solde == 7000
    assert "Opération réussie" in resultat

def test_solde_insuffisant():
    compte = Mvola(5000, "+261340000000")
    resultat = compte.debiter(10000)
    assert compte.solde == 5000 # Le solde ne doit pas changer
    assert "insuffisant" in resultat

def test_montant_invalide():
    compte = Mvola(10000, "+261340000000")
    resultat = compte.debiter(-500)
    assert "invalide" in resultat

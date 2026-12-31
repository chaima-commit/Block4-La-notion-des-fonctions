def calcul_total(prix, remise=0, frais=5):
    montant_remise = prix * remise / 100
    total = prix - montant_remise + frais
    return float(total)


print(calcul_total(100))
print(calcul_total(100, 10))
print(calcul_total(200, frais=0))
C = 299_792_458  # m/s

# Calculer la distance d'une année-lumière (en mètres)
secondes_par_an = 365.25 * 24 * 3600
annee_lumiere = C * secondes_par_an
print(f"1 année-lumière = {annee_lumiere:.2e} m")

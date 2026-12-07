C = 299_792_458  # m/s

# Calculer la distance d'une année-lumière (en mètres)
secondes_par_an = 365.25 * 24 * 3600
annee_lumiere = C * secondes_par_an
print(f"1 année-lumière = {annee_lumiere:.2e} m")

# Exemple 2 : Vitesse dans l'eau (indice de réfraction n = 1.33)
n_eau = 1.33
v_eau = C / n_eau
print(f"Vitesse dans l'eau : {v_eau:,.0f} m/s")

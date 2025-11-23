import numpy as np
import pandas as pd

def generate_random_sales(min_val, max_val, size):
    """Retourne un tableau NumPy d'entiers aléatoires entre min_val et max_val."""
    return np.random.randint(min_val, max_val + 1, size)

def generate_monthly_sales():
    """Génère les ventes mensuelles pour 4 produits sur 12 mois et les sauvegarde."""
    # Créer les dates mensuelles pour 1 an
    dates = pd.date_range(start='2025-01-01', end='2025-12-01', freq='MS')
    
    # Générer les ventes aléatoires pour chaque produit
    data = {
        'Date': dates,
        'Product_A': generate_random_sales(50, 100, 12),
        'Product_B': generate_random_sales(30, 80, 12),
        'Product_C': generate_random_sales(20, 60, 12),
        'Product_D': generate_random_sales(10, 50, 12)
    }
    
    # Créer le DataFrame
    df = pd.DataFrame(data)
    
    # Sauvegarder initial.csv
    df.to_csv('data/initial.csv', index=False)
    
    return df

import pandas as pd
df = pd.read_csv("notes.csv")
#  ÉTAPE 1 — Nettoyer et préparer les données:
#Nettoyage des noms étudiants
df['noms']= df['noms'].str.lower().str.strip()
#Suppression des notes invalides
df= df[(df['notes'] >= 0) & (df['notes'] <= 20)]
df = df.dropna(subset = ['notes'])
# Normalisation des notes:
note_max = 20
df['notes'] = df['notes'] / note_max * 20
# Catégorisation du niveau des étudiants:
moyennes = df.groupby('noms')['notes'].mean()
def categoriser(moy):
    if moy < 10:
        return 'faible'
    elif moy < 15:
        return 'moyen'
    else:
        return 'excellent'
df = df.merge(moyennes.rename('Moyenne'), on='noms')
df['Categorie'] = df['Moyenne'].apply(categoriser)
# ÉTAPE 2 — Produire des indicateurs clés:
def categoriser(note):
    if note >= 15:
        return 'Excellent'
    elif note >= 10:
        return 'Moyen'
    else:
        return 'Faible'
df['Categorie'] = df['notes'].apply(categoriser)
df_stats = df.groupby('Categorie')['notes'].agg(['count', 'mean', 'max'])
df_stats.columns = ['Nombre_Etudiants', 'Moyenne_Generale', 'Meilleure_Note']
#Taux de présence moyen
h = 35
df['taux_presence'] = (h - df['abssence']) / h 
# ÉTAPE 3 — Mettre en avant l’important:
#Les meilleurs étudiants
df_excellent_students = df[df['notes'] > 16]
print(df_excellent_students)
#Les étudiants en difficulté
df_en_difficulte = df[(df['notes'] < 10) & (df['taux_presence'] < 0.5)]
print(df_en_difficulte)    
# ÉTAPE 4 — Créer le rapport journalier:
#Le rapport contient :
print(f"df_moyenne_general = {df['notes'].mean()}")
print(f"df_meilleur_note = {df['notes'].max()}")
print(f"df_etudiants_presents ={len(df[df['taux_presence'] >= 0.5])}")
print(f"\nRépartition par niveau : {df['Categorie'].value_counts()}")
print(f"\nLes étudiants en difficulté sont :\n{df_en_difficulte[['noms', 'notes', 'taux_presence']]}")
print(f"\nLes meilleurs étudiants sont :\n{df_excellent_students[['noms', 'notes']]}")
# ÉTAPE 5 — Automatiser tout le processus

def systeme_reporting():

    import pandas as pd
    
    df = pd.read_csv("notes.csv")
    
    # exploration des donees:
    print(df.head())
    print(df.info())
    print(df.columns)
    print(df.shape)
    
    #  ÉTAPE 1 — Nettoyer et préparer les données:
    
    # Nettoyage des noms étudiants
    df['noms']= df['noms'].str.lower().str.strip()
    
    # Suppression des notes invalides
    df= df[(df['notes'] >= 0) & (df['notes'] <= 20)]
    df = df.dropna(subset = ['notes'])
    
    # Normalisation des notes:
    note_max = 20
    df['notes'] = df['notes'] / note_max * 20
    
    # Catégorisation du niveau des étudiants
    def categoriser(note):
        if note >= 15:
            return 'Excellent'
        elif note >= 10:
            return 'Moyen'
        else:
            return 'Faible'
    
    df['Categorie'] = df['notes'].apply(categoriser)
    
    # ÉTAPE 2 — Produire des indicateurs clés:
    df_stats = df.groupby('Categorie')['notes'].agg(['count', 'mean', 'max'])
    df_stats.columns = ['Nombre_Etudiants', 'Moyenne_Generale', 'Meilleure_Note']
    
    # Taux de présence moyen
    h = 35
    df['taux_presence'] = (h - df['abssence']) / h 
    
    # ÉTAPE 3 — Mettre en avant l’important:
    
    # Les meilleurs étudiants
    df_excellent_students = df[df['notes'] > 16]
    
    # Les étudiants en difficulté
    df_en_difficulte = df[(df['notes'] < 10) & (df['taux_presence'] < 0.5)]
    
    # ÉTAPE 4 — Créer le rapport journalier:
    
    print(f"df_moyenne_general = {df['notes'].mean()}")
    print(f"df_meilleur_note = {df['notes'].max()}")
    print(f"df_etudiants_presents ={len(df[df['taux_presence'] >= 0.5])}")
    print(f"\nRépartition par niveau : {df['Categorie'].value_counts()}")
    print(f"\nLes étudiants en difficulté sont :\n{df_en_difficulte[['noms', 'notes', 'taux_presence']]}")
    print(f"\nLes meilleurs étudiants sont :\n{df_excellent_students[['noms', 'notes']]}")

# lancement automatique du systeme
if __name__ == "__main__":
    systeme_reporting()
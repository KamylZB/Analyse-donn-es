######################################
# Récupération des données du graphe #
######################################
'''
Quatre fichiers tabulaires csv :

    - aretes.csv : les lignes correspondent aux arêtes. Une colonne distance a été ajoutée
      par rapport au fichier original.
    - sommets.csv : les lignes correspondent aux sommets du graphe.
    - matrice_poids.csv: matrice des poids-distances, telle que définie dans le cours pour 
      l'algorithme de Floyd-Warshall (0 dans la diagonale, inf pour les arcs absents)
      Les index et les noms de colonnes correspondent aux identifiants des sommets.
    - matrice_adjacence.csv : matrice d'adjacence. Les lignes et les colonnes correspondent aux identifiants des sommets.

Deux fichiers json, pour une importation directe dans des dictionnaires :

    - dicsucc.json : pour récupérer le dictionnaire des successeurs
    - dicsuccdist.json : pour récupérer les successeurs et les distances
'''
##########################################################
# Importation des bibliothèques et répertoire par défaut #
##########################################################
import pandas as pd
import numpy as np
import json
import os
from math import sin, cos, acos, pi, floor
import matplotlib.pyplot as plt
import time

os.chdir(r'C:\INFO\S2.02 RHUNE')

############################################################
# Calcul de la  distance entre deux points A et B dont     #
# on connait la lattitude et la longitude                  #
# Cette fonction a été utilisé pour calculer les distances #
############################################################
# https://fr.wikipedia.org/wiki/Distance_du_grand_cercle
'''La distance du grand cercle, également appelée distance orthodromique, 
est la plus courte distance entre deux points sur une sphère. 
La surface de la Terre étant approximativement sphérique, 
la distance du grand cercle est généralement employée pour mesurer 
la distance entre deux points à sa surface, à partir de leur longitude et leur latitude.'''
def distanceGPS(latA,latB,longA,longB):
    # Conversions des latitudes en radians
    ltA=latA/180*pi
    ltB=latB/180*pi
    loA=longA/180*pi
    loB=longB/180*pi
    # Rayon de la terre en mètres (sphère IAG-GRS80)
    RT = 6378137
    # angle en radians entre les 2 points 
    S = acos(round(sin(ltA)*sin(ltB) + cos(ltA)*cos(ltB)*cos(abs(loB-loA)),14))
    # distance entre les 2 points, comptée sur un arc de grand cercle
    return S*RT


################################
#            IMPORT            #
################################

# Importation des csv
df_aretes = pd.read_csv("aretes.csv",index_col = 0, sep =';')
df_sommets = pd.read_csv("sommets.csv", index_col = 0, sep = ';')

df_matpoids = pd.read_csv("matrice_poids.csv", index_col = 0, sep = ';')
df_matpoids.columns = df_matpoids.index

df_matadj = pd.read_csv("matrice_adjacence.csv", index_col = 0, sep = ';')
df_matadj.columns = df_matadj.index


#Importation des json (par défaut les clés sont importées sous forme de chaînes de caractères, on corrige)

#############################
# Dictionnaire dicsucc.json #
#############################
with open("dicsucc.json", "r") as fichier:
    dicsucc = json.load(fichier)
# Convertir les clés en entiers
dicsucc = {int(k): v for k, v in dicsucc.items()}

#################################
# Dictionnaire dicsuccdist.json #
#################################
with open("dicsuccdist.json", "r") as fichier:
    dicsuccdist = json.load(fichier)
# Convertir les clés en entiers
dicsuccdist = {int(k): v for k, v in dicsuccdist.items()}


##############
# Complément #
##############

# transformation dataframe matrice des poids en tableau numpy   
tableau_poids = np.array(df_matpoids)

# transformation matrice des poids en liste de liste
n = len(tableau_poids)
liste_poids = [[tableau_poids[i, j] for j in range(n)] for i in range(n)]

# Correspondance indice <--> identifiant pour chaque sommet
# On peut éventuelleùent définir des fonctions ou des dictionnaires de corresponances
# Exemple : 
# les dictionnaires de correspondance
correspindsom = {}
correspsomind = {}
i = 0
for som in df_sommets.index : 
    correspindsom[i] = som
    correspsomind[som] = i
    i = i+1

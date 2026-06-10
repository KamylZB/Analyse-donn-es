import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
# Dossier source (à modifier)
os.chdir('F:\Downloads')


voies = pd.read_table('voies.csv', sep=',', decimal='.', index_col=0)
# Liste des sommets du graphe
def lister_sommets(df):
    index = []
    for i in range (len(df)):
        if eval(df.iloc[i,5]).pop(0) not in index:
            index.append(eval(df.iloc[i,5]).pop(0))
        if eval(df.iloc[i,5]).pop(-1) not in index:
            index.append(eval(df.iloc[i,5]).pop(-1))
    return index

lst_sommet = lister_sommets(voies)


# Matrice d'adjacence
def dfVoiesToMat(df):
    index = []
    for i in range (len(df)):
        if eval(df.iloc[i,5]).pop(0) not in index:
            index.append(eval(df.iloc[i,5]).pop(0))
        if eval(df.iloc[i,5]).pop(-1) not in index:
            index.append(eval(df.iloc[i,5]).pop(-1))
    n = len(index)
    M = [[0 for j in range(n)] for i in range (n)]
    for i in range(n):
        M[i][index.index(eval(df.iloc[i,5]).pop(-1))] = 1
        M[index.index(eval(df.iloc[i,5]).pop(-1))][i] = 1
    return M

matAdj = dfVoiesToMat(voies)



# Dictionnaire (avec matrice d'adjacence et liste des sommets)
def dico_succ(mat,lst_som):
    dico = {}
    for i in range(len(mat)):
        dico[lst_som[i]] = []
        for j in range(len(mat[i])):
            if mat[i][j] == 1:
                dico[lst_som[i]].append(lst_som[j])
    return dico

dic = dico_succ(matAdj, lst_sommet)

print(dic)

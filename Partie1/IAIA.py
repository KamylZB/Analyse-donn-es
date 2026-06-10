# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 10:27:11 2026

@author: kbelhaouas
"""
import pandas as pd
import numpy as np
import json
import os
from math import sin, cos, acos, pi, floor
import matplotlib.pyplot as plt
import time
os.chdir(r'F:\IUT\BUT1\S2\S2.02_exploration-algo')

df_aretes = pd.read_csv("aretes.csv",index_col = 0, sep =';')
df_sommets = pd.read_csv("sommets.csv", index_col = 0, sep = ';')

df_matpoids = pd.read_csv("matrice_poids.csv", index_col = 0, sep = ';')
df_matpoids.columns = df_matpoids.index

df_matadj = pd.read_csv("matrice_adjacence.csv", index_col = 0, sep = ';')
df_matadj.columns = df_matadj.index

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


def lister_sommets(df):
    index = []
    for i in range (len(df)):
        if eval(df.iloc[i,5]).pop(0) not in index:
            index.append(eval(df.iloc[i,5]).pop(0))
        if eval(df.iloc[i,5]).pop(-1) not in index:
            index.append(eval(df.iloc[i,5]).pop(-1))
    return index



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



##############################################################################
##############################################################################
##############################################################################
##############################################################################
##############################################################################

# Correspondance indice <--> identifiant pour chaque sommet
# On peut éventuelleùent définir des fonctions ou des dictionnaires de corresponances
# Exemple : 
# les dictionnaires de correspondance
correspindsom = {}
correspsomind = {}
i = 0
for som in dicsucc : 
    correspindsom[i] = som
    correspsomind[som] = i
    i = i+1



def succ(M,s):
    cac = []
    for i in range(len(M)):
        if M[s][i] == 1:
            cac.append(i)
    return cac
rhune = 11887639061

def parcours_profondeur_Mat(df_matadj,rhune):
    mat = []
    vu= []
    pile= [rhune]
    for i in range(len(df_matadj)):
        vu.append(False)
    while pile != []:
        s = pile.pop(-1)
        
        for som in dicsucc[s]:
            if vu[correspsomind[som]]==False :
                vu[correspsomind[som]]=True
                mat.append(correspindsom[correspsomind[som]])
                pile.append(som)
    return mat

def parcours_profondeur_Vu(df_matadj,rhune):
    mat = []
    vu= []
    pile= [rhune]
    for i in range(len(df_matadj)):
        vu.append(False)
    while pile != []:
        s = pile.pop(-1)
        
        for som in dicsucc[s]:
            if vu[correspsomind[som]]==False :
                vu[correspsomind[som]]=True
                mat.append(correspindsom[correspsomind[som]])
                pile.append(som)
    return vu

print(correspindsom)
print(correspsomind)
print(df_matadj)
print(dicsucc)

mat = parcours_profondeur_Mat(df_matadj,rhune)
vu = parcours_profondeur_Vu(df_matadj,rhune)

df_matadj_nettoye = df_matadj.loc[vu,vu]


##########################################################
################# Semaine 3 ##############################
##########################################################

# Creer le code pour parcourir le dataframe, ou une liste séparée pour trouver le chemin le plus cours, Dijkstra

dist = {'A':3,'B':8,'C':12,'D':2,'E':0,'F':float('inf'),'G':7,'H':4}
print(dist.keys())

def extract_min(dist):
    x = float('inf')
    lst = []
    for i in dist.keys():
        if dist[i] <= x:
            x = dist[i]
            print(dist[i])
    return x

extract_min(dist)

atraiter = ['A','B', 'C', 'F', 'G', 'H']

def extract_min(dist, atraiter):
    x = float('inf')
    sommet_min = None
    for key in atraiter:
        if dist[key] < x:
            x = dist[key]
            sommet_min = key
    return sommet_min
    
extract_min(dist,atraiter)

pred = {'A':['B', 'C', 'F'],'B':['G', 'H'],'C':['A','B'],'D':['E'],'E':['D','G'],'F':['A','B', 'C', 'F', 'G', 'H'],'G':['B', 'C', 'F','H'],'H':['B','G']}
dep = 'A'
arr = 'G'


##############################################################################
##############################################################################
dist = dicsuccdist.iloc[2]

def dijkstra(dicsuccdist,dep):
    atraiter = []
    dist = {}
    pred = {}
    for key in dicsuccdist: 
        pred[key] = None
        dist[key] = float('inf')
        atraiter.append(key)
    dist[dep] = 0    
    while atraiter != []:
        s = extract_min(dist,atraiter)
        if s is None:
            break
        atraiter.remove(s)
        for paddle in dicsuccdist[s]:
            poids=paddle[1]
            succ = paddle[0]
            if dist[succ]>dist[s]+poids:
                dist[succ] = dist[s]+poids 
                pred[succ] = s
    return dist,pred

lst = dijkstra(dicsuccdist, dep)

gaga = dicsuccdist[253933700][0][1]
        
print(gaga)


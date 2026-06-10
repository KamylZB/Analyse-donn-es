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
os.chdir(r'F:\IUT\BUT1\S2\S2.02_exploration-algo\Partie1')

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


# Test Dijkstra
dictest = {'A' : [['B',4],['C',7]], 'B':[['D',9],['E',8]], 'C':[['D',5],['E',8]],'D':[['F',3]],'E':[['D',2],['F',2]],'F':[]}
lst = dijkstra(dictest, 'A')
print(dictest['B'][0])
print(dicsuccdist[253933700][0])

print(dictest)
print(rhune)
##############################################################################
##############################################################################

def nettoyer_dic(diction):
    for i in diction:
        if i not in df_matadj_nettoye.loc('id'):
            del dicsuccdist[i]
    return 0

nettoyer_dic(dicsuccdist)
    


def dijkstra(dicsuccdist,dep):
    vbahfue = time.time()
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
    print(time.time()-vbahfue)
    return dist,pred

lst = dijkstra(dicsuccdist, rhune)
print(lst[1][rhune])


def reconstitution(pred, rhune, arr):
    scour = arr
    lstSom = []
    while scour!=rhune:
        lstSom.append(scour)
        scour = pred[scour]
    lstSom.append(rhune)
    return lstSom

placedesars = 255240960
print(rhune)

lstSom = reconstitution(lst[1], rhune, placedesars)

def astar(dicsuccdist,dep):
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

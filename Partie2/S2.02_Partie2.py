# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 10:27:11 2026

@author: kbelhaouas
"""

import pandas as pd
import numpy as np
import json
import os
os.chdir(r'F:\IUT\BUT1\S2\S2.02_exploration-algo\Partie1')
from math import sin, cos, acos, pi, floor
import matplotlib.pyplot as plt
import time
from graphics import *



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

mat = parcours_profondeur_Mat(df_matadj,rhune)
vu = parcours_profondeur_Vu(df_matadj,rhune)

df_matadj_nettoye = df_matadj.loc[vu,vu]


def extract_min(dist, atraiter):
    x = float('inf')
    sommet_min = None
    for key in atraiter:
        if dist[key] < x:
            x = dist[key]
            sommet_min = key
    return sommet_min




Rhune = 11887639061

rhune = Image(Point(100,100),"laRhune.png")

rhuneWidth = rhune.getWidth()
rhuneHeight = rhune.getHeight()

# Coordonnées GPS de l'image
coordHautDroite = [43.35002, -1.572983]
coordBasGauche = [43.27846, -1.73344]

latTop = coordHautDroite[0]
lonRight = coordHautDroite[1]

latBottom = coordBasGauche[0]
lonLeft = coordBasGauche[1]

# Taille GPS couverte
gpsWidth = lonRight - lonLeft
gpsHeight = latTop - latBottom

# Ratios
ratioX = rhuneWidth / gpsWidth
ratioY = rhuneHeight / gpsHeight

print(ratioX)
print(ratioY)

# Conversion GPS -> pixels
pxX = (df_sommets.loc[Rhune, "lon"] - lonLeft) * ratioX
pxY = (latTop - df_sommets.loc[Rhune, "lat"]) * ratioY

print(pxX)
print(pxY)



def reconstitution(pred, rhune, arr):
    scour = arr
    lstSom = []
    while scour!=rhune:
        lstSom.append(scour)
        scour = pred[scour]
    lstSom.append(rhune)
    return lstSom

def affichSommet(win,df_sommets):
    for key in df_matadj_nettoye.index:  
        coorX = (df_sommets.loc[key, "lon"] - lonLeft) * ratioX
        coorY = (latTop - df_sommets.loc[key, "lat"]) * ratioY
        # Fix: Use the newly calculated coorX and coorY, not the global pxX/pxY
        
        for val in dicsucc[key]:
            coorXSecond = (df_sommets.loc[val, "lon"] - lonLeft) * ratioX
            coorYSecond = (latTop - df_sommets.loc[val, "lat"]) * ratioY
            aLine = Line(Point(coorX, coorY), Point(coorXSecond, coorYSecond))
            aLine.setFill("black")
            aLine.draw(win)
        sommet = Circle(Point(coorX, coorY),3)
        sommet.setOutline("black")
        sommet.setFill("yellow")
        sommet.draw(win)


def dijkstraAffichage(dicsuccdist,dep,win):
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
        
        
        for key in df_matadj_nettoye.index:  
            coorX = (df_sommets.loc[key, "lon"] - lonLeft) * ratioX
            coorY = (latTop - df_sommets.loc[key, "lat"]) * ratioY
    
            aLine = Line(Point(coorX, coorY), Point(coorXSecond, coorYSecond),)
            aLine.setFill("blue")
            aLine.draw(win)
            
        
        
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

def main():
    win = GraphWin("My Circle", rhuneWidth, rhuneHeight, False)
    img = Image(Point(rhuneWidth / 2, rhuneHeight / 2), "laRhune.png")
    img.draw(win)
    
    affichSommet(win, df_sommets)
    dijkstraAffichage(dicsuccdist, Rhune, win)
    
    sommet = Circle(Point(pxX, pxY), 5)
    sommet.setFill("red")
    sommet.draw(win)
    
    win.getMouse()
    win.close()

main()


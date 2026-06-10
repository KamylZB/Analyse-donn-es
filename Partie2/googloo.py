# -*- coding: utf-8 -*-
"""
Created on Tue Jun  2 15:48:20 2026

@author: kbelhaouas
"""

import pandas as pd
import json
import os

import time

os.chdir(r'F:\IUT\BUT1\S2\S2.02_exploration-algo\Partie1')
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
        M[i][index.indeeval(df.iloc[i,5]).pop(-1)] = 1
        M[index.indeeval(df.iloc[i,5]).pop(-1)][i] = 1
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
PlaceDeSare = 255240960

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



# Conversion GPS -> pixels
pxX = (df_sommets.loc[Rhune, "lon"] - lonLeft) * ratioX
pxY = (latTop - df_sommets.loc[Rhune, "lat"]) * ratioY

def dijkstraCarte(dicsuccdist, dep, win):
    atraiter = []
    ordreDj=[]
    dist = {}
    pred = {}
    for key in dicsuccdist:
        pred[key] = False
        dist[key] = float('inf')
        atraiter.append(key)
    dist[dep] = 0
    while atraiter != []:
        s = extract_min(dist, atraiter)
        if s is None:
            break
        atraiter.remove(s)
        ordreDj.append(s)
        for paddle in dicsuccdist[s]:
            poids = paddle[1]
            succ = paddle[0]
            if dist[succ] > dist[s] + poids:
                dist[succ] = dist[s] + poids
                pred[succ] = s
    return dist, pred,ordreDj

    

def reconstitution(pred, rhune, arr):
    scour = arr
    lstSom = []
    while scour!=rhune:
        lstSom.append(scour)
        scour = pred[scour]
    lstSom.append(rhune)
    return lstSom

def afficherVoies(key,coorX, coorY, win):
    for val in dicsucc[key]:
        coorXSecond = (df_sommets_nettoye.loc[val, "lon"] - lonLeft) * ratioX
        coorYSecond = (latTop - df_sommets_nettoye.loc[val, "lat"]) * ratioY
        aLine = Line(Point(coorX, coorY), Point(coorXSecond, coorYSecond))
        aLine.setFill("blue")
        aLine.setWidth(2)
        aLine.draw(win)

def affichSommetArete(win,df_sommets_nettoye):
    for key in df_matadj_nettoye.index: 
        coorX = (df_sommets_nettoye.loc[key, "lon"] - lonLeft) * ratioX
        coorY = (latTop - df_sommets_nettoye.loc[key, "lat"]) * ratioY
        afficherVoies(key, coorX, coorY, win) 
        sommet = Circle(Point(coorX, coorY), 3)
        sommet.setOutline("black")
        sommet.setFill("grey")
        sommet.draw(win)

        # Fix: Use the newly calculated coorX and coorY, not the global pxX/pxY
        
        
def affichSommetAreteReconstitution(win, lstSom):
    # Affiche les sommets en rouge
    for key in lstSom:  
        coorX = (df_sommets_nettoye.loc[key, "lon"] - lonLeft) * ratioX
        coorY = (latTop - df_sommets_nettoye.loc[key, "lat"]) * ratioY
        sommet = Circle(Point(coorX, coorY), 3)
        sommet.setOutline("black")
        sommet.setFill("red")
        sommet.draw(win)
        update(50)
    
    # Affiche les lignes entre sommets consécutifs
    for i in range(len(lstSom) - 1):
        coorX = (df_sommets_nettoye.loc[lstSom[i], "lon"] - lonLeft) * ratioX
        coorY = (latTop - df_sommets_nettoye.loc[lstSom[i], "lat"]) * ratioY
        coorXSecond = (df_sommets_nettoye.loc[lstSom[i+1], "lon"] - lonLeft) * ratioX  # ✅ i+1 pas compteur+1
        coorYSecond = (latTop - df_sommets_nettoye.loc[lstSom[i+1], "lat"]) * ratioY
        voie = Line(Point(coorX, coorY), Point(coorXSecond, coorYSecond))
        voie.setFill("red")
        voie.draw(win)
        update(50)
        
        
def afficherDJ(win, dijkstraOrdre):
    for key in dijkstraOrdre:  
        coorX = (df_sommets_nettoye.loc[key, "lon"] - lonLeft) * ratioX
        coorY = (latTop - df_sommets_nettoye.loc[key, "lat"]) * ratioY
        sommet = Circle(Point(coorX, coorY), 3)
        sommet.setOutline("black")
        sommet.setFill("blue")
        sommet.draw(win)
        afficherVoies(key,coorX,coorY, win)
    update()
    

    
    

    


    

    
def main():
    win = GraphWin("My Circle", rhuneWidth, rhuneHeight, False)
    img = Image(Point(rhuneWidth / 2, rhuneHeight / 2), "laRhune.png")
    img.draw(win)
    
    affichSommetArete(win, df_sommets_nettoye)
    sommet = Circle(Point(pxX, pxY), 5)
    sommet.setFill("red")
    sommet.draw(win)
    
    dijkstraRes = dijkstraCarte(dicsuccdist,Rhune,win)
    win.getMouse()
    afficherDJ(win,dijkstraRes[2])
    
    #crotte = reconstitutionAffichage(dijkstraRes)
    lstSom=reconstitution(dijkstraRes[1], Rhune, PlaceDeSare)
    win.getMouse()

    affichSommetAreteReconstitution(win,lstSom)
    win.getMouse()
    win.close()
main()

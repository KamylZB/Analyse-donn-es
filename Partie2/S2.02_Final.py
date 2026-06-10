import pandas as pd
import json
import os

import time

os.chdir(r'F:\IUT\BUT1\S2\S2.02_exploration-algo')
from graphics import *


Rhune = 11887639061
PlaceDeSare = 255240960
Ardizokokolepoa=1778701689
BrechedAthekaleun=943602824
ColdIbardin=6765204693
ColdeSaintIgnace=11504233885
ColdesAbeilles=2060603066
DeskargahandikoLepoa=705892926
Erleenlepoa=2184295642
Errepausukolepoa=943603624
KondendiagakoLepoa=1627135855
Landaganetakolepoa=2532852365
Okalarrebunkerra=10095742200
Olhette=705826604
PlacedAscain=13131521005
PortdeLizuniaga=255237930
Sare=954312037
Usategieta=1778699817
Vera=2284821765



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
        coorXSecond = (df_sommets.loc[val, "lon"] - lonLeft) * ratioX
        coorYSecond = (latTop - df_sommets.loc[val, "lat"]) * ratioY
        aLine = Line(Point(coorX, coorY), Point(coorXSecond, coorYSecond))
        aLine.setFill("black")
        aLine.setWidth(2)
        aLine.draw(win)

def affichSommetArete(win,df_sommets):
    for key in df_matadj_nettoye.index: 
        coorX = (df_sommets.loc[key, "lon"] - lonLeft) * ratioX
        coorY = (latTop - df_sommets.loc[key, "lat"]) * ratioY
        afficherVoies(key, coorX, coorY, win) 
        sommet = Circle(Point(coorX, coorY), 3)
        sommet.setOutline("black")
        sommet.setFill("yellow")
        sommet.draw(win)

def affichSommetAreteReconstitution(win, lstSom):
    
    # Affiche les lignes entre sommets consécutifs
    for i in range(len(lstSom) - 1):
        coorX = (df_sommets.loc[lstSom[i], "lon"] - lonLeft) * ratioX
        coorY = (latTop - df_sommets.loc[lstSom[i], "lat"]) * ratioY
        coorXSecond = (df_sommets.loc[lstSom[i+1], "lon"] - lonLeft) * ratioX
        coorYSecond = (latTop - df_sommets.loc[lstSom[i+1], "lat"]) * ratioY
        voie = Line(Point(coorX, coorY), Point(coorXSecond, coorYSecond))
        voie.setFill("red")
        voie.setWidth(3)
        voie.draw(win)
        sommet = Circle(Point(coorX, coorY), 3)
        sommet.setOutline("black")
        sommet.setFill("red")
        sommet.draw(win)
        update(50)





def afficherDJ1(win, dijkstraOrdre):
    for key in dijkstraOrdre:
        coorX = (df_sommets.loc[key, "lon"] - lonLeft) * ratioX
        coorY = (latTop - df_sommets.loc[key, "lat"]) * ratioY
        
        sommet = Circle(Point(coorX, coorY), 3)
        sommet.setOutline("black")
        sommet.setFill("black")
        
        for val in dicsucc[key]:
            coorXSecond = (df_sommets.loc[val, "lon"] - lonLeft) * ratioX
            coorYSecond = (latTop - df_sommets.loc[val, "lat"]) * ratioY
            
            aLine = Line(Point(coorX, coorY), Point(coorXSecond, coorYSecond))
            aLine.setFill("blue1")
            aLine.setWidth(2)
            aLine.draw(win)
        
        sommet.draw(win)
        
        update(60)



def afficherDJ0(win, dijkstraOrdre):
    
    for key in dijkstraOrdre:  
        coorX = (df_sommets.loc[key, "lon"] - lonLeft) * ratioX
        coorY = (latTop - df_sommets.loc[key, "lat"]) * ratioY
        sommet = Circle(Point(coorX, coorY), 3)
        sommet.setOutline("black")
        sommet.setFill("gray")
        for val in dicsucc[key]:
            coorXSecond = (df_sommets.loc[val, "lon"] - lonLeft) * ratioX
            coorYSecond = (latTop - df_sommets.loc[val, "lat"]) * ratioY
            aLine = Line(Point(coorX, coorY), Point(coorXSecond, coorYSecond))
            aLine.setFill("blue2")
            aLine.setWidth(2)
            aLine.draw(win)
        sommet.draw(win)
    update()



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

def dijkstraCarte2(dicsuccdist, dep):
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






def main():
    print("Choisissez si vous voulez afficher la carte ou pas : ")
    print("""
             A) Oui
             B) Non 
             C) Quitter""")
    
    
    
    q4 = input('Votre choix : ')
    if q4 =="C":
        print("Aurevoir")
        return;
    
    if q4 == "A":
        print("Choisissez comment afficher le graphe Dijkstra :")
        print("""
                 A) Afficher le djikstra sommet par sommet
                 B) Afficher le djikstra immédiatement
                 C) Quitter""")
        q1 = input('Votre choix : ')
    
    
    
    
    
    print("""Entrez un nom de depart parmis :
          1)Rhune
          2)PlaceDeSare
          3)Ardizokokolepoa
          4)BrechedAthekaleun
          5)ColdIbardin
          6)ColdeSaintIgnace
          7)ColdesAbeilles
          8)DeskargahandikoLepoa
          9)Erleenlepoa
          10)Errepausukolepoa
          11)KondendiagakoLepoa
          12)Landaganetakolepoa
          13)Okalarrebunkerra
          14)Olhette
          15)PlacedAscain
          16)PortdeLizuniaga
          17)Sare
          18)Usategieta
          19)Vera
          """)
          
    q2_string = input("Votre choix de sommet de depart : ")
    
    print("""Entrez un nom d'arrivée parmis :
          1)Rhune
          2)PlaceDeSare
          3)Ardizokokolepoa
          4)BrechedAthekaleun
          5)ColdIbardin
          6)ColdeSaintIgnace
          7)ColdesAbeilles
          8)DeskargahandikoLepoa
          9)Erleenlepoa
          10)Errepausukolepoa
          11)KondendiagakoLepoa
          12)Landaganetakolepoa
          13)Okalarrebunkerra
          14)Olhette
          15)PlacedAscain
          16)PortdeLizuniaga
          17)Sare
          18)Usategieta
          19)Vera
          """)
          
    q3_string = input("Votre choix de sommet de d'arrivee : ")
    
    # Dictionnaire de correspondance chaîne de caractères -> ID numérique
    noms_vers_ids = {
        "1": Rhune,
        "2": PlaceDeSare,
        "3": Ardizokokolepoa,
        "4": BrechedAthekaleun,
        "5": ColdIbardin,
        "6": ColdeSaintIgnace,
        "7": ColdesAbeilles,
        "8": DeskargahandikoLepoa,
        "9": Erleenlepoa,
        "10": Errepausukolepoa,
        "11": KondendiagakoLepoa,
        "12": Landaganetakolepoa,
        "13": Okalarrebunkerra,
        "14": Olhette,
        "15": PlacedAscain,
        "16": PortdeLizuniaga,
        "17": Sare,
        "18": Usategieta,
        "19": Vera
    }
    
    # Conversion des saisies en IDs réels pour éviter le KeyError
    q2 = noms_vers_ids[q2_string]
    q3 = noms_vers_ids[q3_string]
    
    
    if q4 == 'B':
        dijkstraRes2=dijkstraCarte2(dicsuccdist,q2)
        print(dijkstraRes2[0])
        print(dijkstraRes2[1])
        
    
    elif q4 == 'A':
        win = GraphWin("La Rhune", rhuneWidth, rhuneHeight, False)
        dijkstraRes = dijkstraCarte(dicsuccdist, q2, win)
        img = Image(Point(rhuneWidth / 2, rhuneHeight / 2), "laRhune.png")
        img.draw(win)
        affichSommetArete(win, df_sommets)
        sommet = Circle(Point(pxX, pxY), 5)
        sommet.setFill("red")
        sommet.draw(win)
        # Exécution de Dijkstra avec l'ID de départ numérique
        dijkstraRes = dijkstraCarte(dicsuccdist, q2, win)
        win.getMouse()
        
        if q1 == 'A':
            afficherDJ1(win, dijkstraRes[2])
        elif q1 == 'B':
            afficherDJ0(win, dijkstraRes[2])
        elif q1 == 'C':
            return 0
        else:
            print("Mauvaise valeure entree")
        
       
        sommet = Circle(Point(pxX, pxY), 5)
        sommet.setFill("red")
        sommet.draw(win) #Réaffichage de la rhune car cacher avec les autres sommets
        # Reconstitution du chemin le plus court
        lstSom = reconstitution(dijkstraRes[1], q2, q3)
        win.getMouse()
        
        affichSommetAreteReconstitution(win, lstSom)
        win.getMouse()
        win.close()
    
    return main()
    
    
main()

import pandas as pd
import matplotlib.pyplot as plt
import os

os.chdir('F:\Downloads')
df2=pd.read_table('points.csv',sep=",", index_col = 0)
df=pd.read_table('voies.csv',sep=",", index_col = 0)


#Creer liste sommets
lsSommet = []
for i in df.index:
    bol = eval(df.loc[i,'lstpoints'])
    if bol[0] not in lsSommet:
        lsSommet.append(bol[0])
    if bol[-1] not in lsSommet:
        lsSommet.append(bol[-1])
        

#Creer matrice adjacence


#######################################################################################
#######################################################################################
#######################################################################################
#######################################################################################
#######################################################################################
#######################################################################################

def lst_succ(M,s):
lst=[]
n=len(M)
for j in range(n):
if M[s][j]==1:
lst.append(j)
return(lst)
print(lst_succ(M,0))
def parcours_largeur(Mat,s0):
 n=len(Mat)
 pred=[None]*n
 vu=[False]*n
 vu[s0]=True
 file=[s0]
 while file!=[]:
 s=file.pop(0)
 for succ in lst_succ(Mat,s):
 if vu[succ]==False:
 vu[succ]=True
 pred[succ]=s
 file.append(succ)
 return(pr
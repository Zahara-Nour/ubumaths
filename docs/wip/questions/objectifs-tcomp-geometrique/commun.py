"""Situations et calculs partagés par les quatre groupes (loi géométrique)."""
import math
from lib import *
GEO='Probabilités > Autres lois > loi géométrique'; MEM='Probabilités > Autres lois > absence de mémoire'; ESP='Probabilités > Variables aléatoires > espérance'
def NX3(x): return 'floor(1000*(%s)) != 1000*(%s)'%(x,x)   # la valeur ne tombe pas juste : « environ » est vrai
ARR="Arrondis au millième."
FRA="Réponds par une fraction."
# (phrase, variables, p, texte de p, texte de 1 − p, nom d'un essai au pluriel)
DE=("On lance un dé équilibré à ${{n}}$ faces, numérotées de $1$ à ${{n}}$, jusqu'à obtenir le ${{n}}$.",{'n':'4|6'},'1/n','{{eval:1/n}}','{{eval:1-1/n}}','lancers')
URNE=("Une urne contient ${{r}}$ boules rouges et ${{b}}$ boules blanches. On tire une boule, on la remet, et on recommence jusqu'à tirer une boule rouge.",{'r':'1..2','b':'3..5'},'r/(r+b)','{{eval:r/(r+b)}}','{{eval:b/(r+b)}}','tirages')
TIR=("Une basketteuse marque chaque lancer franc avec la probabilité ${{eval:a/10;d}}$, indépendamment des autres. Elle lance jusqu'à son premier panier.",{'a':'2|3|4|6'},'a/10','{{eval:a/10;d}}','{{eval:1-a/10;d}}','lancers')
APPEL=("Un vendeur appelle des clients un par un. Chacun **refuse** son offre avec la probabilité ${{eval:1-a/10;d}}$, indépendamment des autres. Il s'arrête au premier client qui accepte.",{'a':'1|2|3|4'},'a/10','{{eval:a/10;d}}','{{eval:1-a/10;d}}','appels')

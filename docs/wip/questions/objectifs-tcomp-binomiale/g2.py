# Groupes 2 à 4, dossier « loi » : O6, O13, O22
from lib import *
G='loi'
BER='Probabilités > Loi binomiale > schéma de Bernoulli'; PAS='Dénombrement > Combinaisons > triangle de Pascal'; BIN='Probabilités > Loi binomiale'
CO="Coche toutes les variables aléatoires qui suivent une **loi de Bernoulli**."
H6="Quelles valeurs $X$ peut-elle prendre ? Une variable de Bernoulli ne prend que les valeurs $0$ et $1$."
def ber(o1,o2,f1,f2,f3,steps):
    return V(P(CO,'```choix\nplusieurs: oui\n'+'\n'.join('- '+x for x in (o1,o2,f1[0],f2[0],f3[0]))+'\n```'),{},
      B('0;1',*[(str(i+2),f[1],f[2]) for i,f in enumerate((f1,f2,f3))]),steps,H6)
GA=lambda g:('Gain au lieu de 1',"Ce gain vaut $%s$ ou $0$ : une variable de Bernoulli vaut $1$ ou $0$."%g)
NB=lambda n:('Nombre de succès',"$X$ compte les succès sur $%s$ épreuves : elle peut valoir $2$ ou $3$."%n)
NU=lambda t:('Plus de deux valeurs',t)
FIN="Une variable qui vaut $1$ en cas de succès et $0$ en cas d'échec, pour **une seule** épreuve, suit une loi de Bernoulli."
M(G,'O06-variables-de-bernoulli',"Reconnaître une variable de Bernoulli","Deux variables à cocher ; pièges : un gain, un nombre de succès, plus de deux valeurs.",BER,'TCOMP-286',1,60,[
 ber("On lance un dé. $X$ vaut $1$ si l'on obtient « $6$ », et $0$ sinon.","On choisit un élève au hasard dans un lycée. $X$ vaut $1$ s'il est externe, et $0$ sinon.",
   ("On lance un dé. On gagne $5$ € si l'on obtient « $6$ », et rien sinon. $X$ est le gain en euros.",*GA('5')),("On lance une pièce dix fois. $X$ est le nombre de « pile » obtenus.",*NB('10')),("On lance un dé. $X$ est le numéro obtenu.",*NU("Le numéro d'un dé peut prendre six valeurs, pas seulement $0$ et $1$.")),
   [FIN,"Le gain vaut $5$ ou $0$, le nombre de « pile » va de $0$ à $10$, et le numéro du dé va de $1$ à $6$ : ce ne sont pas des lois de Bernoulli."]),
 ber("On prélève une ampoule au hasard. $X$ vaut $1$ si elle a un défaut, et $0$ sinon.","On tire une carte. $X$ vaut $0$ si c'est un cœur, et $1$ sinon.",
   ("On prélève vingt ampoules, avec remise. $X$ est le nombre d'ampoules qui ont un défaut.",*NB('20')),("On tire une carte. On gagne $10$ € si c'est un cœur, et rien sinon. $X$ est le gain en euros.",*GA('10')),("On choisit une famille au hasard. $X$ est son nombre d'enfants.",*NU("Une famille peut avoir $2$ enfants ou plus : $X$ ne prend pas que les valeurs $0$ et $1$.")),
   [FIN,"Pour la carte, le succès est « ne pas obtenir un cœur » : c'est permis.","Les trois autres variables peuvent valoir autre chose que $0$ et $1$."]),
 ber("Une basketteuse tire un lancer franc. $X$ vaut $1$ si elle le réussit, et $0$ si elle le manque.","On pèse un pot de confiture pris au hasard. $X$ vaut $0$ s'il est trop léger, et $1$ sinon.",
   ("Une basketteuse tire cinq lancers francs. $X$ est le nombre de lancers réussis.",*NB('5')),("Une basketteuse tire un panier à trois points. $X$ est le nombre de points marqués.",*GA('3')),("On choisit une personne au hasard dans une file. $X$ est sa place dans la file.",*NU("La place dans la file peut être $2$, $3$ ou plus.")),
   [FIN,"Le nombre de lancers réussis va de $0$ à $5$, les points valent $3$ ou $0$, et la place dans la file peut dépasser $1$."])])

def coef(vs,conds):
    return V(P("Trouve ce coefficient en écrivant, au brouillon, le triangle de Pascal jusqu'à la bonne ligne.",r"$$\dbinom{ {{n}} }{ {{k}} }=?$$"),vs,
      B(e('binom(n,k)'),(e('binom(n-1,k)'),'Ligne du dessus',"Tu as lu une ligne trop haut : la première ligne du triangle est la ligne $n=0$."),(e('binom(n,k-1)'),'Colonne précédente',"Tu as lu une colonne trop à gauche : la première colonne est $k=0$."),(e('n*k'),'Produit',"Un coefficient binomial n'est pas un produit : construis le triangle ligne par ligne.")),
      ["Chaque nombre du triangle est la somme des deux nombres voisins de la ligne du dessus. Les lignes et les colonnes se comptent à partir de $0$.",
       r"Dans la ligne $n={{eval:n-1}}$, on lit $\dbinom{ {{eval:n-1}} }{ {{eval:k-1}} }={{eval:binom(n-1,k-1)}}$ et $\dbinom{ {{eval:n-1}} }{ {{k}} }={{eval:binom(n-1,k)}}$",
       r"$\dbinom{ {{n}} }{ {{k}} }={{eval:binom(n-1,k-1)}}+{{eval:binom(n-1,k)}}={{eval:binom(n,k)}}$"],"Quel est le numéro de la première ligne ? Et celui de la première colonne ?",conds)
M(G,'O13-triangle-sans-ligne-donnee',"Trouver un coefficient avec le triangle de Pascal","Aucune ligne n'est donnée : le triangle s'écrit au brouillon.",PAS,'TCOMP-361',2,90,[
 coef({'n':'5|6','k':'2..4'},['k <= n-2','2*k-1 != n']),coef({'n':'7|8','k':'2..5'},['k <= n-2','2*k-1 != n'])])

T22="Lire le diagramme en bâtons d'une loi binomiale : cas %d"
def pk(n,k,rd=True):
    x='binom(%d,%d)*(q/10)^%d*(1-q/10)^%d'%(n,k,k,n-k)
    return 'round(100*%s)'%x if rd else x
def barres(n,val=False): return '```barres\ntitre: Loi de X\naxes: k ; P(X = k) en %\n'+'\n'.join('%d = {{eval:%s}} %%'%(k,pk(n,k)) for k in range(n+1))+('\nvaleurs: oui' if val else '')+'\ntaille: petite\n```'
def lire(n,ks,ev,qs,errs,mots,hint):
    s='+'.join(pk(n,k) for k in ks); vrai='round(100*(%s))'%'+'.join(pk(n,k,False) for k in ks)
    return V(P("$X$ suit une loi binomiale de paramètre $n=%d$. Voici le diagramme en bâtons de sa loi (probabilités en pourcentage, arrondies à l'unité)."%n,barres(n,True),r"D'après le diagramme, $P(%s)\approx ?$ %%"%ev),{'q':qs},
      B(e(s),*errs),[mots,r"$P(%s)\approx %s={{eval:%s}}$ %%"%(ev,'+'.join('{{eval:%s}}'%pk(n,k) for k in ks),s)],hint,['%s == %s'%(s,vrai)])
def som(n,ks): return '{{eval:%s}}'%'+'.join(pk(n,k) for k in ks)
H22="Quelles valeurs de $k$ conviennent ? Ajoute la hauteur de leurs bâtons."
SE=('Un seul bâton',"C'est la hauteur d'un seul bâton : ajoute aussi celles des autres valeurs qui conviennent.")
M(G,'O22a-ajouter-des-batons',T22%1,"Calculer une probabilité cumulée en ajoutant des hauteurs lues sur le diagramme.",BIN,'TCOMP-292',2,60,[
 lire(6,(0,1,2),r'X\leqslant 2','3|4|5|6',[(som(6,(0,1)),'Borne oubliée',"« Inférieur ou égal à $2$ » compte aussi le bâton de $2$."),(som(6,(2,)),*SE),(som(6,(3,4,5,6)),'Mauvais côté',"Tu as ajouté les bâtons à droite de $2$ : on veut $2$ et ceux qui sont à gauche.")],"$X\\leqslant 2$ : on ajoute les hauteurs des trois premiers bâtons.",H22),
 lire(6,(4,5,6),r'X\geqslant 4','4|5|6|7',[(som(6,(5,6)),'Borne oubliée',"« Supérieur ou égal à $4$ » compte aussi le bâton de $4$."),(som(6,(4,)),*SE),(som(6,(0,1,2,3)),'Mauvais côté',"Tu as ajouté les bâtons à gauche de $4$ : on veut $4$ et ceux qui sont à droite.")],"$X\\geqslant 4$ : on ajoute les hauteurs des trois derniers bâtons.",H22),
 lire(6,(2,3,4),r'2\leqslant X\leqslant 4','3|4|5|6|7',[(som(6,(2,3)),'Borne oubliée',"Les deux bornes comptent : il manque le bâton de $4$."),(som(6,(3,)),'Bornes exclues',"Les deux bornes comptent : ajoute les bâtons de $2$ et de $4$."),(som(6,(0,1,2,3,4)),'Depuis 0',"Tu as ajouté tous les bâtons jusqu'à $4$ : on commence à $2$.")],"$2\\leqslant X\\leqslant 4$ : on ajoute les hauteurs des bâtons $2$, $3$ et $4$, bornes comprises.",H22)])  # n = 8 : dernière étiquette coupée sur téléphone
def ret(n,rows):
    return V(P("$X$ suit une loi binomiale de paramètres $n=%d$ et $p$. Voici le diagramme en bâtons de sa loi (probabilités en pourcentage, arrondies à l'unité)."%n,barres(n),"Quelle est la valeur de $p$ ?",choix('$p={{eval:q/10;d}}$','$p={{eval:a/10;d}}$','$p={{eval:b/10;d}}$')),cas('c',rows,'q a b')  # jamais « i » : lu comme le nombre complexe
      ,
      Q(0,*[('p = %s'%m,r"Avec cette valeur, la moyenne serait $%d\times{{eval:%s/10;d}}={{eval:%d*%s/10;d}}$ : les plus hauts bâtons sont-ils là ?"%(n,v,n,v)) for m,v in (('première autre valeur','a'),('seconde autre valeur','b'))]),
      ["Les bâtons les plus hauts sont autour de l'espérance $np$, donc de $%dp$."%n,r"Pour $p={{eval:q/10;d}}$, l'espérance est $%d\times{{eval:q/10;d}}={{eval:%d*q/10;d}}$ et les plus hauts bâtons sont bien là."%(n,n)],"Autour de quelle valeur sont les plus hauts bâtons ? Compare avec $np$.")
M(G,'O22b-retrouver-p',T22%2,"Retrouver p parmi trois valeurs, d'après la position des plus hauts bâtons.",BIN,'TCOMP-292',2,60,[
 ret(10,[(3,5,7),(5,3,7),(7,3,5),(2,4,8),(4,2,8),(8,2,4)]),ret(5,[(2,4,8),(4,2,8),(8,4,2),(6,2,4)])])

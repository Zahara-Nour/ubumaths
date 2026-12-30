# Groupe B, dossier « correlation » : O05 à O08
from lib import *
G='correlation'
# --- O05 : r à la calculatrice. Le nuage est tiré, r est calculé exactement par les écarts à la moyenne.
S=Serie((-4,-2,0,1,5))
def r_de(st,tx,ty,vs,conds=()):
    r='sxy/sqrt(46*syy)'
    return V(P(st,S.tableau(tx,ty),"Avec la calculatrice, on trouve un coefficient de corrélation $r\\approx ?$, arrondi au centième."),{**vs,**S.calculs(),'r':e(r)},
      A('r',2,('-r','Signe',"Vérifie le signe : quand $x$ augmente, $y$ a-t-il tendance à augmenter ou à diminuer ?"),('r^2','r² au lieu de r',"C'est le carré de $r$ : certaines calculatrices affichent les deux nombres."),('p','Pente de la droite',"C'est le coefficient directeur de la droite d'ajustement, pas le coefficient de corrélation.")),
      ["On saisit les valeurs de $x$ dans une liste, celles de $y$ dans une autre.","On demande une régression linéaire : la calculatrice affiche $r\\approx{{eval:r;a2}}$.","{{if:r>0|$r$ est positif : $y$ a tendance à augmenter quand $x$ augmente.|$r$ est négatif : $y$ a tendance à diminuer quand $x$ augmente.}}"],
      "Saisis les deux listes, puis cherche $r$ dans les résultats de la régression linéaire.",['abs(r) > 0.15','abs(r) < 0.99',*conds])
M(G,'O05-a-la-calculatrice',"Déterminer un coefficient de corrélation","Tableau de cinq valeurs, r à la calculatrice, arrondi au centième.",COR,'TCOMP-322',2,120,[
 r_de("Cinq élèves ont noté leur temps de révision $x$ (en heures) et leur note $y$ au contrôle.","Révision $x$","Note $y$",{'x0':'5..7','a':'1','c':'11..12',**S.bruits(3)}),
 r_de("On a relevé l'âge $x$ (en années) et le prix $y$ (en milliers d'euros) de cinq voitures d'occasion.","Âge $x$","Prix $y$",{'x0':'5..7','a':'-2','c':'14..16',**S.bruits(3)}),
 r_de("On a relevé la distance $x$ entre la maison et le lycée (en km) et la moyenne générale $y$ de cinq élèves.","Distance $x$","Moyenne $y$",{'x0':'5..9','a':'0','c':'12..13',**S.bruits(4)})])
# --- O06 : un nuage, cinq valeurs
VAL=[r'$-0{,}98$',r'$-0{,}6$','$0$',r'$0{,}6$',r'$0{,}98$']
DISP=(9,-12,13,-8,-13,15,-11,12,-14,10)
def assoc(j,ys,vs):
    monte=[-1,-1,0,1,1][j]; fort=j in (0,4); er=[]
    for i in range(5):
        if i==j: continue
        si=[-1,-1,0,1,1][i]
        if j==2: er.append(('Tendance vue à tort',"Les points ne suivent aucune direction : $y$ n'a pas tendance à augmenter ni à diminuer."))
        elif i==2: er.append(('Liaison oubliée',"Le nuage a une direction : $y$ a tendance à %s quand $x$ augmente."%('augmenter' if monte>0 else 'diminuer')))
        elif si!=monte: er.append(('Signe',"Vérifie le signe : le nuage %s de gauche à droite."%('monte' if monte>0 else 'descend')))
        else: er.append(('Intensité',"Le signe est juste. Mais les points sont %s."%("presque alignés" if fort else "assez loin d'une droite")))
    dit={0:"Les points sont presque alignés et le nuage descend : $r$ est proche de $-1$.",1:"Le nuage descend, mais les points sont assez dispersés : $r$ est négatif, sans être proche de $-1$.",2:"Les points ne suivent aucune direction : $r$ est proche de $0$.",3:"Le nuage monte, mais les points sont assez dispersés : $r$ est positif, sans être proche de $1$.",4:"Les points sont presque alignés et le nuage monte : $r$ est proche de $1$."}[j]
    fig='```nuage\nx: '+' ; '.join(map(str,range(1,11)))+'\ny: '+' ; '.join(e(y) for y in ys)+'\nnom x: x\nnom y: y\n```'
    return V(P(fig,"La valeur la plus proche du coefficient de corrélation de ce nuage est :",choix(*VAL,fixe=True)),vs,Q(j,*er),[dit,"La valeur la plus proche est "+VAL[j]+"."],"Regarde deux choses : le nuage monte-t-il ou descend-il ? Les points sont-ils presque alignés ?")
n10={'n%d'%i:'-2..2' for i in range(1,11)}; n10b={'n%d'%i:'-1..1' for i in range(1,11)}
droit=lambda s:['c%s%d*a+n%d'%(s,i,i) for i in range(1,11)]
moyen=lambda s:['c+(%d)+n%d'%(s*(7*i//2 if s>0 else 7*i//2)+(DISP[i-1] if s>0 else -DISP[i-1]),i) for i in range(1,11)]
M(G,'O06-nuage-et-valeur',"Associer un nuage à son coefficient de corrélation","Cinq valeurs au choix : signe et intensité de la liaison.",COR,'TCOMP-322',1,45,[
 assoc(4,droit('+'),{'a':'4..6','c':'5..20',**n10}),assoc(0,droit('-'),{'a':'4..6','c':'70..85',**n10}),
 assoc(3,moyen(1),{'c':'18..30',**n10b}),assoc(1,moyen(-1),{'c':'55..70',**n10b}),assoc(2,['c+(%d)+n%d'%(DISP[i-1],i) for i in range(1,11)],{'c':'20..35',**n10b})])
# --- O07
CH=("proches d'une droite qui monte","proches d'une droite qui descend","éloignés de toute droite")
def dit(j,r,vs,conds=()):
    er={0:[('Signe ignoré',"Regarde le signe de $r$ : il est positif."),('Force ignorée',"$r$ est proche de $1$ : la liaison est forte.")],1:[('Signe ignoré',"Regarde le signe de $r$ : il est négatif."),('Négatif pris pour faible',"Un coefficient négatif peut être fort : ici, $r$ est proche de $-1$.")],2:[('Droite vue à tort',"$r$ est trop proche de $0$ pour que les points soient proches d'une droite.")]*2}[j]
    pq={0:"$r$ est proche de $1$ : les points sont presque alignés, et la droite monte.",1:"$r$ est proche de $-1$ : les points sont presque alignés, et la droite descend.",2:"$r$ est proche de $0$ : aucune droite ne passe près de tous les points."}[j]
    return V(P("Pour une série de valeurs $(x\\,;y)$, la calculatrice affiche $r\\approx "+r+"$.","Les points du nuage sont :",choix(*CH,fixe=True)),vs,Q(j,*er),[pq],"Le signe de $r$ donne le sens. Que signifie un nombre proche de $1$ ou de $-1$ ? Et proche de $0$ ?",conds)
T7="Interpréter un coefficient de corrélation : cas %d"
M(G,'O07a-ce-que-dit-r',T7%1,"Ce que r dit du nuage : droite qui monte, droite qui descend, pas de droite.",COR,'TCOMP-322',1,30,[
 dit(0,'{{eval:R/100;d}}',{'R':'93..99'}),dit(1,'{{eval:-R/100;d}}',{'R':'93..99'}),dit(2,'{{eval:R/100;d}}',{'R':'3..19'},['R != 10']),dit(2,'{{eval:-R/100;d}}',{'R':'3..19'},['R != 10'])])
def quatre(j,rs,vs,pieges):
    "j : la meilleure ; pieges : {indice: (nom, message)}"
    L='ABCD'; av=lambda s:s.replace('-','')
    return V(P("On a calculé le coefficient de corrélation de quatre séries.",tab(['Série','$r$'],*[[L[i],m(e(x,'d'))] for i,x in enumerate(rs)]),"La série dont le nuage est le mieux ajusté par une droite est :",choix(*['la série '+x for x in L],fixe=True)),vs,Q(j,*[pieges[i] for i in range(4) if i!=j]),
      ["Plus $r$ est proche de $1$ ou de $-1$, plus les points sont proches d'une droite.","Ici, c'est la série "+L[j]+" : "+m(e(rs[j],'d'))+" est la valeur la plus éloignée de $0$."],"Le signe de $r$ donne seulement le sens de la droite. Quelle valeur est la plus proche de $1$ ou de $-1$ ?")
PLUS=('Plus grand nombre',"C'est le plus grand nombre, mais un coefficient négatif plus proche de $-1$ indique un meilleur ajustement."); ZERO=('Proche de 0',"Un coefficient proche de $0$ signifie que les points sont éloignés de toute droite."); MOY=('Liaison plus faible',"Une autre série a un coefficient plus éloigné de $0$."); NEG=('Plus petit nombre',"C'est le plus petit nombre : cherche plutôt celui qui est le plus éloigné de $0$.")
R4={'s':'94..98','t':'78..88','u':'5..15','w':'40..60'}
M(G,'O07b-comparer-des-series',T7%2,"Trouver la série la mieux ajustée par une droite ; le signe ne compte pas.",COR,'TCOMP-322',2,45,[
 quatre(2,['t/100','u/100','-s/100','-w/100'],R4,{0:PLUS,1:ZERO,3:MOY}),
 quatre(0,['-s/100','w/100','t/100','-u/100'],R4,{1:MOY,2:PLUS,3:ZERO}),
 quatre(3,['-t/100','w/100','-u/100','s/100'],R4,{0:NEG,1:MOY,2:ZERO})])
# --- O08
CAUSE="Une corrélation, même forte, ne prouve pas que l'une des grandeurs agit sur l'autre."
AGIR="On ne peut pas l'affirmer : changer l'une ne change pas forcément l'autre."
def cocher(st,r,vs,bons,faux,dit):
    n=len(bons)
    return V(P(st+" On trouve $r\\approx "+r+"$.","Coche toutes les affirmations justifiées.",'```choix\nplusieurs: oui\n'+'\n'.join('- '+x for x in [*bons,*[f for f,_,_ in faux]])+'\n```'),vs,
      B(';'.join(map(str,range(n))),*[(str(n+i),l,t) for i,(_,l,t) in enumerate(faux)]),dit,"Le coefficient $r$ dit comment les deux grandeurs varient ensemble. Dit-il pourquoi ?")
M(G,'O08-correlation-ou-cause',"Distinguer une corrélation d'un lien de cause à effet","Une situation et son coefficient : cocher toutes les affirmations justifiées.",COR,'TCOMP-322',2,75,[
 cocher("Pour des régions d'Europe, on a relevé le nombre $x$ de cigognes et le nombre $y$ de naissances.",'{{eval:R/100;d}}',{'R':'81..89'},["les régions qui ont le plus de cigognes ont tendance à avoir plus de naissances","la taille des régions peut expliquer les deux nombres"],
   [("les cigognes font augmenter le nombre de naissances",'Cause',CAUSE),("si on ajoute des cigognes dans une région, il y aura plus de naissances",'Agir sur la cause',AGIR)],["$r$ est assez proche de $1$ : les deux nombres ont tendance à augmenter ensemble.","Une grande région a plus de cigognes et aussi plus d'habitants, donc plus de naissances.","Le coefficient ne prouve pas que l'un est la cause de l'autre."]),
 cocher("Chaque semaine, un magasin relève le nombre $x$ de parapluies et le nombre $y$ de glaces qu'il vend.",'-{{eval:R/100;d}}',{'R':'81..94'},["les semaines où il vend beaucoup de parapluies, il vend en général peu de glaces","la météo peut expliquer les deux ventes"],
   [("vendre un parapluie empêche de vendre une glace",'Cause',CAUSE),("les deux ventes ont tendance à augmenter ensemble",'Signe ignoré',"$r$ est négatif : quand l'une des ventes augmente, l'autre a tendance à diminuer.")],["$r$ est assez proche de $-1$ : quand une vente augmente, l'autre a tendance à diminuer.","La pluie fait vendre des parapluies, le soleil fait vendre des glaces : la météo agit sur les deux.","Le coefficient ne prouve pas que l'une est la cause de l'autre."]),
 cocher("Pour plusieurs pays, on a relevé la quantité $x$ de chocolat mangée par habitant et le nombre $y$ de prix Nobel.",'{{eval:R/100;d}}',{'R':'75..84'},["les pays où l'on mange plus de chocolat ont tendance à avoir plus de prix Nobel","la richesse des pays peut expliquer les deux nombres"],
   [("manger du chocolat aide à obtenir un prix Nobel",'Cause',CAUSE),("un pays qui mangera plus de chocolat aura plus de prix Nobel",'Agir sur la cause',AGIR)],["$r$ est assez proche de $1$ : les deux nombres ont tendance à augmenter ensemble.","Un pays riche achète plus de chocolat et finance mieux la recherche.","Le coefficient ne prouve pas que l'un est la cause de l'autre."]),
 cocher("Pour des adultes, on a relevé la taille $x$ et le nombre $y$ de livres lus dans l'année.",'{{eval:R/100;d}}',{'R':'2..9'},["une droite ne permet pas de prévoir le nombre de livres lus à partir de la taille"],
   [("les adultes les plus grands ont tendance à lire nettement plus",'Tendance vue à tort',"$r$ est proche de $0$ : on ne voit pas de tendance nette."),("être grand fait lire davantage",'Cause',CAUSE),("les points du nuage sont proches d'une droite",'Droite vue à tort',"$r$ est proche de $0$ : les points sont éloignés de toute droite.")],["$r$ est proche de $0$ : les points sont éloignés de toute droite.","La taille ne permet donc pas de prévoir le nombre de livres lus."])])

# Groupe 4 « Loi exponentielle » : O16 à O22
from commun import *
G='exponentielle'
OFF=dict(form='off',products='off')
ex=lambda t:r'\mathrm{e}^{%s}'%(' '+t if t.startswith('{{') else t)
XE="$X$ suit une loi exponentielle."
INV=lambda x:(x,'Inverse',"C'est l'inverse du paramètre, c'est-à-dire l'espérance de $X$.")
NEG=lambda x:(x,'Signe',"Le paramètre est toujours positif : le signe moins fait partie de la formule.")
H16="La densité s'écrit $f(x)=\\lambda\\mathrm{e}^{-\\lambda x}$ : compare terme à terme."
M(G,'O16a-parametre-par-la-formule',"Trouver le paramètre d'une loi exponentielle : cas 1","Densité donnée par sa formule, parfois avec x/n dans l'exposant.",EXP,'TCOMP-312',2,45,[
 V(P(r"$X$ a pour densité la fonction $f$ définie sur $[0\,;+\infty[$ par $f(x)="+fr(ex('-x/{{n}}'),'{{n}}')+"$.","$X$ suit la loi exponentielle de paramètre $\\lambda=?$."),{'n':'2..12'},X_('1/n',INV('n'),NEG('-1/n'),('1','Coefficient de x',"Compare avec $\\lambda\\mathrm{e}^{-\\lambda x}$ : diviser par ${{n}}$, c'est multiplier par $\\dfrac{1}{ {{n}} }$.")),["Diviser par ${{n}}$, c'est multiplier par $"+fr('1','{{n}}')+"$ : $f(x)="+fr('1','{{n}}')+ex(r'-\frac{1}{ {{n}} }x')+"$","On reconnaît $\\lambda"+ex('-\\lambda x')+"$ avec $\\lambda={{eval:1/n}}$"],H16),
 V(P(r"$X$ a pour densité la fonction $f$ définie sur $[0\,;+\infty[$ par $f(x)={{eval:k/100;d}}"+ex('-{{eval:k/100;d}}x')+"$.","$X$ suit la loi exponentielle de paramètre $\\lambda=?$."),{'k':'2..95'},D_('k/100',INV('100/k'),NEG('-k/100')),["On reconnaît $\\lambda"+ex('-\\lambda x')+"$","$\\lambda={{eval:k/100;d}}$"],H16)],**OFF)
gx=lambda l,X,gy,ym:courbe('-0.5 ; %s'%X,'-0.05 ; %s'%ym,'1 ; %s'%gy,'f(x) = %s*exp(-%s*x) sur [0 ; %s]   bleu   nom=C_f'%(l,l,X),desc="Courbe décroissante qui part de la hauteur %s en 0."%l)
H16b="Que vaut $\\lambda\\mathrm{e}^{-\\lambda x}$ quand $x=0$ ?"
def c16(k,q,X,gy,ym,vals): 
    l='{{eval:k/%d;d}}'%q
    return V(P(XE+" Sa densité $f$ est représentée ci-dessous.",gx(l,X,gy,ym),"Le paramètre de cette loi est $\\lambda=?$."),{'k':vals},D_('k/%d'%q,('%d/k'%q,'Inverse',"Tu as donné l'inverse : la hauteur de la courbe en $0$ est $\\lambda$ lui-même."),('-k/%d'%q,'Signe',"Le paramètre est positif, même si la courbe descend.")),["$f(0)=\\lambda"+ex('0')+"=\\lambda$","La courbe part de la hauteur %s : $\\lambda=%s$"%('$'+l+'$',l)],H16b)
M(G,'O16b-parametre-par-la-courbe',"Trouver le paramètre d'une loi exponentielle : cas 2","Lecture de la valeur en 0 sur la courbe de la densité.",EXP,'TCOMP-312',2,45,[c16('k',2,'6','0.5','{{eval:k/2+0.3;d}}','1|3|4|5'),c16('k',10,'10','0.1','{{eval:k/10+0.1;d}}','2|3|4|6|7|8')])
# --- O17
LOI="$X$ suit la loi exponentielle de paramètre $\\lambda=%s$."
def L17a(l,vs): return V(P(LOI%l,"Pour $x\\geqslant 0$, sa densité est $f(x)=?$."),vs,B(l+ex('-%sx'%l),(ex('-%sx'%l),'Facteur λ oublié',"Il manque le facteur $\\lambda$ devant l'exponentielle : sans lui, l'aire totale n'est pas $1$."),('1-'+ex('-%sx'%l),'Répartition',"C'est la fonction de répartition $F(x)$ : on demande la densité."),(l+ex('%sx'%l),'Signe',"L'exposant est négatif : la densité décroît.")),["La densité est $f(x)=\\lambda"+ex('-\\lambda x')+"$","$f(x)=%s$"%(l+ex('-%sx'%l))],"Un facteur devant l'exponentielle, un signe dans l'exposant : lesquels ?")
def L17b(l,vs): return V(P(LOI%l+" On note $F$ sa fonction de répartition.","Pour $x\\geqslant 0$, $F(x)=?$"),vs,B('1-'+ex('-%sx'%l),(ex('-%sx'%l),'Contraire',"C'est $P(X>x)$ : $F(x)=P(X\\leqslant x)$ doit valoir $0$ en $0$."),(l+ex('-%sx'%l),'Densité',"C'est la densité : $F(x)$ est l'aire sous la densité entre $0$ et $x$."),('1-'+ex('%sx'%l),'Signe',"L'exposant est négatif : $F(x)$ reste entre $0$ et $1$.")),["$F(x)=P(X\\leqslant x)=1-"+ex('-\\lambda x')+"$","$F(x)=%s$, et $F(0)=0$"%('1-'+ex('-%sx'%l))],"$F$ croît de $0$ vers $1$. Quelle expression vaut $0$ quand $x=0$ ?")
M(G,'O17a-ecrire-la-densite',"Écrire la densité d'une loi exponentielle","Paramètre entier ou décimal.",EXP,'TCOMP-312',1,45,[L17a('{{n}}',{'n':'2..9'}),L17a('{{eval:k/10;d}}',{'k':'2..9'})],**OFF)
M(G,'O17b-ecrire-la-repartition',"Écrire la fonction de répartition d'une loi exponentielle","Paramètre entier ou décimal.",EXP,'TCOMP-375',1,45,[L17b('{{n}}',{'n':'2..9'}),L17b('{{eval:k/10;d}}',{'k':'2..9'})],**OFF)
# --- O18 à O20 : probabilités, situations concrètes
APP="La durée de vie $X$ d'un appareil, en années, suit la loi exponentielle de paramètre $\\lambda={{eval:k/100;d}}$."
TEL="La durée $X$ d'un appel, en minutes, suit la loi exponentielle de paramètre $\\lambda={{eval:k/100;d}}$."
KA,KT={'k':'8|12|15|18|24|25','t':'2..6'},{'k':'15|18|25|35|45','t':'2..5'}
AR="Arrondis au millième."
q='exp(-k*t/100)'; EXPO='{{eval:k*t/100;d}}'
CT=lambda x:(x,'Contraire',"C'est la probabilité de l'évènement contraire.")
DV=lambda x:(x,'Densité',"Tu as calculé la densité $\\lambda\\mathrm{e}^{-\\lambda t}$ : ce n'est pas une probabilité.")
SG=lambda x:(x,'Signe',"L'exposant est négatif : une probabilité ne peut pas dépasser $1$.")
def L18(sit,ph,vs): return V(P(sit,AR+' '+ph+" est environ $?$."),dict(vs),A('1-'+q,3,CT(q),DV('k/100*'+q),('k*t/100','Produit',"Tu as calculé $\\lambda t$ : il manque l'exponentielle.")),["On cherche $P(X\\leqslant {{t}})=1-"+ex('-\\lambda\\times {{t}}')+"$","$1-"+ex('-'+EXPO)+r"\approx{{eval:1-"+q+";a3}}$"],"Traduis la phrase : cherche-t-on $P(X\\leqslant {{t}})$ ou $P(X>{{t}})$ ?")
def L19(sit,ph,vs): return V(P(sit,AR+' '+ph+" est environ $?$."),dict(vs),A(q,3,CT('1-'+q),DV('k/100*'+q),('exp(-k/(100*t))','Division',"Dans l'exposant, on multiplie $\\lambda$ par ${{t}}$, on ne divise pas.")),["On cherche $P(X>{{t}})="+ex('-\\lambda\\times {{t}}')+"$","$"+ex('-'+EXPO)+r"\approx{{eval:"+q+";a3}}$"],"Traduis la phrase : cherche-t-on $P(X\\leqslant {{t}})$ ou $P(X>{{t}})$ ?")
M(G,'O18-au-plus-t',"Loi exponentielle : avant une date donnée","P(X ≤ t) à partir d'une situation, arrondie au millième.",EXP,'TCOMP-375',2,90,[
 L18(APP,"La probabilité que l'appareil tombe en panne **avant** ${{t}}$ ans",KA),L18(TEL,"La probabilité que l'appel dure **moins de** ${{t}}$ minutes",KT)])
M(G,'O19-plus-de-t',"Loi exponentielle : après une date donnée","P(X > t) à partir d'une situation, arrondie au millième.",EXP,'TCOMP-375',2,90,[
 L19(APP,"La probabilité que l'appareil fonctionne **encore** au bout de ${{t}}$ ans",KA),L19(TEL,"La probabilité que l'appel dure **plus de** ${{t}}$ minutes",KT)])
p1,p2='exp(-k*s/100)','exp(-k*t/100)'
def L20(sit,ph,vs): 
    return V(P(sit,AR+' '+ph+" est environ $?$."),dict(vs),A(p1+'-'+p2,3,('1-'+p2,'F(t) seul',"C'est la probabilité d'être au plus égal à ${{t}}$ : enlève les valeurs plus petites que ${{s}}$."),(p2+'-'+p1,'Ordre',"Une probabilité est positive : c'est le plus grand des deux nombres moins le plus petit."),(p1+'+'+p2,'Somme',"On ne fait pas la somme : la probabilité est une différence.")),["$P(X>{{s}})="+ex('-{{eval:k*s/100;d}}')+"$ et $P(X>{{t}})="+ex('-'+EXPO)+"$","$P({{s}}\\leqslant X\\leqslant {{t}})=P(X>{{s}})-P(X>{{t}})$","$"+ex('-{{eval:k*s/100;d}}')+"-"+ex('-'+EXPO)+r"\approx{{eval:"+p1+'-'+p2+";a3}}$"],"$P({{s}}\\leqslant X\\leqslant {{t}})$ est la différence de deux probabilités : lesquelles ?",['s < t'])
SA,ST={**KA,'s':'1..3','t':'4..7'},{**KT,'s':'1..2','t':'3..6'}
M(G,'O20a-entrainement',"Loi exponentielle, entre deux dates : entrainement","P(s ≤ X ≤ t), valeur exacte puis arrondie.",EXP,'TCOMP-375',2,90,[
 V(P(LOI%'{{l}}',EXA+r" $P({{s}}\leqslant X\leqslant {{t}})=?$"),{'l':'2..5','s':'1..2','t':'3..4'},B(ex('-{{eval:l*s}}')+'-'+ex('-{{eval:l*t}}'),('1-'+ex('-{{eval:l*t}}'),'F(t) seul',"C'est $P(X\\leqslant {{t}})$ : enlève les valeurs plus petites que ${{s}}$."),(ex('-{{eval:l*t}}')+'-'+ex('-{{eval:l*s}}'),'Ordre',"Une probabilité est positive : c'est le plus grand des deux nombres moins le plus petit."),(ex('-{{eval:l*(t-s)}}'),'Différence dans l\'exposant',"La différence de deux exponentielles n'est pas l'exponentielle de la différence.")),["$P(X>{{s}})="+ex('-{{eval:l*s}}')+"$ et $P(X>{{t}})="+ex('-{{eval:l*t}}')+"$","$P({{s}}\\leqslant X\\leqslant {{t}})="+ex('-{{eval:l*s}}')+"-"+ex('-{{eval:l*t}}')+"$"],"$P({{s}}\\leqslant X\\leqslant {{t}})$ est la différence de deux probabilités : $P(X>{{s}})$ et…"),
 L20(APP,"La probabilité que l'appareil tombe en panne **entre** ${{s}}$ **et** ${{t}}$ ans",SA)],**OFF)
M(G,'O20b-entre-s-et-t',"Loi exponentielle : entre deux dates","P(s ≤ X ≤ t) à partir d'une situation, arrondie au millième.",EXP,'TCOMP-375',3,120,[
 L20(APP.replace('un appareil','une batterie'),"La probabilité que la batterie tombe en panne **entre** ${{s}}$ **et** ${{t}}$ ans",SA),L20(TEL,"La probabilité que l'appel dure **entre** ${{s}}$ **et** ${{t}}$ minutes",ST)])
# --- O21, O22
H21="Pour une loi exponentielle, $E(X)=\\dfrac{1}{\\lambda}$."
def L22(sit,ph,vals): return V(P(sit,EXA+' '+ph),{'m':vals},D_('1/m',('m','λ = E(X)',"Tu as confondu le paramètre et la durée moyenne : l'un est l'inverse de l'autre."),('10/m','Virgule',"Vérifie la place de la virgule : le paramètre fois la durée moyenne vaut $1$."),('{{eval:round(1000000*ln(2)/m)/1000000}}','Durée médiane',"Le facteur $\\ln(2)$ sert pour la durée médiane, pas pour la moyenne.")),["$E(X)="+fr('1','\\lambda')+"={{m}}$","$\\lambda="+fr('1','{{m}}')+"={{eval:1/m;d}}$"],H21)
M(G,'O21a-entrainement',"Paramètre et durée moyenne d'une loi exponentielle : entrainement","Du paramètre à l'espérance, puis de l'espérance au paramètre.",EXP,'TCOMP-376',1,60,[
 V(P(LOI%'{{eval:k/100;d}}',EXA+" $E(X)=?$"),{'k':'2|4|5|8|10|20|25|40'},X_('100/k',('k/100','λ = E(X)',"Tu as recopié le paramètre : l'espérance en est l'inverse."),('10/k','Virgule',"Vérifie la place de la virgule : le paramètre fois l'espérance vaut $1$."),('10000/k^2','Carré',"Il n'y a pas de carré dans l'espérance d'une loi exponentielle.")),["$E(X)="+fr('1','\\lambda')+"="+fr('1','{{eval:k/100;d}}')+"={{eval:100/k}}$"],H21),
 L22(XE+" Son espérance est $E(X)={{m}}$.","$\\lambda=?$",'2|4|5|8|10|20|25|40|50')])
M(G,'O22-retrouver-le-parametre',"Retrouver le paramètre à partir de la durée moyenne","Situation concrète ; piège de λ égal à la durée moyenne.",EXP,'TCOMP-376',2,60,[
 L22("La durée de vie d'une ampoule, en heures, suit une loi exponentielle. Une ampoule dure ${{m}}$ heures en moyenne.","Le paramètre de cette loi est $\\lambda=?$.",'500|800|1000|1250|2000|2500'),
 L22("Le temps qui sépare deux clients, en minutes, suit une loi exponentielle. Il s'écoule en moyenne ${{m}}$ minutes entre deux clients.","Le paramètre de cette loi est $\\lambda=?$.",'2|4|5|8|10|20')])

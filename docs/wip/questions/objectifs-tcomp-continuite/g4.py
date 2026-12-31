from lib import *
# Compter les solutions (O21, O24), inéquations (O27)
GF='Généralités sur les fonctions'
HD="Imagine la courbe et une droite horizontale à la hauteur du nombre : combien de fois se coupent-elles ?"
NB="$?$ solution(s)"
Q21="Utiliser l'allure d'une courbe de référence : cas %d"
CAR=lambda k:('{{eval:1+sign(%s)}}'%k,[('{{eval:1+abs(sign(%s))-2*max(0,sign(%s))}}'%(k,k),'Carré',"La courbe du carré ne passe jamais sous $0$, et elle est symétrique : deux nombres opposés ont le même carré."),('{{eval:2-abs(1+sign(%s)-1)}}'%k if 0 else '3','Degré',"La courbe du carré est coupée au plus deux fois par une droite horizontale.")])
def nbs(txt,bl,vs,st,cond=()): return V(txt,vs,bl,st,HD,{},cond)
K="{{if:k>0|positif|{{if:k<0|négatif|nul}}}}"
nb=lambda c:"{{if:%s==0|zéro solution|{{if:%s==1|une solution|deux solutions}}}}"%(c,c)
def un(a,*er): return B(a,*er)
M('compter','O21a-nombre-de-solutions-allure',Q21%1,"Nombre de solutions d'une équation.",GF,'TCOMP-232',1,60,[
 nbs("Dans $\\mathbb{R}$, l'équation $x^2={{k}}$ a exactement "+NB+", et l'équation $x^3={{m}}$ a exactement "+NB+".",
  [B('{{n}}',('{{if:k>0|1|2}}','Allure du carré',"La courbe du carré descend jusqu'à $0$, puis remonte : elle ne passe jamais sous $0$."),('{{if:k<0|1|0}}','Hauteur',"Place ${{k}}$ par rapport à $0$, le minimum de la fonction carré.")),
   B('1',('0','Cube négatif',"Le cube d'un nombre négatif est négatif : la fonction cube prend toutes les valeurs."),('2','Allure du carré',"La fonction cube est strictement croissante : elle ne prend pas deux fois la même valeur."),('3','Degré',"La fonction cube est strictement croissante : elle ne prend pas deux fois la même valeur."))],
  {'k':'-9..9','m':'-9..-1','n':'eval:1+sign(k)'},["La courbe du carré a pour minimum $0$ : à la hauteur ${{k}}$, il y a "+nb('n')+".","La fonction cube est strictement croissante et prend toutes les valeurs : l'équation $x^3={{m}}$ a une seule solution."]),
 nbs("L'équation $\\mathrm{e}^x={{k}}$ a exactement "+NB+", et l'équation $\\dfrac{1}{x}={{m}}$ a exactement "+NB+".",
  [B('{{n}}',('{{eval:1-n}}','Valeurs de exp',"L'exponentielle prend toutes les valeurs strictement positives, et seulement celles-là."),('2','Allure du carré',"L'exponentielle est strictement croissante : elle ne prend pas deux fois la même valeur.")),
   B('{{q}}',('{{eval:1-q}}',"Valeurs de l'inverse","La fonction inverse prend toutes les valeurs, sauf $0$."),('2','Deux branches',"Une branche est au-dessus de $0$, l'autre en dessous : une hauteur n'en coupe qu'une."))],
  {'k':'-9..9','m':'-3..3','n':'eval:max(0,sign(k))','q':'eval:abs(sign(m))'},["L'exponentielle est toujours strictement positive : à la hauteur ${{k}}$, il y a "+nb('n')+".","La fonction inverse prend toutes les valeurs sauf $0$, une seule fois chacune : à la hauteur ${{m}}$, il y a "+nb('q')+"."]),
 nbs("L'équation $\\sqrt{x}={{k}}$ a exactement "+NB+", et l'équation $x^2={{m}}$ a exactement "+NB+".",
  [B('{{n}}',('{{eval:1-n}}','Valeurs de la racine',"La racine carrée prend toutes les valeurs positives ou nulles, et seulement celles-là."),('2','Allure du carré',"La fonction racine carrée est strictement croissante : elle ne prend pas deux fois la même valeur.")),
   B('{{q}}',('{{if:m>0|1|2}}','Allure du carré',"La courbe du carré descend jusqu'à $0$, puis remonte : elle ne passe jamais sous $0$."),('{{if:m<0|1|0}}','Hauteur',"Place ${{m}}$ par rapport à $0$, le minimum de la fonction carré."))],
  {'k':'-6..6','m':'-9..9','n':'eval:min(1,1+sign(k))','q':'eval:1+sign(m)'},["Une racine carrée est toujours positive ou nulle : à la hauteur ${{k}}$, il y a "+nb('n')+".","La courbe du carré a pour minimum $0$ : à la hauteur ${{m}}$, il y a "+nb('q')+"."])])
HI="Imagine la courbe : pour quelles valeurs de $x$ est-elle du bon côté de la hauteur donnée ?"
def iq(q,a,errs,vs,st): return V('$$'+q+'$$\n\n$S=?$',vs,[S(a,*errs)],st,HI,{})
M('compter','O21b-inequation-allure',Q21%2,"Inéquation avec une fonction de référence.",GF,'TCOMP-232',2,60,[
 iq('\\sqrt{x}<{{k}}','[0;{{eval:k^2}}[',[(']-\\infty;{{eval:k^2}}[','Domaine oublié',"La racine carrée d'un nombre négatif n'existe pas."),('[0;{{k}}[','Carré oublié',"$\\sqrt{x}={{k}}$ quand $x={{eval:k^2}}$."),(']0;{{eval:k^2}}[','Zéro oublié',"$\\sqrt{0}=0$, qui est plus petit que ${{k}}$ : $0$ est solution.")],{'k':'2..9'},["La racine carrée est définie à partir de $0$ et strictement croissante. Elle vaut ${{k}}$ en ${{eval:k^2}}$.","La courbe est sous la hauteur ${{k}}$ pour $x$ entre $0$ compris et ${{eval:k^2}}$ exclu."]),
 iq('\\dfrac{1}{x}>{{k}}',']0;{{eval:1/k}}[',[(']{{eval:1/k}};+\\infty[','Sens',"La fonction inverse est décroissante sur $\\left]0\\,;+\\infty\\right[$ : elle est grande quand $x$ est petit."),(']-\\infty;{{eval:1/k}}[','Négatifs',"L'inverse d'un nombre négatif est négatif, donc plus petit que ${{k}}$.")],{'k':'2..9'},["Pour $x$ négatif, l'inverse est négatif : pas de solution de ce côté.","Pour $x$ positif, la fonction inverse est décroissante et vaut ${{k}}$ en ${{eval:1/k}}$ : elle est plus grande que ${{k}}$ avant cette valeur."]),
 iq('x^2>{{eval:k^2}}',']-\\infty;-{{k}}[\\cup]{{k}};+\\infty[',[(']{{k}};+\\infty[','Négatifs oubliés',"La courbe du carré est symétrique : pense aussi aux nombres négatifs."),(']-{{k}};{{k}}[','Sens',"Entre $-{{k}}$ et ${{k}}$, le carré est plus petit que ${{eval:k^2}}$.")],{'k':'2..9'},["Le carré vaut ${{eval:k^2}}$ en $-{{k}}$ et en ${{k}}$.","La courbe descend jusqu'à $0$, puis remonte : elle est au-dessus de la hauteur ${{eval:k^2}}$ à l'extérieur de ces deux valeurs."]),
 iq('x^3\\leqslant -{{eval:k^3}}',']-\\infty;-{{k}}]',[('[-{{k}};+\\infty[','Sens',"La fonction cube est croissante : elle est plus petite à gauche de $-{{k}}$."),(']-\\infty;-{{k}}[','Borne',"L'inégalité est large : la borne est comprise."),('\\emptyset','Cube négatif',"Le cube d'un nombre négatif est négatif : il y a des solutions.")],{'k':'2..5'},["La fonction cube est strictement croissante et vaut $-{{eval:k^3}}$ en $-{{k}}$.","La courbe est sous cette hauteur pour les $x$ plus petits que $-{{k}}$, et l'égalité est permise."])],consigne='Résous.')
FR=["inverse, $x\\mapsto\\dfrac{1}{x}$","carré, $x\\mapsto x^2$","cube, $x\\mapsto x^3$","racine carrée, $x\\mapsto\\sqrt{x}$","exponentielle, $x\\mapsto\\mathrm{e}^x$"]
WH=[('Inverse',"Quand $x$ est positif, la courbe de l'inverse descend et se rapproche de $0$."),('Carré',"La courbe du carré est symétrique : elle descend, touche un minimum, puis remonte."),('Cube',"Pour le cube, quand $x$ double, le résultat est multiplié par $8$."),('Racine carrée',"La courbe de la racine carrée monte de moins en moins vite."),('Exponentielle',"Pour l'exponentielle, à chaque fois que $x$ augmente de $1$, le résultat est multiplié par le même nombre.")]
def al(t,j,st,quoi): return V(t+"\n\nLa courbe "+quoi+", a la même allure que celle de la fonction :\n\n"+choix(FR,fixe=True),{},[B(str(j),*[(str(i),*WH[i]) for i in range(5) if i!=j])],[st],"La grandeur augmente-t-elle ou diminue-t-elle ? De plus en plus vite ou de moins en moins vite ?",{})
M('compter','O21c-reconnaitre-allure-situation',Q21%3,"Reconnaître la fonction de référence dans une situation.",GF,'TCOMP-232',2,60,[
 al("Des amis partagent le prix d'un gîte. Plus ils sont nombreux, moins chacun paie ; la part de chacun reste positive et se rapproche de $0$.",0,"La part de chacun diminue, reste positive et se rapproche de $0$ : c'est l'allure de la fonction inverse pour $x$ positif.","de la part de chacun, en fonction du nombre d'amis"),
 al("Un câble est suspendu entre deux poteaux de même hauteur. Quand on va d'un poteau à l'autre, sa hauteur diminue, atteint un minimum au milieu, puis augmente de la même façon.",1,"La hauteur descend, atteint un minimum, puis remonte de façon symétrique : c'est l'allure de la fonction carré.","de la hauteur du câble, en fonction de la distance au premier poteau"),
 al("On remplit d'eau des cubes de plus en plus grands. Quand le côté du cube double, la quantité d'eau est multipliée par $8$.",2,"Quand $x$ double, $x^3$ est multiplié par $2^3$, c'est-à-dire par $8$ : c'est l'allure de la fonction cube pour $x$ positif.","de la quantité d'eau, en fonction du côté du cube"),
 al("Un jardinier fait des massifs carrés de plus en plus grands. Quand l'aire augmente, le côté du carré augmente aussi, mais de moins en moins vite.",3,"Le côté d'un carré est la racine carrée de son aire. Elle augmente de moins en moins vite : c'est l'allure de la fonction racine carrée.","du côté du carré, en fonction de son aire"),
 al("Des bactéries se multiplient. Leur nombre est multiplié par $3$ toutes les heures.",4,"À chaque heure, le nombre est multiplié par le même nombre et la hausse va de plus en plus vite : c'est l'allure de la fonction exponentielle.","du nombre de bactéries, en fonction du temps")])
# O24
H24="Dérive $f$, dresse son tableau de variations, puis compare ${{k}}$ aux valeurs du tableau."
Q24="Trouver le nombre de solutions en étudiant une fonction : cas %d"
def fn(f,dom,ou=''): return "Soit $f$ la fonction définie "+dom+" par $f(x)="+f+"$.\n\nL'équation $f(x)={{k}}$ admet exactement $?$ solution(s)"+ou+"."
ind=lambda a,b:"(1+sign((r-(%s))*2+1))*(1+sign(((%s)-r)*2+1))/4"%(a,b)
CO=lambda k:"Compte, pour chaque intervalle, si ${{k}}$ est entre les deux valeurs."
E3=[('3','Degré',"Une équation de degré $3$ n'a pas toujours trois solutions : compare ${{k}}$ aux valeurs du tableau."),('1','Une seule flèche',"$f$ change de sens de variation : traite chaque intervalle, puis additionne."),('2','Extremums mal comparés',"Compare ${{k}}$ aux valeurs de $f$ aux bornes et aux extremums.")]
P3='x^3-{{p}}x{{c;+}}'
M('compter','O24d-degre-trois-sur-un-intervalle',Q24%4,"Degré 3 qui change de sens sur un intervalle.",CONT,'TCOMP-233',3,180,[
 V(fn(P3,'sur $'+I('-{{eval:2*a}}','{{eval:2*a}}')+'$'),{'a':'1..2','p':'eval:3*a^2','c':'1..6;±','r':'-3..3','m':'eval:c-2*a^3','z':'eval:c+2*a^3','k':'eval:c+a^3*r','s':'eval:sign(2-abs(r))','n':'eval:2+s*(3-s)/2'},
  [B('{{n}}',*E3)],["$f'(x)=3x^2-{{p}}=3(x^2-{{eval:a^2}})$ s'annule en $-{{a}}$ et en ${{a}}$ : $f$ est croissante, puis décroissante, puis croissante.","$f(-{{eval:2*a}})={{m}}$, $f(-{{a}})={{z}}$, $f({{a}})={{m}}$ et $f({{eval:2*a}})={{z}}$.","{{if:s>0|${{k}}$ est strictement compris entre ${{m}}$ et ${{z}}$ : une solution sur chaque intervalle, donc $3$.|{{if:s==0|${{k}}$ est l'une des valeurs extrêmes : elle est atteinte $2$ fois.|${{k}}$ n'est pas compris entre ${{m}}$ et ${{z}}$ : aucune solution.}}}}"],H24,{}),
 V(fn(P3,'sur $'+I('0','{{eval:2*a}}')+'$'),{'a':'1..2','p':'eval:3*a^2','c':'1..6;±','r':'-3..3','m':'eval:c-2*a^3','z':'eval:c+2*a^3','k':'eval:c+a^3*r','u':'eval:'+ind('-2','0'),'v':'eval:'+ind('-2','2'),'d':'eval:1-abs(sign(r+2))','n':'eval:u+v-d'},
  [B('{{n}}',('3','Degré',"Une équation de degré $3$ n'a pas toujours trois solutions : compare ${{k}}$ aux valeurs du tableau."),('1','Une seule flèche',"$f$ change de sens de variation en ${{a}}$ : traite les deux intervalles."),('2','Bornes mal comparées',"Compare ${{k}}$ aux valeurs de $f$ en $0$, en ${{a}}$ et en ${{eval:2*a}}$."))],
  ["$f'(x)=3x^2-{{p}}=3(x^2-{{eval:a^2}})$ est négatif avant ${{a}}$ et positif après : $f$ est décroissante, puis croissante.","$f(0)={{c}}$, $f({{a}})={{m}}$ et $f({{eval:2*a}})={{z}}$.","{{if:d==1|${{k}}$ est le minimum de $f$ : il est atteint une seule fois.|Sur $"+I('0','{{a}}')+"$, on trouve {{if:u==1|une solution|zéro solution}} ; sur $"+I('{{a}}','{{eval:2*a}}')+"$, {{if:v==1|une solution|zéro solution}}. En tout : ${{n}}$.}}"],H24,{}),
 V(fn('-x^3+{{p}}x^2{{c;+}}','sur $'+I('-{{a}}','{{eval:3*a}}')+'$'),{'a':'1..2','p':'eval:3*a','c':'1..6;±','r':'-1..5','z':'eval:c+4*a^3','k':'eval:c+a^3*r','s':'eval:sign(2-abs(r-2))','n':'eval:2+s*(3-s)/2'},
  [B('{{n}}',*E3)],["$f'(x)=-3x^2+{{eval:2*p}}x=3x({{eval:2*a}}-x)$ s'annule en $0$ et en ${{eval:2*a}}$ : $f$ est décroissante, puis croissante, puis décroissante.","$f(-{{a}})={{z}}$, $f(0)={{c}}$, $f({{eval:2*a}})={{z}}$ et $f({{eval:3*a}})={{c}}$.","{{if:s>0|${{k}}$ est strictement compris entre ${{c}}$ et ${{z}}$ : une solution sur chaque intervalle, donc $3$.|{{if:s==0|${{k}}$ est l'une des valeurs extrêmes : elle est atteinte $2$ fois.|${{k}}$ n'est pas compris entre ${{c}}$ et ${{z}}$ : aucune solution.}}}}"],H24,{})])
SR_='sur $\\mathbb{R}$'
MO1=[('2','Fonction monotone',"$f$ est strictement monotone : elle ne prend pas deux fois la même valeur."),('0','Aucune solution',"Cherche les limites de $f$ en $-\\infty$ et en $+\\infty$ : ${{k}}$ est entre les deux.")]
EXT=lambda q:[('1','Une seule flèche',"$f$ change de sens de variation en $0$ : traite les deux intervalles."),('2','Extremum mal comparé',"Compare ${{k}}$ au "+q+" de $f$, qui est $f(0)={{m}}$."),('0','Aucune solution',"Compare ${{k}}$ au "+q+" de $f$, qui est $f(0)={{m}}$.")]
M('compter','O24e-exponentielle-sur-r',Q24%5,"Avec une exponentielle, sur ℝ.",CONT,'TCOMP-233',3,150,[
 V(fn('\\mathrm{e}^x+{{p}}x{{q;+}}',SR_),{'p':'2..9','q':'1..9;±','k':'-9..9'},[B('1',*MO1)],["$f'(x)=\\mathrm{e}^x+{{p}}>0$ : $f$ est strictement croissante sur $\\mathbb{R}$.","Ses limites sont $-\\infty$ en $-\\infty$ et $+\\infty$ en $+\\infty$ : elle prend une seule fois chaque valeur, donc ${{k}}$ aussi."],H24,{}),
 V(fn('\\mathrm{e}^{-x}-{{p}}x{{q;+}}',SR_),{'p':'2..9','q':'1..9;±','k':'-9..9'},[B('1',*MO1)],["$f'(x)=-\\mathrm{e}^{-x}-{{p}}<0$ : $f$ est strictement décroissante sur $\\mathbb{R}$.","Ses limites sont $+\\infty$ en $-\\infty$ et $-\\infty$ en $+\\infty$ : elle prend une seule fois chaque valeur, donc ${{k}}$ aussi."],H24,{}),
 V(fn('{{h}}\\mathrm{e}^{-x^2}{{c;+}}',SR_),{'h':'3..6','c':'1..5;±','r':'1..8','m':'eval:h+c','k':'eval:c+r','n':'eval:1+sign(h-r)'},[B('{{n}}',*EXT('maximum'))],
  ["$f'(x)={{eval:-2*h}}x\\,\\mathrm{e}^{-x^2}$ est positif avant $0$ et négatif après : $f$ est croissante, puis décroissante.","Son maximum est $f(0)={{m}}$, et ses limites sont ${{c}}$ des deux côtés.","{{if:n==2|${{k}}$ est strictement compris entre ${{c}}$ et ${{m}}$ : une solution de chaque côté de $0$, donc $2$.|{{if:n==1|${{k}}$ est le maximum de $f$ : la seule solution est $0$.|${{k}}$ est plus grand que le maximum ${{m}}$ : aucune solution.}}}}"],H24,{}),
 V(fn('\\mathrm{e}^{x^2}{{c;+}}',SR_),{'c':'1..9;±','r':'-3..4','m':'eval:1+c','k':'eval:m+r','n':'eval:1+sign(r)'},[B('{{n}}',*EXT('minimum'))],
  ["$f'(x)=2x\\,\\mathrm{e}^{x^2}$ est négatif avant $0$ et positif après : $f$ est décroissante, puis croissante.","Son minimum est $f(0)={{m}}$, et ses limites sont $+\\infty$ des deux côtés.","{{if:n==2|${{k}}$ est plus grand que ${{m}}$ : une solution de chaque côté de $0$, donc $2$.|{{if:n==1|${{k}}$ est le minimum de $f$ : la seule solution est $0$.|${{k}}$ est plus petit que le minimum ${{m}}$ : aucune solution.}}}}"],H24,{})])
# O27
def tb27(xs,vals): return tab(', '.join(xs),(),['%s: %s, %s'%(x,v,p) for x,(v,p) in zip(xs,vals)])
hi=w('top','bottom'); lo=w('bottom','top')
VT="Voici le tableau de variations d'une fonction $f$ continue sur $%s$.\n\n"
Q27="Résoudre une inéquation avec un tableau de variations : cas %d"
def rs(op,dom): return "\n\nOn note $S$ l'ensemble des solutions de l'inéquation $f(x)"+op+" {{k}}$.\n\n$S=?$"
H27="Où la courbe passe-t-elle par la hauteur ${{k}}$ ? Suis les flèches pour savoir où elle est au-dessus, et où elle est en dessous."
SE=lambda m:"Regarde le sens des flèches : de ce côté, $f(x)$ est {{if:w>0|plus %s|plus %s}} que ${{k}}$."%m
def bord(l): return "L'inégalité est large : $f$ vaut ${{k}}$ à cet endroit, la borne est comprise." if l else "L'inégalité est stricte : $f$ vaut ${{k}}$ à cet endroit, la borne est exclue."
A4={'x1':'-8..-3','d':'2..4','e1':'2..4','p':'eval:x1+d','x2':'eval:p+e1','w':'1|-1','k':'-3..5','s':'1..5','t':'1..5','y1':'eval:k-w*s','y2':'eval:k+w*t'}
def m27(op,G,D,g2,d2,bas,vals,xs,dom,st,vs=A4,ds=''):
    # bas : solutions du côté où f est petite (à gauche si croissante)
    l=op in('\\leqslant','\\geqslant'); c='w' if bas else '-w'
    return V(VT%dom+tb27(xs,vals)+"\n\nDe plus, $f({{p}})={{k}}$."+rs(op,dom),vs,[S(w(G,D,c),(w(D,G,c),'Autre côté',"Regarde le sens de la flèche : c'est de ce côté que l'inégalité est fausse."),(w(g2,d2,c),'Borne',bord(l)))],st,H27,{})
ST27=lambda op:["$f$ est strictement {{if:w>0|croissante|décroissante}} et vaut ${{k}}$ en ${{p}}$."]
def cote(bas,gd):
    c='w' if bas else '-w'
    return "Donc $f(x)%s {{k}}$ pour les $x$ situés "%gd+w('à gauche','à droite',c)+" de ${{p}}$, "+("cette valeur comprise." if gd in('\\leqslant','\\geqslant') else "cette valeur exclue.")
mon=[('{{y1}}',lo),('{{y2}}',hi)]
M('compter','O27a-fonction-monotone',Q27%1,"Fonction monotone.",GF+' > variations','TCOMP-234',2,60,[
 m27('\\leqslant','[{{x1}};{{p}}]','[{{p}};{{x2}}]','[{{x1}};{{p}}[',']{{p}};{{x2}}]',True,mon,['{{x1}}','{{x2}}'],I('{{x1}}','{{x2}}'),ST27('')+[cote(True,'\\leqslant')]),
 m27('>','[{{x1}};{{p}}[',']{{p}};{{x2}}]','[{{x1}};{{p}}]','[{{p}};{{x2}}]',False,mon,['{{x1}}','{{x2}}'],I('{{x1}}','{{x2}}'),ST27('')+[cote(False,'>')]),
 m27('\\geqslant',']-\\infty;{{p}}]','[{{p}};+\\infty[',']-\\infty;{{p}}[',']{{p}};+\\infty[',False,[(w('-inf','+inf'),lo),(w('+inf','-inf'),hi)],['-inf','+inf'],'\\mathbb{R}',ST27('')+[cote(False,'\\geqslant')],{'p':'-6..6','w':'1|-1','k':'-6..6'})])
B4={'x1':'-8..-5','d':'1..3','p':'eval:x1+d','g':'1..2','c':'eval:p+g','j':'1..3','q':'eval:c+j','l':'1..3','x2':'eval:q+l','w':'1|-1','k':'-3..5','s':'1..5','t':'1..5','u':'1..5','y1':'eval:k-w*s','m':'eval:k+w*t','y2':'eval:k-w*u'}
MIL="$f$ {{if:w>0|dépasse ${{k}}$ entre ${{p}}$ et ${{q}}$, autour de son maximum|est sous ${{k}}$ entre ${{p}}$ et ${{q}}$, autour de son minimum}}."
def ch(op,dedans,inR=False):
    l=op in('\\leqslant','\\geqslant'); a,b=(']-\\infty','+\\infty[') if inR else ('[{{x1}}','{{x2}}]')
    mi=lambda f:('[' if f else ']')+'{{p}};{{q}}'+(']' if f else '['); un=lambda f:a+';{{p}}'+(']' if f else '[')+'\\cup'+('[' if f else ']')+'{{q}};'+b
    c='w' if dedans else '-w'
    vals=[(w('-inf','+inf'),lo),('{{m}}',hi),(w('-inf','+inf'),lo)] if inR else [('{{y1}}',lo),('{{m}}',hi),('{{y2}}',lo)]
    xs=['-inf','{{c}}','+inf'] if inR else ['{{x1}}','{{c}}','{{x2}}']; dom='\\mathbb{R}' if inR else I('{{x1}}','{{x2}}')
    return V(VT%dom+tb27(xs,vals)+"\n\nDe plus, $f({{p}})=f({{q}})={{k}}$."+rs(op,dom),B4,[S(w(mi(l),un(l),c),(w(un(l),mi(l),c),'Autre côté',"Regarde le sens des flèches : c'est là que l'inégalité est fausse."),(w(mi(not l),un(not l),c),'Bornes',bord(l)),(w('[{{p}};{{c}}]' if l else ']{{p}};{{c}}]',a+';{{p}}'+(']' if l else '['),c),'Morceau oublié',"Il manque un morceau : regarde aussi la deuxième flèche."))],
      ["$f$ vaut ${{k}}$ en ${{p}}$ et en ${{q}}$. "+MIL,"Donc $f(x)"+op+" {{k}}$ "+w("entre ${{p}}$ et ${{q}}$","avant ${{p}}$ et après ${{q}}$",c)+", ces deux valeurs "+("comprises." if l else "exclues.")],H27,{})
M('compter','O27b-fonction-qui-change-de-sens',Q27%2,"Fonction qui monte puis descend, ou l'inverse.",GF+' > variations','TCOMP-234',2,75,[ch('\\leqslant',False),ch('>',True),ch('\\geqslant',True,True)])
C4={'x1':'-8..-3','d':'2..4','c':'eval:x1+d','g':'2..4','x2':'eval:c+g','w':'1|-1','y1':'-4..4','t':'3..7','u':'2..7','v':'1..4','m':'eval:y1+w*t','y2':'eval:m-w*u'}
D4='[{{x1}};{{x2}}]'
def tj(op1,op2,k,toujours,st,errs,cond=()):
    return V(VT%I('{{x1}}','{{x2}}')+tb27(['{{x1}}','{{c}}','{{x2}}'],[('{{y1}}',lo),('{{m}}',hi),('{{y2}}',lo)])+"\n\nOn note $S$ l'ensemble des solutions de l'inéquation $f(x)"+w(op1,op2)+" {{k}}$.\n\n$S=?$",{**C4,'k':k},[S(D4 if toujours else '\\emptyset',*errs)],st,"Quelle est la plus grande valeur prise par $f$ ? et la plus petite ? Compare-les à ${{k}}$.",{},cond)
MX="{{if:w>0|Le maximum|Le minimum}} de $f$ est ${{m}}$"
INV=lambda t:('\\emptyset' if t else D4,'Conclusion inverse',"Compare ${{k}}$ à ${{m}}$, {{if:w>0|la plus grande|la plus petite}} valeur de $f$.")
M('compter','O27c-toujours-ou-jamais-vraie',Q27%3,"Inéquation toujours vraie ou jamais vraie.",GF+' > variations','TCOMP-234',2,60,[
 tj('\\leqslant','\\geqslant','eval:m+w*v',True,[MX+", {{if:w>0|plus petit|plus grand}} que ${{k}}$.","L'inégalité est vraie pour tout $x$ de $"+I('{{x1}}','{{x2}}')+"$."],[INV(True),('[{{x1}};{{c}}]','Une seule flèche',"Regarde aussi la deuxième flèche."),('\\mathbb{R}','Domaine',"$f$ n'est définie que sur $"+I('{{x1}}','{{x2}}')+"$.")]),
 tj('\\geqslant','\\leqslant','eval:m+w*v',False,[MX+", {{if:w>0|plus petit|plus grand}} que ${{k}}$ : $f(x)$ n'atteint jamais ${{k}}$.","Il n'y a aucune solution : $S=\\emptyset$."],[INV(False),('\\{ {{c}} \\}','Extremum',"En ${{c}}$, $f$ vaut ${{m}}$, et non ${{k}}$.")]),
 tj('\\leqslant','\\geqslant','eval:m',True,[MX+" : aucune valeur de $f$ n'est {{if:w>0|plus grande|plus petite}}.","L'inégalité est large : elle est vraie pour tout $x$ de $"+I('{{x1}}','{{x2}}')+"$, même en ${{c}}$."],[INV(True),('[{{x1}};{{c}}[\\cup]{{c}};{{x2}}]','Extremum exclu',"L'inégalité est large : $f({{c}})={{k}}$ convient."),('\\{ {{c}} \\}','Seulement l\'extremum',"${{c}}$ est solution, mais les autres valeurs de $x$ aussi.")]),
 tj('>','<','eval:m',False,[MX+" : $f(x)$ peut être égal à ${{k}}$, mais jamais {{if:w>0|plus grand|plus petit}}.","L'inégalité est stricte : $S=\\emptyset$."],[INV(False),('\\{ {{c}} \\}','Extremum compris',"L'inégalité est stricte : $f({{c}})={{k}}$ ne convient pas.")])])

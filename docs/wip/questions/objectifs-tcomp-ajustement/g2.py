# Groupes C et D, dossier « droite » : O09, O10, O11, O18
from lib import *
G='droite'
# --- O09
H9="Pour chaque point, calcule l'écart entre son ordonnée et celle de la droite pour le même $x$. Que faut-il faire avant d'additionner ?"
def somme(xs,vs,conds=()):
    k=len(xs); D=['d%d'%(i+1) for i in range(k)]; S='+'.join('%s^2'%x for x in D); dr=['a*(%s)+b'%x for x in xs]
    return V(P("On ajuste une série par la droite d'équation $y={{a}}x{{b;+}}$.",tab(['$x$','$y$'],*[[m(e(x)),m(e('%s+%s'%(l,z)))] for x,l,z in zip(xs,dr,D)]),"La somme des carrés des écarts entre les points et la droite est $?$."),{**vs,**{z:'-3..3' for z in D}},
      B(e(S),(e('+'.join(D)),'Sans carré',"Élève chaque écart au carré avant d'additionner : sinon, les écarts positifs et négatifs se compensent."),(e('('+'+'.join(D)+')^2'),'Carré de la somme',"Élève chaque écart au carré, puis additionne : ce n'est pas le carré de la somme."),(e('(%s)/%d'%(S,k)),'Moyenne',"On demande la somme : ne divise pas par le nombre de points.")),
      ["Ordonnées sur la droite : "+' ; '.join(m(e(l)) for l in dr)+".","Écarts : "+' ; '.join(m('{{%s}}'%z) for z in D)+".","Somme des carrés : $"+'+'.join('{{%s;()}}^2'%z for z in D)+"="+e(S)+"$."],H9,['*'.join(D)+' != 0',*conds])
M(G,'O09-somme-des-carres',"Calculer la somme des carrés des écarts","Trois ou quatre points et une droite.",AFF,'TCOMP-321',2,120,[
 somme(['1','2','3'],{'a':'2..5','b':'1..9'}),somme(['1','2','4','5'],{'a':'2..4','b':'1..9'}),somme(['2','4','5'],{'a':'-4..-2','b':'25..35'})])
# --- O10 : D2 a pour équation y = (a+1)x + b − 2 ; l'écart à D2 est d − x + 2
def deux(xs,a,b,best):
    D=['d%d'%(i+1) for i in range(len(xs))]; F2=['(%s-(%d)+2)'%(z,x) for z,x in zip(D,xs)]
    s1,s2='+'.join('%s^2'%z for z in D),'+'.join('%s^2'%z for z in F2)
    def cs(s,o,l): return B(e(s),(e(o),'Droites échangées',"C'est la somme pour l'autre droite."),(e('+'.join('abs(%s)'%z for z in l)),'Sans carré',"Élève chaque écart au carré avant d'additionner."),(e('(%s)/%d'%(s,len(l))),'Moyenne',"On demande la somme : ne divise pas par le nombre de points."))
    ec=lambda l:' ; '.join(m(e(z)) for z in l)
    return V(P("On hésite entre deux droites pour ajuster une série :","- la droite $D_1$ d'équation $y={{a}}x{{b;+}}$ ;\n- la droite $D_2$ d'équation $y={{eval:a+1}}x{{eval:b-2;+}}$.",tab(['$x$','$y$'],*[[m(str(x)),m(e('a*%d+b+%s'%(x,z)))] for x,z in zip(xs,D)]),"La somme des carrés des écarts est $S_1=?$ pour $D_1$ et $S_2=?$ pour $D_2$.","Au sens des moindres carrés, la meilleure des deux est :",choix('la droite $D_1$','la droite $D_2$',fixe=True)),
      {'a':a,'b':b,**{z:'-3..3' for z in D}},[cs(s1,s2,D),cs(s2,s1,F2),Q(best,('Plus grande somme',"La meilleure droite est celle dont la somme des carrés est la plus petite."))],
      ["Écarts à $D_1$ : "+ec(D)+". Donc $S_1="+e(s1)+"$.","Écarts à $D_2$ : "+ec(F2)+". Donc $S_2="+e(s2)+"$.","La plus petite somme est $S_%d$ : la droite $D_%d$ est la meilleure des deux."%(best+1,best+1)],
      "Calcule les écarts pour chaque droite. La meilleure droite est celle qui passe au plus près des points.",['(%s) %s (%s)'%(s1,'<' if best==0 else '>',s2)])
M(G,'O10-la-meilleure-droite',"Choisir la meilleure droite au sens des moindres carrés","Deux sommes à calculer, puis la droite à choisir.",AFF,'TCOMP-321',2,180,[
 deux((1,3,4),'2..4','3..9',0),deux((1,3,4),'2..4','3..9',1),deux((1,2,5),'-5..-3','25..35',0),deux((1,2,5),'-5..-3','25..35',1)])
# --- O11
def droite(st,tx,ty,us,vs,conds=()):
    S=Serie(us); k=S.k
    return V(P(st,S.tableau(tx,ty),"La droite des moindres carrés a pour équation $y=ax+b$.","Au centième près, $a\\approx ?$ et $b\\approx ?$."),{**vs,**S.calculs()},
      [A('p',2,('q','a et b échangés',"Tu as échangé $a$ et $b$ : c'est $a$ qui multiplie $x$."),('sxy/syy','x en fonction de y',"Tu as échangé les deux listes : ici, on exprime $y$ en fonction de $x$."),('(y%d-y1)/(%d)'%(k,us[-1]-us[0]),'Premier et dernier points',"Tu as utilisé seulement le premier et le dernier point : la droite des moindres carrés tient compte de tous les points.")),
       A('q',2,('p','a et b échangés',"Tu as échangé $a$ et $b$ : $b$ est le terme constant."),('ym','Ordonnée du point moyen',"C'est l'ordonnée du point moyen : $b$ est l'ordonnée de la droite quand $x$ vaut $0$."),('-q','Signe',"Vérifie le signe de $b$."))],
      ["On saisit les valeurs de $x$ dans une liste, celles de $y$ dans une autre.","On demande une régression linéaire : $a\\approx{{eval:p;a2}}$ et $b\\approx{{eval:q;a2}}$.","La droite passe par le point moyen, de coordonnées ${{x0}}$ et ${{eval:ym;d}}$ : cela permet de vérifier."],
      "La régression linéaire de la calculatrice donne $a$ et $b$. Dans quel ordre faut-il saisir les deux listes ?",['abs(q) > 0.05','syy > 0',*conds])
U5,U5b=(-4,-2,0,1,5),(-3,-1,0,1,3)
M(G,'O11-droite-des-moindres-carres',"Déterminer la droite des moindres carrés","Tableau de cinq valeurs, a et b arrondis au centième, par n'importe quelle méthode.",AFF,'TCOMP-327',2,150,[
 droite("Un glacier a relevé la température $x$ (en °C) et sa recette $y$ (en dizaines d'euros) pendant cinq jours.","Température $x$","Recette $y$",U5,{'x0':'22..26','a':'2..4','c':'50..70',**Serie(U5).bruits(4)}),
 droite("On a relevé l'âge $x$ (en années) et l'autonomie $y$ (en km) de cinq vélos électriques.","Âge $x$","Autonomie $y$",U5b,{'x0':'4..6','a':'-8..-5','c':'60..75',**Serie(U5b).bruits(4)}),
 droite("On a relevé la surface $x$ (en m²) et le loyer $y$ (en dizaines d'euros) de cinq appartements.","Surface $x$","Loyer $y$",U5,{'x0':'40..60','a':'1..2','c':'70..90',**Serie(U5).bruits(3)})])
# --- O18
def prevoir(st,ty,vs,phrase):
    S=Serie((-2,-1,0,1,2),x0='3'); R="Avec ces valeurs arrondies, "
    t=tab(['Année','Rang $x$',ty],*[[m(e('d0+%d'%i)),m(str(i+1)),m('{{y%d}}'%(i+1))] for i in range(5)])
    r='pr*g+qr'
    return V(P(st,t,"La droite des moindres carrés a pour équation $y=ax+b$. Au centième près, $a\\approx ?$ et $b\\approx ?$.",R+phrase),{**vs,**S.calculs(),'d0':'2018..2021','g':'8..12','w':e('d0+g-1'),'pr':e('round(100*p)/100'),'qr':e('round(100*q)/100')},
      [A('p',2,('q','a et b échangés',"Tu as échangé $a$ et $b$ : c'est $a$ qui multiplie $x$."),('10/syy*p','x en fonction de y',"Tu as échangé les deux listes : ici, on exprime $y$ en fonction de $x$."),('(y5-y1)/4','Premier et dernier points',"Tu as utilisé seulement le premier et le dernier point : la droite tient compte de tous les points.")),
       A('q',2,('p','a et b échangés',"Tu as échangé $a$ et $b$ : $b$ est le terme constant."),('ym','Ordonnée du point moyen',"C'est l'ordonnée du point moyen : $b$ est l'ordonnée de la droite quand $x$ vaut $0$."),('ym-2*p','Année de départ',"C'est l'ordonnée de la droite pour le rang $1$ : $b$ correspond au rang $0$.")),
       B(e('round(%s)'%r),(e('round(pr*(g-1)+qr)'),'Rang décalé',"Rang décalé : la première année a le rang $1$, pas le rang $0$."),(e('round(pr*w+qr)'),'Année au lieu du rang',"Remplace $x$ par le rang de l'année, pas par l'année elle-même."),(e('round(pr*g)'),'Terme constant oublié',"Tu as oublié d'ajouter $b$."))],
      ["Avec la calculatrice, $a\\approx{{eval:p;a2}}$ et $b\\approx{{eval:q;a2}}$.","Rang de l'année ${{w}}$ : ${{w}}-{{d0}}+1={{g}}$.","Estimation : $y={{eval:pr;d}}\\times{{g}}+{{eval:qr;d}}\\approx"+e('round(%s)'%r)+"$."],
      "Saisis les rangs et les valeurs de $y$ dans la calculatrice. Quel est ensuite le rang de l'année demandée ?",['abs(%s-round(%s)) < 0.4'%(r,r),'abs(p) > 0.5'])
N5=Serie((-2,-1,0,1,2)).bruits(3)
M(G,'O18-ajuster-puis-prevoir',"Déterminer la droite des moindres carrés, puis prévoir","Relevé sur cinq années, droite à la calculatrice, estimation pour une année future.",AFF,'TCOMP-328',3,210,[
 prevoir("Une médiathèque a relevé chaque année son nombre $y$ d'inscrits (en centaines).","Inscrits $y$",{'a':'3..7','c':'45..70',**N5},"on estime le nombre d'inscrits en ${{w}}$ à $?$ centaines (arrondi à l'unité)."),
 prevoir("Une commune a relevé chaque année sa consommation $y$ d'eau (en milliers de m³).","Eau $y$",{'a':'-7..-4','c':'110..140',**N5},"on estime la consommation en ${{w}}$ à $?$ milliers de m³ (arrondi à l'unité)."),
 prevoir("Un festival a relevé chaque année son nombre $y$ de spectateurs (en milliers).","Spectateurs $y$",{'a':'2..5','c':'35..60',**N5},"on estime le nombre de spectateurs en ${{w}}$ à $?$ milliers (arrondi à l'unité).")])

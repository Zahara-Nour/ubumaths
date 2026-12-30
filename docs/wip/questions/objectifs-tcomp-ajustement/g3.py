# Groupe E, dossier « variable » : O19 à O24
from lib import *
G='variable'
EXP=r'\mathrm{e}'
CH=('$z=\\ln(y)$','$t=x^2$','$z=\\dfrac{1}{y}$')
# --- O19a : trois nuages, un seul est aligné
def nuage(titre,nx,ny,xs,ys): return '```nuage\ntitre: %s\nnom x: %s\nnom y: %s\nx: %s\ny: %s\ntaille: petite\n```'%(titre,nx,ny,' ; '.join(xs),' ; '.join(ys))
def redresse(j,y,ln,inv,vs):
    "y, ln(y) et 1/y : expressions en X (l'abscisse), déjà arrondies"
    xs=list(map(str,range(1,7))); f=lambda t:[e(t.replace('X',x),'d') for x in xs]
    er=('Nuage courbé',"Regarde ce nuage : ses points dessinent une courbe, pas une droite.")
    return V(P("Le nuage d'une série $(x\\,;y)$ dessine une courbe. On essaie trois changements de variable.",nuage('Nuage 1, z = ln(y)','x','z',xs,f(ln)),nuage('Nuage 2, t = x²','t','y',[str(int(x)**2) for x in xs],f(y)),nuage('Nuage 3, z = 1/y','x','z',xs,f(inv)),"Le changement de variable qui permet un ajustement par une droite est :",choix(*CH,fixe=True)),vs,Q(j,er,er),
      ["Les points du nuage %d sont presque alignés ; les deux autres nuages sont courbés."%(j+1),"Le changement de variable qui convient est "+CH[j]+"."],"Un ajustement par une droite convient quand les points sont presque alignés.")
R=lambda n,x:'round(%d*(%s))/%d'%(10**n,x,10**n)
ex='c*exp(%sk*X/10)'
T19="Choisir un changement de variable : cas %d"
M(G,'O19a-trois-nuages',T19%1,"Trois nuages obtenus par changement de variable : lequel est aligné ?",CHG,'TCOMP-323',1,60,[
 redresse(0,R(1,ex%''),R(2,'ln(c)+k*X/10'),R(3,'1/(%s)'%(ex%'')),{'k':'8..10','c':'2..5'}),
 redresse(0,R(2,'10*'+ex%'-'),R(2,'ln(10*c)-k*X/10'),R(3,'1/(10*%s)'%(ex%'-')),{'k':'7..9','c':'20..40'}),
 redresse(1,'a*X^2+b',R(2,'ln(a*X^2+b)'),R(3,'1/(a*X^2+b)'),{'a':'2..5','b':'1..4'}),
 redresse(2,R(1,'100/(a*X+b)'),R(2,'ln(100/(a*X+b))'),R(2,'(a*X+b)/100'),{'a':'3..6','b':'1..2'})])
# --- O19b : quatre coefficients de corrélation
def parmi(j,rs,vs,er):
    noms=['$x$ et $y$','$x$ et $z=\\ln(y)$','$t=x^2$ et $y$','$x$ et $z=1/y$']
    return V(P("Le nuage d'une série $(x\\,;y)$ dessine une courbe. On calcule le coefficient de corrélation $r$ avant et après trois changements de variable.",tab(['Variables','$r$'],*[[n,m(e(x,'d'))] for n,x in zip(noms,rs)]),"Le changement de variable qui permet le meilleur ajustement par une droite est :",choix(*CH,fixe=True)),vs,Q(j,*er),
      ["Plus $r$ est proche de $1$ ou de $-1$, plus les points sont proches d'une droite.","La valeur la plus proche de $1$ ou de $-1$ est "+m(e(rs[j+1],'d'))+" : le changement de variable qui convient est "+CH[j]+"."],"Le signe de $r$ ne compte pas ici. Quelle valeur est la plus proche de $1$ ou de $-1$ ?")
FA=('Liaison plus faible',"Un autre changement de variable donne une valeur de $r$ plus proche de $1$ ou de $-1$."); SI=('Signe pris en compte',"C'est la plus grande valeur, mais une valeur négative plus proche de $-1$ indique un meilleur ajustement.")
VR={'s':'995..999','t':'961..979','u':'921..949','v':'861..899'}
M(G,'O19b-quatre-coefficients',T19%2,"Quatre coefficients de corrélation : quel changement de variable garder ?",CHG,'TCOMP-323',2,60,[
 parmi(0,['-t/1000','-s/1000','-v/1000','u/1000'],VR,[FA,SI]),parmi(1,['-t/1000','-u/1000','-s/1000','v/1000'],VR,[FA,SI]),
 parmi(2,['u/1000','t/1000','v/1000','-s/1000'],VR,[SI,FA]),parmi(0,['u/1000','s/1000','t/1000','-v/1000'],VR,[FA,FA])])
# --- O20
def remplir(nv,defi,vs,rep,err,exemple,hint,conds=()):
    L=range(1,5)
    return V(P("On pose "+defi+". Complète le tableau"+(" (arrondis au centième)." if nv=='ln' else "."),tab(['$x$','$y$','$t$' if nv=='t' else '$z$'],*[['${{x%d}}$'%i,'${{y%d}}$'%i,'$?$'] for i in L])),vs,[rep(str(i),err(str(i))) for i in L],exemple,hint,conds)
M(G,'O20-nouvelle-variable',"Calculer les valeurs d'une nouvelle variable","Tableau à compléter après un changement de variable : ln(y), x² ou 1/y.",CHG,'TCOMP-323',1,120,[
 remplir('ln','$z=\\ln(y)$',{**{'x%d'%i:str(i) for i in range(1,5)},'y1':'12..25','y2':'30..60','y3':'70..150','y4':'200..450'},lambda i,er:A('ln(y%s)'%i,2,*er),
   lambda i:[('ln(y%s)/ln(10)'%i,'Touche log',"Tu as utilisé la touche log de la calculatrice : ici, il faut la touche ln."),('ln(x%s)'%i,'ln(x) au lieu de ln(y)',"La nouvelle variable se calcule avec $y$, pas avec $x$.")],
   ["On calcule le logarithme népérien de chaque valeur de $y$.","Première ligne : $z=\\ln({{y1}})\\approx{{eval:ln(y1);a2}}$.","Dernière ligne : $z=\\ln({{y4}})\\approx{{eval:ln(y4);a2}}$."],"Quelle colonne sert à calculer $z$ ? Quelle touche de la calculatrice faut-il utiliser ?"),
 remplir('t','$t=x^2$',{'x1':'3..4','x2':'5..6','x3':'7..8','x4':'9..12','a':'2..3','b':'4..9',**{'n%d'%i:'-3..3' for i in range(1,5)},**{'y%d'%i:e('a*x%d^2+b+n%d'%(i,i)) for i in range(1,5)}},lambda i,er:B(e('x%s^2'%i),*er),
   lambda i:[(e('2*x%s'%i),'Double',"Le carré de $x$ est $x$ multiplié par lui-même, pas par $2$."),(e('y%s^2'%i),'Carré de y',"La nouvelle variable se calcule avec $x$, pas avec $y$.")],
   ["On calcule le carré de chaque valeur de $x$.","Première ligne : $t={{x1}}^2={{eval:x1^2}}$.","Dernière ligne : $t={{x4}}^2={{eval:x4^2}}$."],"Quelle colonne sert à calculer $t$ ?"),
 remplir('inv','$z=\\dfrac{1}{y}$',{'x1':'3','x2':'6','x3':'7','x4':'9','y1':'50|40','y2':'25|20','y3':'10|8','y4':'5|4'},lambda i,er:D_('1/y%s'%i,*er),
   lambda i:[('y%s/10'%i,'Divisé par 10',"L'inverse de $y$, c'est $1$ divisé par $y$."),('1/x%s'%i,'Inverse de x',"La nouvelle variable se calcule avec $y$, pas avec $x$.")],
   ["On calcule l'inverse de chaque valeur de $y$.","Première ligne : $z=1\\div{{y1}}={{eval:1/y1;d}}$.","Dernière ligne : $z=1\\div{{y4}}={{eval:1/y4;d}}$."],"Quelle colonne sert à calculer $z$ ? Que veut dire diviser $1$ par un nombre ?")])
# --- O21
AFFI="$z={{eval:A/100;d}}x{{if:B>0|+|-}}{{eval:abs(B)/100;d}}$"
POSE="On pose $z=\\ln(y)$. La calculatrice donne l'ajustement "+AFFI+"."
def versk(st,vs):
    return V(P(st+" "+POSE,"On en déduit $y\\approx k\\,"+EXP+"^{mx}$, avec $k\\approx ?$ (arrondi au dixième) et $m=?$."),vs,
      [A('exp(B/100)',1,('B/100','k = b',"C'est la valeur de $\\ln(k)$ : pour trouver $k$, prends l'exponentielle."),('ln(B/100)','Logarithme au lieu de l\'exponentielle',"Pour revenir de $z$ à $y$, utilise l'exponentielle, pas le logarithme."),('exp(A/100)','Mauvais coefficient',"Tu as utilisé le coefficient de $x$ : $k$ vient du terme constant.")),
       D_('A/100',(e('B/100','d'),'Terme constant',"C'est le terme constant : $m$ est le nombre qui multiplie $x$."),(e('-A/100','d'),'Signe',"Le signe ne change pas quand on prend l'exponentielle."),('{{eval:round(100*exp(A/100))/100;d}}','Exponentielle en trop',"L'exponentielle est déjà écrite : $m$ reste en exposant."))],
      ["Puisque $z=\\ln(y)$, on a $y="+EXP+"^{z}$.","Donc $y\\approx "+EXP+"^{ {{eval:A/100;d}}x+{{eval:B/100;d}} }$, soit $y\\approx "+EXP+"^{ {{eval:B/100;d}} }\\times "+EXP+"^{ {{eval:A/100;d}}x }$.","Ainsi $k="+EXP+"^{ {{eval:B/100;d}} }\\approx{{eval:exp(B/100);a1}}$ et $m={{eval:A/100;d}}$."],
      "Comment revenir de $z=\\ln(y)$ à $y$ ? L'exponentielle d'une somme est un produit.",['mod(A,10) != 0','mod(B,10) != 0'])
M(G,'O21-revenir-a-y',"Exprimer y en fonction de x après un ajustement de ln(y)","De z = ax + b à une exponentielle : constante au dixième et coefficient de l'exposant.",CHG,'TCOMP-323',2,120,[
 versk("On étudie une série $(x\\,;y)$.",{'A':'12..68','B':'121..389'}),
 versk("On a relevé la concentration $y$ d'un médicament dans le sang (en mg/L) au bout de $x$ heures.",{'A':'-48..-12','B':'151..389'}),
 versk("On a relevé le nombre $y$ de bactéries (en milliers) au bout de $x$ heures.",{'A':'21..69','B':'111..249'})])
# --- O22
T22="Estimer une valeur après un changement de variable : cas %d"
def estln(st,vs,phrase):
    z='A*g/100+B/100'
    return V(P(st+" "+POSE,phrase),vs,B(e('round(exp(%s))'%z),(e('round(%s)'%z),'z au lieu de y',"Tu as calculé $z$, c'est-à-dire $\\ln(y)$ : il reste à revenir à $y$."),(e('round(exp(A*g/100))'),'Terme constant oublié',"Tu as oublié le terme constant dans l'exposant."),(e('round(exp(A/100)*g+exp(B/100))'),'Exponentielle de chaque nombre',"Calcule d'abord $z$, puis prends l'exponentielle du résultat.")),
      ["On remplace $x$ par ${{g}}$ : $z={{eval:A/100;d}}\\times{{g}}{{if:B>0|+|-}}{{eval:abs(B)/100;d}}={{eval:%s;d}}$."%z,"Puisque $z=\\ln(y)$, on a $y="+EXP+"^{ {{eval:%s;d}} }\\approx{{eval:round(exp(%s))}}$."%(z,z)],"Calcule d'abord $z$. Comment revenir ensuite de $z=\\ln(y)$ à $y$ ?",['mod(A,10) != 0','exp(%s) > 15'%z,'exp(%s) < 999'%z,'abs(exp(%s)-round(exp(%s))) < 0.45'%(z,z)])
M(G,'O22a-logarithme',T22%1,"Ajustement de ln(y) : calculer z, puis revenir à y.",CHG,'TCOMP-323',2,90,[
 estln("On a relevé le nombre $y$ de bactéries (en milliers) au bout de $x$ heures.",{'A':'21..49','B':'111..249','g':'6..12'},"Au bout de ${{g}}$ heures, on estime le nombre de bactéries à $?$ milliers (arrondi à l'unité)."),
 estln("On a relevé la concentration $y$ d'un médicament dans le sang (en mg/L) au bout de $x$ heures.",{'A':'-29..-11','B':'421..519','g':'4..9'},"Au bout de ${{g}}$ heures, on estime la concentration à $?$ mg/L (arrondi à l'unité)."),
 estln("On a relevé le nombre $y$ d'abonnés d'une chaîne (en milliers) au bout de $x$ mois.",{'A':'11..29','B':'151..289','g':'8..15'},"Au bout de ${{g}}$ mois, on estime le nombre d'abonnés à $?$ milliers (arrondi à l'unité).")])
def estcarre(st,vs,phrase):
    return V(P(st+" On pose $t=x^2$. La calculatrice donne l'ajustement $y={{eval:A/10;d}}t+{{b}}$.",phrase),vs,D_('A*g^2/10+b',(e('A*g/10+b','d'),'x au lieu de t',"Tu as remplacé $t$ par $x$ : calcule d'abord $t=x^2$."),(e('(A*g/10)^2+b','d'),'Carré du produit',"Seul $x$ est au carré, pas le coefficient."),(e('A*g^2/10','d'),'Terme constant oublié',"Tu as oublié d'ajouter le terme constant.")),
      ["On calcule $t={{g}}^2={{eval:g^2}}$.","On remplace $t$ : $y={{eval:A/10;d}}\\times{{eval:g^2}}+{{b}}={{eval:A*g^2/10+b;d}}$."],"Calcule d'abord la nouvelle variable, puis utilise l'ajustement.",['mod(A,10) != 0'])
def estinv(st,vs,phrase):
    z='A*g/1000+B/1000'
    return V(P(st+" On pose $z=\\dfrac{1}{y}$. La calculatrice donne l'ajustement $z={{eval:A/1000;d}}x+{{eval:B/1000;d}}$.",phrase),vs,A('1000/(A*g+B)',1,(z,'z au lieu de y',"Tu as calculé $z$, l'inverse de $y$ : il reste à revenir à $y$."),('1000/(A*g)','Terme constant oublié',"Tu as oublié le terme constant avant de prendre l'inverse."),('1000/(A*g)+1000/B','Inverse de chaque nombre',"Calcule d'abord $z$, puis prends l'inverse du résultat.")),
      ["On remplace $x$ par ${{g}}$ : $z={{eval:A/1000;d}}\\times{{g}}+{{eval:B/1000;d}}={{eval:%s;d}}$."%z,"Puisque $z$ est l'inverse de $y$, on a $y=1\\div{{eval:%s;d}}\\approx{{eval:1000/(A*g+B);a1}}$."%z],"Calcule d'abord $z$. Comment revenir ensuite de l'inverse de $y$ à $y$ ?",['floor(10000/(A*g+B)) != 10000/(A*g+B)'])
M(G,'O22b-carre-ou-inverse',T22%2,"Ajustement avec x² ou avec 1/y : revenir aux variables de départ.",CHG,'TCOMP-323',2,90,[
 estcarre("On a relevé la distance de freinage $y$ d'une voiture (en m) selon sa vitesse $x$ (en m/s).",{'A':'1','b':'1..4','g':'12|14|16|18|22|24|26|28'},"Pour une vitesse de ${{g}}$ m/s, on estime la distance de freinage à $?$ m."),
 estcarre("On a relevé la masse $y$ d'une pizza (en g) selon son rayon $x$ (en cm).",{'A':'11..19','b':'10..40','g':'11..19'},"Pour un rayon de ${{g}}$ cm, on estime la masse à $?$ g."),
 estinv("On a relevé la durée $y$ d'un trajet (en h) selon la vitesse moyenne $x$ du train (en km/h).",{'A':'2..5','B':'11..29','g':'60|80|110|120|140'},"Pour une vitesse de ${{g}}$ km/h, on estime la durée à $?$ h (arrondi au dixième)."),
 estinv("On a relevé l'intensité $y$ d'un courant (en mA) selon la résistance $x$ du circuit (en ohms).",{'A':'2..4','B':'11..19','g':'15|22|33|47'},"Pour une résistance de ${{g}}$ ohms, on estime l'intensité à $?$ mA (arrondi au dixième).")])
# --- O23
T23="Déterminer quand une valeur est dépassée, ajustement exponentiel : cas %d"
def seuil(st,sens,vs,phrase):
    f=lambda x:'exp(A*(%s)/100+B/100)'%x; up=sens>0; L='(ln(z)-B/100)/(A/100)'
    c=[f('g')+(' > z' if up else ' < z'),f('g-1')+(' < z' if up else ' > z'),'z < 999','z > 9','mod(A,10) != 0','abs(%s-round(%s)) > 0.1'%(L,L)]
    return V(P(st+" "+POSE,phrase),{**vs,'z':e('round(%s)'%f('g-1/2'))},B('{{g}}',(e('g-1'),'Trop tôt',"Pour ce nombre, le seuil n'est pas encore franchi : cherche l'entier suivant."),(e('g+1'),'Trop tard',"Le seuil est déjà franchi pour le nombre entier précédent."),(e('floor(abs((z-B/100)/(A/100)))+1'),'ln oublié',"L'ajustement donne $\\ln(y)$ : compare-le à $\\ln({{z}})$, pas à ${{z}}$.")),
      ["On cherche $x$ tel que $y%s{{z}}$, c'est-à-dire $z%s\\ln({{z}})$."%(('>','>') if up else ('<','<')),"On résout ${{eval:A/100;d}}x+{{eval:B/100;d}}%s\\ln({{z}})$."%('>' if up else '<'),"On obtient $x>s$, avec $s\\approx{{eval:%s;a2}}$%s."%(L,'' if up else " (diviser par un nombre négatif change le sens de l'inégalité)"),"Le premier nombre entier qui convient est ${{g}}$."],
      "Traduis la condition sur $y$ par une condition sur $z=\\ln(y)$, puis résous l'inéquation.",c)
M(G,'O23a-quantite-qui-augmente',T23%1,"La quantité augmente.",CHG,'TCOMP-323',3,150,[
 seuil("On a relevé le nombre $y$ de bactéries (en milliers) au bout de $x$ heures.",1,{'A':'21..49','B':'111..249','g':'6..12'},"Selon cet ajustement, le premier nombre entier d'heures pour lequel il y a plus de ${{z}}$ milliers de bactéries est $?$."),
 seuil("On a relevé le nombre $y$ d'abonnés d'une chaîne (en milliers) au bout de $x$ mois.",1,{'A':'11..29','B':'151..289','g':'8..18'},"Selon cet ajustement, le premier nombre entier de mois pour lequel la chaîne a plus de ${{z}}$ milliers d'abonnés est $?$.")])
M(G,'O23b-quantite-qui-diminue',T23%2,"La quantité diminue : le sens de l'inégalité change.",CHG,'TCOMP-323',3,150,[
 seuil("On a relevé la concentration $y$ d'un médicament dans le sang (en mg/L) au bout de $x$ heures.",-1,{'A':'-29..-11','B':'421..519','g':'5..12'},"Selon cet ajustement, le premier nombre entier d'heures pour lequel la concentration est inférieure à ${{z}}$ mg/L est $?$."),
 seuil("On a relevé le nombre $y$ de noyaux radioactifs d'un échantillon (en milliers) au bout de $x$ jours.",-1,{'A':'-24..-11','B':'451..589','g':'8..16'},"Selon cet ajustement, le premier nombre entier de jours pour lequel il reste moins de ${{z}}$ milliers de noyaux est $?$.")])
# --- O24
def expo(st,ty,vs,phrase):
    ys=['y%d'%i for i in range(1,6)]
    dy={y:e('round(exp(B/10+A*%d/100))+n%d'%(i,i+1)) for i,y in enumerate(ys)}
    p='(2*ln(y5)+ln(y4)-ln(y2)-2*ln(y1))/10'; mo='('+'+'.join('ln(%s)'%y for y in ys)+')/5'
    r='exp(pr*g+qr)'
    return V(P(st,tab(['$x$',ty],*[[m(str(i)),m('{{%s}}'%y)] for i,y in enumerate(ys)]),"On pose $z=\\ln(y)$, sans arrondir. La droite des moindres carrés de $z$ en $x$ a pour équation $z=ax+b$. Au centième près, $a\\approx ?$ et $b\\approx ?$.","Avec ces valeurs arrondies, "+phrase),
      {**vs,**{'n%d'%i:'-1..1' for i in range(1,6)},**dy,'p':e(p),'q':e('%s-2*p'%mo),'pr':e('round(100*p)/100'),'qr':e('round(100*q)/100')},
      [A('p',2,('(2*y5+y4-y2-2*y1)/10','Ajustement de y',"Tu as ajusté $y$ : calcule d'abord les valeurs de $z=\\ln(y)$."),('q','a et b échangés',"Tu as échangé $a$ et $b$ : c'est $a$ qui multiplie $x$."),('p/ln(10)','Touche log',"Tu as utilisé la touche log de la calculatrice : ici, il faut la touche ln.")),
       A('q',2,('(y1+y2+y3+y4+y5)/5-(2*y5+y4-y2-2*y1)/5','Ajustement de y',"Tu as ajusté $y$ : calcule d'abord les valeurs de $z=\\ln(y)$."),('p','a et b échangés',"Tu as échangé $a$ et $b$ : $b$ est le terme constant."),('q/ln(10)','Touche log',"Tu as utilisé la touche log de la calculatrice : ici, il faut la touche ln.")),
       B(e('round(%s)'%r),(e('round(pr*g+qr)'),'z au lieu de y',"Tu as calculé $z$, c'est-à-dire $\\ln(y)$ : il reste à revenir à $y$."),(e('round(exp(pr*g))'),'Terme constant oublié',"Tu as oublié le terme constant dans l'exposant."))],
      ["On ajoute une liste avec les valeurs de $z=\\ln(y)$, puis on demande la régression linéaire de $z$ en $x$.","La calculatrice donne $a\\approx{{eval:p;a2}}$ et $b\\approx{{eval:q;a2}}$.","Pour $x={{g}}$ : $z\\approx{{eval:pr*g+qr;d}}$.","Donc $y\\approx "+EXP+"^{ {{eval:pr*g+qr;d}} }\\approx{{eval:round(%s)}}$."%r],
      "Ajoute dans la calculatrice une liste avec les valeurs de $\\ln(y)$. Une fois $z$ estimé, comment revenir à $y$ ?",['%s < 999'%r,'%s > 5'%r,'abs(%s-round(%s)) < 0.45'%(r,r),'abs(p) > 0.1'])
M(G,'O24-ajustement-exponentiel',"Déterminer un ajustement exponentiel, puis prévoir","Relevé de cinq valeurs, droite des moindres carrés de ln(y), puis estimation.",CHG,'TCOMP-323',3,240,[
 expo("On a relevé le nombre $y$ de bactéries (en milliers) au bout de $x$ heures.","Bactéries $y$",{'B':'22..30','A':'25..42','g':'6..9'},"on estime le nombre de bactéries au bout de ${{g}}$ heures à $?$ milliers (arrondi à l'unité)."),
 expo("On a relevé la concentration $y$ d'un médicament dans le sang (en mg/L) au bout de $x$ heures.","Concentration $y$",{'B':'45..52','A':'-32..-15','g':'6..9'},"on estime la concentration au bout de ${{g}}$ heures à $?$ mg/L (arrondi à l'unité)."),
 expo("On a relevé le nombre $y$ d'abonnés d'une chaîne (en milliers) au bout de $x$ mois.","Abonnés $y$",{'B':'25..35','A':'15..30','g':'7..10'},"on estime le nombre d'abonnés au bout de ${{g}}$ mois à $?$ milliers (arrondi à l'unité).")])

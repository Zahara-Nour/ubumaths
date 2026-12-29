"""Étudier une fonction : 9 modèles (objectifs 15 à 18)."""
from lib import *
from lib import _ev
D='1spe-objectifs-exponentielle-etudier'
VX='Dérivation > variations et extremums'; CB='Fonction exponentielle > courbe'; P92='1SPE-292'
def ce(c,p): return '{{if:%s==0|{{eval:%s}}|{{if:%s==1||{{if:%s==-1|-|{{eval:%s}}}}}}%s}}'%(p,c,c,c,c,'{{if:%s==1|%s|%s}}'%(p,e,ex('{{eval:%s}}'%p)))
def coef(c): return '{{if:%s==1||{{if:%s==-1|-|{{eval:%s}}}}}}'%(c,c,c)
# f(x) = (k m x − m(kz+1)) e^{kx} : f'(x) = k² m (x − z) e^{kx}, f(z) = −m e^{kz}
kx='{{if:k==1||{{if:k==-1|-|{{k}}}}}}x'
FK='('+coef('k*m')+'x{{eval:-m*(k*z+1);+}})'+ex(kx)
VK={'k':'1..3;±','z':'1..4;±','m':'1..4;±'}
CK=['k*z != -1','k*z != 1']
SGA=lambda c:"{{if:%s>0|négatif, puis positif|positif, puis négatif}}"%c
FPK="$f'(x)=("+coef('k^2*m')+"x{{eval:-k^2*m*z;+}})"+ex(kx)+"$"
EZ=[('{{eval:-z}}','Signe',"Résous $f'(x)=0$ : attention au signe."),('{{eval:(k*z+1)/k}}',"Zéro de f","C'est $f(x)$ qui s'annule là : calcule d'abord $f'(x)$, puis résous $f'(x)=0$.")]
EV=[('{{eval:-m}}','Exponentielle oubliée',"N'oublie pas le facteur $"+ex('{{eval:k*z}}')+"$ dans $f({{z}})$."),(ce('m','k*z'),'Signe',"Vérifie le signe : remplace $x$ par ${{z}}$ dans $f(x)$.")]
HV="Dérive le produit, puis factorise par l'exponentielle : $f'(x)$ a le signe de l'autre facteur."
T15="Dresser un tableau de variations avec une exponentielle : cas %d"
def vk(vs,d,cond=()):
    val=res(ce('-m','k*z'),{a:str(b) for a,b in d.items()})
    return T_(FK,'{{z}}',ce('-m','k*z'),'m',EZ,EV,vs,d,(str(d['z']),val,d['m']),[FPK+", et $"+ex(kx)+">0$.","$f'(x)$ s'annule en ${{z}}$ ; il est "+SGA('m')+"."],HV,[*CK,*cond])
M(D,'O15a-tableau-affine-fois-exponentielle',T15%1,"Produit d'une expression affine et d'une exponentielle.",VX,P92,2,180,[
 vk({'k':'1|1','z':'1..4;±','m':'1..5;±'},{'k':1,'z':2,'m':1}),vk({'k':'-1|-1','z':'1..4;±','m':'1..5;±'},{'k':-1,'z':3,'m':-1}),vk({'k':'2..3;±','z':'1..3;±','m':'1..3;±'},{'k':2,'z':-1,'m':2})])
H15b="$f'(x)=0$ est une équation : isole l'exponentielle, puis écris l'autre membre comme une exponentielle."
M(D,'O15b-tableau-affine-et-exponentielle',T15%2,"Somme d'une expression affine et d'une exponentielle.",VX,P92,2,180,[
 T_('{{a}}x{{c;+}}{{eval:-a;+}}'+ex('x'),'0','{{eval:c-a}}','-a',[('1','Exposant égal à 1',"$"+ex('x')+"=1$ donne $x=0$, car $"+e+"^{0}=1$.")],[('{{c}}','Exponentielle prise pour 0',"$"+e+"^{0}=1$ : il reste ${{eval:-a}}$ à ajouter."),('0','Image par la dérivée',"C'est $f'(0)$ : calcule $f(0)$.")],{'a':'2..9;±','c':'1..9;±'},{'a':3,'c':1},('0','-2',-1),
  ["$f'(x)={{a}}{{eval:-a;+}}"+ex('x')+"={{a}}\\left(1-"+ex('x')+"\\right)$, nul quand $"+ex('x')+"=1$, soit $x=0$.","$f'(x)$ est "+SGA('-a')+"."],H15b,['a != c']),
 T_('{{a}}x{{c;+}}{{eval:-a;+}}'+ex('x{{eval:-p;+}}'),'{{p}}','{{eval:a*p+c-a}}','-a',[('{{eval:-p}}','Signe',"Résous $x{{eval:-p;+}}=0$ : attention au signe."),('0','Exposant oublié',"C'est l'exposant $x{{eval:-p;+}}$ qui doit être nul, pas $x$."),('{{eval:p+1}}','Exposant égal à 1',"$1="+e+"^{0}$ : l'exposant doit être nul, pas égal à $1$.")],[('{{eval:a*p+c}}','Exponentielle prise pour 0',"$"+e+"^{0}=1$ : il reste ${{eval:-a}}$ à ajouter.")],{'a':'2..5;±','c':'1..9;±','p':'1..4;±'},{'a':2,'c':1,'p':3},('3','5',-1),
  ["$f'(x)={{a}}\\left(1-"+ex('x{{eval:-p;+}}')+"\\right)$, nul quand $x{{eval:-p;+}}=0$, soit $x={{p}}$.","$f'(x)$ est "+SGA('-a')+"."],H15b,['p != -1','a*p+c-a != 0']),
 T_(coef('m')+ex('x')+'{{if:m>0|-|+}}'+e+'x{{c;+}}','1','{{c}}','m',[('0','Exposant nul',"$"+ex('x')+"="+e+"$ donne $x=1$, car $"+e+"="+e+"^{1}$."),(e,'Exponentielle oubliée',"$"+ex('x')+"="+e+"$ donne $x=1$, pas $x="+e+"$.")],[('0','Image par la dérivée',"C'est $f'(1)$ : calcule $f(1)$.")],{'m':'1|-1','c':'1..9;±'},{'m':1,'c':4},('1','4',1),
  ["$f'(x)={{if:m>0||-}}"+ex('x')+"{{if:m>0|-|+}}"+e+"$, nul quand $"+ex('x')+"="+e+"$, soit $x=1$.","$f'(x)$ est "+SGA('m')+"."],H15b)])
def une(expr,s,vs,d,st,cond=()):
    up=_ev(s,{a:str(b) for a,b in d.items()})>0
    t=tab('-inf, +inf',[("f'(x)",['-inf,+inf: ?'+s_(s)])],['-inf: , '+bt(s),'+inf: , '+tb(s),'-inf,+inf: ?flèche'])
    a,b=('+',UP) if up else ('-',DN); a2,b2=('-',DN) if up else ('+',UP)
    return soitT(expr,SR,C20,t,[E0,E0],vs,d,[a,b],st,"Dérive $f$ : le signe de $f'(x)$ dépend-il de $x$ ?",cond,[('sens contraire',[a2,b2],)])
CR="{{if:%s>0|strictement positif : $f$ est strictement croissante|strictement négatif : $f$ est strictement décroissante}} sur $\\mathbb{R}$."
M(D,'O15c-tableau-une-seule-fleche',T15%3,"Une exponentielle multipliée par un nombre, plus un nombre.",VX,P92,1,60,[
 une('{{c}}'+ex('{{k}}x')+'{{d;+}}','c*k',{'c':'2..9;±','k':'2..5;±','d':'1..9;±'},{'c':-3,'k':-2,'d':1},["$f'(x)={{eval:c*k}}"+ex('{{k}}x')+"$ et $"+ex('{{k}}x')+">0$.","$f'(x)$ est "+CR%'c*k']),
 une('{{d}}{{c;+}}'+ex('{{b}}-x'),'-c',{'c':'2..9;±','b':'1..9','d':'1..9;±'},{'c':2,'b':3,'d':5},["$f'(x)={{eval:-c}}"+ex('{{b}}-x')+"$ et $"+ex('{{b}}-x')+">0$.","$f'(x)$ est "+CR%'-c'])])
# O16
T16="Trouver un extremum avec une exponentielle : cas %d"
def exk(vs,d): return V(soit(FK)+"\n\n$f$ admet un extremum sur $\\mathbb{R}$. C'est :\n\n"+choix(['un maximum','un minimum'],fixe=True)+"\n\nIl est atteint en $x=?$ et il vaut $?$ (valeur exacte).",vs,
  [B('{{if:m>0|1|0}}',('{{if:m>0|0|1}}','Nature',"Regarde le signe de $f'(x)$ avant et après : positif puis négatif, c'est un maximum ; négatif puis positif, un minimum.")),B('{{z}}',*EZ),B(ce('-m','k*z'),*EV)],
  [FPK+", et $"+ex(kx)+">0$.","$f'(x)$ est "+SGA('m')+", nul en ${{z}}$ : c'est un {{if:m>0|minimum|maximum}}.","$f({{z}})="+ce('-m','k*z')+"$."],HV,d,CK)
M(D,'O16a-extremum-sur-R',T16%1,"Sur ℝ : nature, abscisse, valeur exacte.",VX,P92,2,150,[
 exk({'k':'1|-1','z':'1..4;±','m':'1..5;±'},{'k':1,'z':2,'m':-3}),exk({'k':'2..3;±','z':'1..3;±','m':'1..3;±'},{'k':-2,'z':1,'m':2})])
H16b="Dresse le tableau de variations de $f$ sur l'intervalle, puis compare les images aux bornes."
VB="Compare aussi les images aux deux bornes de l'intervalle."
M(D,'O16b-extremums-sur-un-intervalle-ferme',T16%2,"Sur un intervalle fermé : minimum et maximum.",VX,P92,3,180,[
 V(soit('('+coef('m')+'x{{eval:-m*(z+1);+}})'+ex('x'),'sur $[{{p}}\\,;{{q}}]$')+"\n\nSur cet intervalle, le minimum de $f$ est $?$ et son maximum est $?$ (valeurs exactes).",{'m':'1..4','z':'1..3','l':'1..2','p':'eval:z-l','n':'2..3','q':'eval:z+n'},
  [B(ce('-m','z'),(ce('m*(p-z-1)','p'),"Image d'une borne","C'est $f({{p}})$ : $f$ décroît encore après ${{p}}$."),('{{z}}','Abscisse',"C'est l'abscisse du minimum : calcule son image.")),B(ce('m*(n-1)','q'),(ce('m*(p-z-1)','p'),'Mauvaise borne',VB),('{{q}}','Abscisse',"C'est l'abscisse du maximum : calcule son image."))],
  ["$f'(x)=("+coef('m')+"x{{eval:-m*z;+}})"+ex('x')+"$ : $f$ est décroissante sur $[{{p}}\\,;{{z}}]$, puis croissante sur $[{{z}}\\,;{{q}}]$.","Le minimum est $f({{z}})="+ce('-m','z')+"$.","$f({{p}})="+ce('m*(p-z-1)','p')+"$ est négatif et $f({{q}})="+ce('m*(n-1)','q')+"$ est positif : c'est le maximum."],H16b,{'m':2,'z':2,'l':1,'n':2}),
 V(soit('('+coef('m')+'x{{eval:m*(1-z);+}})'+ex('-x'),'sur $[{{p}}\\,;{{q}}]$')+"\n\nSur cet intervalle, le minimum de $f$ est $?$ et son maximum est $?$ (valeurs exactes).",{'m':'1..4','z':'2..4','l':'2..3','p':'eval:z-l','n':'1..3','q':'eval:z+n'},
  [B(ce('m*(1-l)','-p'),(ce('m*(n+1)','-q'),'Mauvaise borne',VB),('{{p}}','Abscisse',"C'est l'abscisse du minimum : calcule son image.")),B(ce('m','-z'),(ce('m*(n+1)','-q'),"Image d'une borne","C'est $f({{q}})$ : $f$ décroît déjà avant ${{q}}$."),('{{z}}','Abscisse',"C'est l'abscisse du maximum : calcule son image."))],
  ["$f'(x)=({{eval:m*z}}-"+coef('m')+"x)"+ex('-x')+"$ : $f$ est croissante sur $[{{p}}\\,;{{z}}]$, puis décroissante sur $[{{z}}\\,;{{q}}]$.","Le maximum est $f({{z}})="+ce('m','-z')+"$.","$f({{p}})="+ce('m*(1-l)','-p')+"$ est négatif et $f({{q}})="+ce('m*(n+1)','-q')+"$ est positif : le minimum est $f({{p}})$."],H16b,{'m':3,'z':2,'l':2,'n':1},['z != 1','p != -1','p != 1'])])
# O17
T17="Reconnaître une courbe avec une exponentielle : cas %d"
DESC="Courbe %s, située %s de l'axe des abscisses, qui passe par le point (0 ; %s)."
def cb3(f,d,ind='',t='petite'): return cb(f,d,ind,t,x='-3 ; 3',y='-3 ; 5')
def quatre(l): return '````choix\n'+'\n'.join('- '+cb3(a,b,'  ') for a,b in l)+'\n````'
kt='{{if:k==1||{{k}}}}t'
def trois_(sg_):
    m='' if sg_>0 else '-'; o='-' if sg_>0 else ''; a,b=('croissante','décroissante') if sg_>0 else ('décroissante','croissante')
    return V("La courbe de la fonction $f$ définie sur $\\mathbb{R}$ par $f(t)="+ex(m+kt)+"$ est :\n\n"+quatre([('exp(%s{{k}}*x)'%m,DESC%(a,'au-dessus','1')),('exp(%s{{k}}*x)'%o,DESC%(b,'au-dessus','1')),('-exp(%s{{k}}*x)'%m,DESC%(b,'au-dessous','-1')),('exp(%s{{k}}*x)+1'%m,DESC%(a,'au-dessus','2'))]),{'k':'1|2'},
     [B('0',('1',"Signe de l'exposant","Le nombre devant $t$ est %s : la courbe est %s."%(('positif' if sg_>0 else 'négatif'),a)),('2','Sous l\'axe',"Une exponentielle est toujours positive : la courbe est au-dessus de l'axe des abscisses."),('3','Image de 0',"$f(0)="+e+"^{0}=1$ : la courbe passe par le point $(0\\,;1)$."))],
     ["$f(0)="+e+"^{0}=1$ : la courbe passe par le point $(0\\,;1)$.","Le nombre devant $t$ est %s : la fonction est strictement %s."%(('positif' if sg_>0 else 'négatif'),a)],"Où passe la courbe pour $t=0$ ? Monte-t-elle ou descend-elle ?",{'k':2 if sg_>0 else 1})
M(D,'O17a-courbe-de-exp-kt',T17%1,"De l'expression à la courbe, quatre courbes au choix.",CB,'1SPE-296',1,45,[trois_(1),trois_(-1)])
def deuxc(sg_):
    m='' if sg_>0 else '-'; mot='croissantes' if sg_>0 else 'décroissantes'; t0='1' if sg_>0 else '-1'
    return V("Les courbes $\\mathcal{C}_1$ (en bleu) et $\\mathcal{C}_2$ (en rouge) représentent les fonctions $t\\mapsto"+ex(m+'k_1t')+"$ et $t\\mapsto"+ex(m+'k_2t')+"$, avec $k_1>0$ et $k_2>0$.\n\n```courbe\nx: -3 ; 3\ny: -1 ; 5\ngrille: 1 ; 1\nf(x) = exp("+m+"{{if:p==0|{{h}}|{{g}}}}*x)   bleu   nom=C_1\ng(x) = exp("+m+"{{if:p==0|{{g}}|{{h}}}}*x)   rouge   nom=C_2\ntaille: moyenne\ndescription: Deux courbes "+mot+" qui passent par le point (0 ; 1), l'une plus pentue que l'autre.\n```\n\nOn a :\n\n"+choix(['$k_1>k_2$','$k_1<k_2$','on ne peut pas savoir'],fixe=True),{'p':'0|1','g':'0.5|0.6','h':'1.2|1.5|2'},
     [B('{{p}}',('{{eval:1-p}}','Ordre inversé',("Compare les deux courbes à droite de l'axe des ordonnées : la plus haute a le plus grand exposant." if sg_>0 else "Compare les deux courbes à droite de l'axe des ordonnées : la plus basse a l'exposant le plus petit, donc le plus grand $k$.")),('2','Pas de conclusion',"Pour $t=1$, compare les deux ordonnées : l'exponentielle est strictement croissante."))],
     ["Pour $t=1$, les ordonnées sont $"+ex(m+'k_1')+"$ et $"+ex(m+'k_2')+"$. La courbe {{if:p==0|bleue|rouge}} est la plus "+('haute' if sg_>0 else 'basse')+"."]+(["L'exponentielle est strictement croissante, donc $k_{{if:p==0|1|2}}$ est le plus grand."] if sg_>0 else ["L'exponentielle est strictement croissante : $-k_{{if:p==0|1|2}}$ est le plus petit, donc $k_{{if:p==0|1|2}}$ est le plus grand."]),
     "Compare les ordonnées des deux courbes pour $t=1$.",{'p':0 if sg_>0 else 1,'g':'0.5','h':'2'})
M(D,'O17b-comparer-deux-courbes',T17%2,"Deux courbes de même sens : laquelle a le plus grand k ?",CB,'1SPE-407',2,45,[deuxc(1),deuxc(-1)])
def lire_(expr,desc,opts,errs,vs,st,d): return V("Voici la courbe d'une fonction $f$.\n\n"+cb(expr,desc,t='moyenne',x='-4 ; 4',y='-5 ; 6')+"\n\nL'expression de $f(x)$ est :\n\n"+choix(['$'+o+'$' for o in opts]),vs,[B('0',*errs)],st,"Lis l'ordonnée du point d'abscisse $0$, puis regarde de quelle droite horizontale la courbe s'approche.",d)
XO=ex('x')
M(D,'O17c-de-la-courbe-a-l-expression',T17%3,"De la courbe à l'expression, quatre expressions au choix.",CB,'1SPE-296',2,60,[
 lire_('-exp(x)',"Courbe décroissante, au-dessous de l'axe des abscisses, qui passe par le point (0 ; -1).",['-'+XO,ex('-x'),'-'+ex('-x'),XO+'-2'],[('1','Moins dans l\'exposant',"$"+ex('-x')+"$ est toujours positif : ici, la courbe est au-dessous de l'axe des abscisses."),('2','Sens de variation',"$-"+ex('-x')+"$ est croissante : ici, la courbe descend."),('3','Sens de variation',"$"+XO+"-2$ est croissante : ici, la courbe descend.")],{'z':'1'},["La courbe est au-dessous de l'axe des abscisses et passe par $(0\\,;-1)$.","Elle descend, alors que celle de l'exponentielle monte : $f(x)=-"+XO+"$."],{'z':1}),
 lire_('exp(x){{b;+}}',"Courbe croissante qui passe par le point (0 ; {{eval:b+1}}) et s'approche de la droite d'équation y = {{b}}.",[XO+'{{b;+}}',XO+'{{eval:-b;+}}',ex('x{{b;+}}'),ex('-x')+'{{b;+}}'],[('1','Signe',"Pour $x=0$, $"+XO+"{{eval:-b;+}}$ vaut ${{eval:1-b}}$ : ce n'est pas l'ordonnée lue."),('2','Nombre dans l\'exposant',"${{b}}$ est ajouté à l'exponentielle : la courbe se déplace verticalement, et elle s'approche de la droite d'équation $y={{b}}$."),('3','Sens de variation',"$"+ex('-x')+"{{b;+}}$ est décroissante : ici, la courbe monte.")],{'b':'2|3|-2|-3'},["La courbe passe par $(0\\,;{{eval:b+1}})$ et ${{eval:b+1}}="+e+"^{0}{{b;+}}$.","Elle s'approche de la droite d'équation $y={{b}}$ à gauche : $f(x)="+XO+"{{b;+}}$."],{'b':-2}),
 lire_('exp(x{{eval:-c;+}})',"Courbe croissante, au-dessus de l'axe des abscisses, qui passe par le point ({{c}} ; 1).",[ex('x{{eval:-c;+}}'),ex('x{{c;+}}'),XO+'{{eval:-c;+}}',ex('-x{{c;+}}')],[('1','Sens du décalage',"L'exposant est nul pour $x={{c}}$ : la courbe passe par $({{c}}\\,;1)$."),('2','Décalage vertical',"La courbe s'approche de l'axe des abscisses : rien n'est ajouté à l'exponentielle."),('3','Sens de variation',"$"+ex('-x{{c;+}}')+"$ est décroissante : ici, la courbe monte.")],{'c':'2|3|-1|-2'},["La courbe passe par $({{c}}\\,;1)$ : l'exposant est nul pour $x={{c}}$.","Elle s'approche de l'axe des abscisses à gauche : $f(x)="+ex('x{{eval:-c;+}}')+"$."],{'c':2})])
# O18
H18="Pose $g(x)$ égal au membre de gauche moins le membre de droite, puis dérive $g$ : où $g'(x)$ s'annule-t-elle ?"
def IN(l,r,z,mi,ez,em,vs,st,d,cond=()): return V("On veut démontrer que, pour tout réel $x$, $"+l+"\\geqslant "+r+"$.\n\nPour cela, on étudie la différence $g(x)$ entre le membre de gauche et le membre de droite. Sur $\\mathbb{R}$, $g$ atteint son minimum en $x=?$ et ce minimum est égal à $?$.",vs,[B(z,*ez),B(mi,*em)],st+["Ce minimum est positif : $g(x)\\geqslant0$ pour tout réel $x$, ce qui démontre l'inégalité."],H18,d,cond)
MG=lambda v:(v,'Membre de gauche',"C'est la valeur du membre de gauche : calcule la différence des deux membres.")
M(D,'O18a-etablir-une-inegalite',"Établir une inégalité avec une exponentielle","Minimum de la différence des deux membres.",VX,P92,3,180,[
 IN(ex('x{{eval:-a;+}}'),'x{{b;+}}','{{a}}','{{u}}',[('{{eval:-a}}','Signe',"L'exposant $x{{eval:-a;+}}$ est nul pour $x={{a}}$."),('{{eval:a+1}}','Exposant égal à 1',"$g'(x)=0$ donne $"+ex('x{{eval:-a;+}}')+"=1$ : l'exposant est nul.")],[MG('1'),('{{eval:1-a+b}}','Parenthèses oubliées',"On soustrait tout le membre de droite : ${{b}}$ change de signe aussi.")],{'a':'1..5;±','u':'0..4','b':'eval:1-a-u'},
  ["$g(x)="+ex('x{{eval:-a;+}}')+"-x{{eval:-b;+}}$, donc $g'(x)="+ex('x{{eval:-a;+}}')+"-1$.","$g'(x)$ est négatif avant ${{a}}$, positif après : le minimum est $g({{a}})=1{{eval:-a;+}}{{eval:-b;+}}={{u}}$."],{'a':2,'u':3},['b != 0','u != 1','a != -1']),
 IN(ex('{{k}}x'),'{{k}}x{{b;+}}','0','{{eval:1-b}}',[('1','Exposant égal à 1',"$g'(x)=0$ donne $"+ex('{{k}}x')+"=1$ : l'exposant est nul, donc $x=0$."),('{{eval:1/k}}','Exposant égal à 1',"$1="+e+"^{0}$ : l'exposant ${{k}}x$ est nul, pas égal à $1$.")],[MG('1'),('{{eval:1+b}}','Parenthèses oubliées',"On soustrait tout le membre de droite : ${{b}}$ change de signe aussi.")],{'k':'2..5;±','b':'-6..-1'},
  ["$g(x)="+ex('{{k}}x')+"{{eval:-k;+}}x{{eval:-b;+}}$, donc $g'(x)={{k}}"+ex('{{k}}x')+"{{eval:-k;+}}={{k}}\\left("+ex('{{k}}x')+"-1\\right)$.","$g'(x)$ est négatif avant $0$, positif après : le minimum est $g(0)=1{{eval:-b;+}}={{eval:1-b}}$."],{'k':2,'b':-3}),
 IN(ex('x'),e+'x{{eval:-b;+}}','1','{{b}}',[('0','Exposant nul',"$g'(x)=0$ donne $"+ex('x')+"="+e+"$, donc $x=1$."),(e,'Exponentielle oubliée',"$"+ex('x')+"="+e+"$ donne $x=1$, pas $x="+e+"$.")],[MG(e),('{{eval:-b}}','Parenthèses oubliées',"On soustrait tout le membre de droite : $-{{b}}$ change de signe aussi.")],{'b':'1..9'},
  ["$g(x)="+ex('x')+"-"+e+"x+{{b}}$, donc $g'(x)="+ex('x')+"-"+e+"$, nul pour $x=1$.","$g'(x)$ est négatif avant $1$, positif après : le minimum est $g(1)="+e+"-"+e+"+{{b}}={{b}}$."],{'b':4})])

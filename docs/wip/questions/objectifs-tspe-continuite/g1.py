from lib import *
# Groupe 1 : reconnaître une fonction continue (objectifs 1 à 4, 10 modèles)
D='tspe-objectifs-continuite-reconnaitre'
N=' > continuité en un point'
def courbe(lignes,desc,x,y): return '```courbe\nx: %s\ny: %s\ngrille: 1 ; 1\n%s\ntaille: moyenne\ndescription: %s\n```'%(x,y,'\n'.join(lignes),desc)
FEN='{{eval:c-5}} ; {{eval:c+5}}'
def fen(h): return '{{eval:b-%d}} ; {{eval:b+%d}}'%(h,h)
DOM='$\\left[{{eval:c-4}}\\,;{{eval:c+4}}\\right]$'
PC="Un point plein appartient à la courbe, un point creux n'y appartient pas."
VOICI="Voici la courbe d'une fonction $f$ définie sur "+DOM+". "
SAUF="$f$ est continue sur "+DOM+", sauf en $x=?$."
HC="Suis la courbe avec le doigt : où faut-il le lever pour continuer ?"
MO="C'est une ordonnée : le nombre cherché se lit sur l'axe des abscisses."
# O1a : un saut et une pointe. c = abscisse de la pointe, s = abscisse du saut
def o1a(lignes,s,phr,draw):
    return V(VOICI+PC+"\n\n"+courbe(lignes,"Courbe en deux morceaux, avec une pointe et un saut.",FEN,fen(5))+"\n\n"+SAUF,
      {'c':'-2..2','b':'-1..1','w':'1|-1','s':'eval:%s'%s,'z':'eval:b-w'},
      [B('{{s}}',('{{c}}','Pointe',"La courbe a une pointe en ${{c}}$, mais on la trace sans lever le crayon : $f$ y est continue."),('{{z}}','Ordonnée',MO))],
      ["En $x={{s}}$, la courbe fait un saut : il faut lever le crayon, donc $f$ n'est pas continue en ${{s}}$.",phr],HC,draw,["z != s","z != c"])
PT="En $x={{c}}$, la courbe a une pointe, mais elle se trace sans lever le crayon : $f$ y est continue."
M(D,'O1a-saut-et-pointe',"Repérer où une fonction n'est pas continue : cas 1","Un saut et une pointe sur la même courbe.",N,'TSPE-425',1,45,[
 o1a(['f(x) = {{b}}+({{w}})*abs(x-({{c}})) sur [{{eval:c-4}} ; {{eval:c+2}}[   bleu','g(x) = {{eval:b-w}}+({{w}})*(x-({{eval:c+2}}))/2 sur [{{eval:c+2}} ; {{eval:c+4}}]   bleu'],'c+2',PT,{'c':-2,'b':0,'w':1}),
 o1a(['f(x) = {{eval:b-w}}+({{w}})*(x-({{eval:c-2}}))/2 sur [{{eval:c-4}} ; {{eval:c-2}}]   bleu','g(x) = {{b}}+({{w}})*abs(x-({{c}})) sur ]{{eval:c-2}} ; {{eval:c+4}}]   bleu'],'c-2',PT,{'c':1,'b':1,'w':1})])
# O1b : un point isolé. c = abscisse de l'extremum, s = abscisse du trou, h = ordonnée du trou, z = ordonnée de A
def o1b(expr,h,desc,phr):
    return V(VOICI+"Un point creux n'appartient pas à la courbe ; le point $A$ lui appartient.\n\n"+courbe(['f(x) = %s sur [{{eval:c-4}} ; {{s}}[   bleu'%expr,'g(x) = %s sur ]{{s}} ; {{eval:c+4}}]   bleu'%expr,'points: A({{s}} ; {{z}})'],desc,FEN,fen(5))+"\n\n"+SAUF,
      {'c':'-2..2','b':'-1..1','w':'1|-1','m':'1|-1','j':'1|-1','s':'eval:c+2*m','h':'eval:'+h,'z':'eval:h+2*w*j'},
      [B('{{s}}',('{{c}}','Extremum',"En ${{c}}$, la courbe se trace sans lever le crayon : $f$ y est continue."),('{{z}}','Ordonnée de A',MO))],
      ["En $x={{s}}$, les deux morceaux se rejoignent au point creux, d'ordonnée ${{h}}$ : les limites à gauche et à droite sont égales à ${{h}}$.",
       "Mais le point de la courbe est $A$ : $f({{s}})={{z}}$. La limite n'est pas égale à $f({{s}})$, donc $f$ n'est pas continue en ${{s}}$.",phr],
      "Pour que $f$ soit continue en un nombre, la courbe doit passer par le point de même abscisse, sans trou.",{'c':-1,'b':0,'w':1,'m':1,'j':1},["z != s","z != c"])
M(D,'O1b-point-isole',"Repérer où une fonction n'est pas continue : cas 2","Les deux côtés se rejoignent, mais la valeur est ailleurs.",N,'TSPE-425',2,45,[
 o1b('{{b}}+({{w}})*(x-({{c}}))^2/4','b+w',"Courbe arrondie avec un point creux ; le point A, plein, a la même abscisse que le point creux.","En ${{c}}$, la courbe a un sommet arrondi : $f$ y est continue."),
 o1b('{{b}}+({{w}})*abs(x-({{c}}))','b+2*w',"Courbe en pointe avec un point creux ; le point A, plein, a la même abscisse que le point creux.",PT)])
# O2
def cas(*l): return '$$f(x)=\\begin{cases}'+'\\\\'.join('%s & \\text{si } %s'%x for x in l)+'\\end{cases}$$'
def sur(c): return 'Soit $f$ la fonction définie sur $\\mathbb{R}$ par\n\n'+c
def deux(a='{{a}}'): return "À gauche de $%s$ (pour $x<%s$) : $\\displaystyle\\lim_{x\\to %s}f(x)=?$\n\nÀ droite de $%s$ (pour $x>%s$) : $\\displaystyle\\lim_{x\\to %s}f(x)=?$"%(a,a,a,a,a,a)
def C3(a='{{a}}'): return choix(["$f$ est continue en $%s$"%a,"$f$ n'est pas continue en $%s$ : ses limites à gauche et à droite sont différentes"%a,"$f$ n'est pas continue en $%s$ : ses limites à gauche et à droite sont égales, mais différentes de $f(%s)$"%(a,a)],fixe=True)
# messages d'une case à trois choix ; j = bonne réponse, g/d = limites, v = f(a)
def m3(v='{{v}}',a='{{a}}',g='{{g}}',d='{{d}}'):
    return [('{{if:j==0|1|0}}','Mauvaise conclusion',"À gauche, la limite est $%s$ ; à droite, elle est $%s$ ; et $f(%s)=%s$. Compare ces trois nombres."%(g,d,a,v)),
            ('{{if:j==2|1|2}}','Mauvaise raison',"Compare d'abord les deux limites, $%s$ et $%s$, puis $f(%s)=%s$."%(g,d,a,v))]
CC="{{if:j==0|Les deux limites sont égales à $f(%s)$ : $f$ est continue en $%s$.|{{if:j==1|Les deux limites sont différentes : $f$ n'est pas continue en $%s$.|Les deux limites sont égales, mais différentes de $f(%s)$ : $f$ n'est pas continue en $%s$.}}}}"
def cc(a='{{a}}'): return CC%((a,)*5)
H2="Trois nombres à comparer : la limite à gauche, la limite à droite et l'image."
Rz="Remplace $x$ par ${{a}}$, pas par $0$."
# expressions : (énoncé, variables, conditions, tirage, étapes)
carre=dict(vs={'a':'1..2;±','p':'2..3;±','q':'1..4;±'},g='a^2+q')
M(D,'O2a-continuite-pas-a-pas',"Étudier la continuité en un nombre, pas à pas","Les deux limites, l'image, puis la conclusion.",N,'TSPE-425',2,90,[
 V(sur(cas(('x^2{{q;+}}','x<{{a}}'),('{{p}}x{{r;+}}','x\\geqslant {{a}}')))+"\n\n"+deux()+"\n\n$f({{a}})=?$\n\nConclusion :\n\n"+C3(),
   {'a':'1..2;±','p':'2..3;±','q':'1..4;±','j':'0|1','k':'1..3;±','g':'eval:a^2+q','d':'eval:g+j*k','r':'eval:d-p*a','v':'eval:d'},
   [B('{{g}}',('{{d}}','Autre expression',"Pour $x<{{a}}$, c'est la première expression qui sert."),('{{q}}','x remplacé par 0',Rz)),
    B('{{d}}',('{{g}}','Autre expression',"Pour $x>{{a}}$, c'est la deuxième expression qui sert."),('{{r}}','x remplacé par 0',Rz)),
    B('{{v}}',('{{g}}','Mauvaise ligne',"Cherche la ligne qui contient $x={{a}}$ : son inégalité est large.")),
    B('{{j}}',*m3())],
   ["À gauche de ${{a}}$, $f(x)=x^2{{q;+}}$ : la limite est ${{a;()}}^2{{q;+}}={{g}}$.","À droite de ${{a}}$, $f(x)={{p}}x{{r;+}}$ : la limite est ${{p}}\\times {{a;()}}{{r;+}}={{d}}$.","$x={{a}}$ est dans la deuxième ligne : $f({{a}})={{d}}$.",cc()],
   "De chaque côté, choisis l'expression valable, puis remplace $x$ par ${{a}}$.",{'a':-1,'p':2,'q':3,'j':1,'k':2},["r != 0","q != d","r != g"]),
 V(sur(cas(('\\mathrm{e}^x{{q;+}}','x\\leqslant 0'),('{{p}}x{{d;+}}','x>0')))+"\n\n"+deux('0')+"\n\n$f(0)=?$\n\nConclusion :\n\n"+C3('0'),
   {'p':'2..4;±','q':'1..4;±','j':'0|1','k':'1..3;±','g':'eval:1+q','d':'eval:g+j*k','v':'eval:g'},
   [B('{{g}}',('{{q}}','Exponentielle de 0',"$\\mathrm{e}^0=1$, pas $0$."),('{{d}}','Autre expression',"Pour $x<0$, c'est la première expression qui sert.")),
    B('{{d}}',('{{g}}','Autre expression',"Pour $x>0$, c'est la deuxième expression qui sert."),('{{eval:p+d}}','x remplacé par 1',"Remplace $x$ par $0$, pas par $1$.")),
    B('{{v}}',('{{d}}','Mauvaise ligne',"Cherche la ligne qui contient $x=0$ : son inégalité est large.")),
    B('{{j}}',*m3(a='0'))],
   ["À gauche de $0$, $f(x)=\\mathrm{e}^x{{q;+}}$ : la limite est $\\mathrm{e}^0{{q;+}}={{g}}$.","À droite de $0$, $f(x)={{p}}x{{d;+}}$ : la limite est ${{d}}$.","$x=0$ est dans la première ligne : $f(0)={{g}}$.",cc('0')],
   "De chaque côté, choisis l'expression valable, puis remplace $x$ par $0$.",{'p':3,'q':2,'j':1,'k':2},["g != 0","d != 0","q != d","p+d != g"]),
 V(sur(cas(('x^2{{p;+}}x','x\\neq {{a}}'),('{{v}}','x={{a}}')))+"\n\n"+deux()+"\n\n$f({{a}})=?$\n\nConclusion :\n\n"+C3(),
   {'a':'1..3;±','p':'2..4;±','j':'0|2','k':'1..3;±','g':'eval:a^2+p*a','d':'eval:g','v':'eval:g+j*k/2'},
   [B('{{g}}',('{{v}}',"Image au lieu de la limite","C'est $f({{a}})$ : pour la limite, sers-toi de l'expression valable quand $x$ est différent de ${{a}}$.")),
    B('{{d}}',('{{v}}',"Image au lieu de la limite","C'est $f({{a}})$ : pour la limite, sers-toi de l'expression valable quand $x$ est différent de ${{a}}$.")),
    B('{{v}}',('{{g}}',"Limite au lieu de l'image","L'image de ${{a}}$ est donnée par la deuxième ligne.")),
    B('{{j}}',*m3())],
   ["Des deux côtés de ${{a}}$, $f(x)=x^2{{p;+}}x$ : les deux limites sont ${{a;()}}^2{{p;+}}\\times {{a;()}}={{g}}$.","La deuxième ligne donne $f({{a}})={{v}}$.",cc()],
   "Pour les limites, $x$ se rapproche de ${{a}}$ sans l'atteindre ; pour l'image, lis la ligne où $x={{a}}$.",{'a':2,'p':-3,'j':2,'k':2},["a+p != 0"])])
QC="\n\nQue peut-on dire de $f$ ?\n\n"
M(D,'O2b-deux-expressions',"Dire si une fonction par morceaux est continue : cas 1","Une expression de chaque côté.",N,'TSPE-425',2,60,[
 V(sur(cas(('{{p}}x{{q;+}}','x\\leqslant {{a}}'),('x^2{{r;+}}','x>{{a}}')))+QC+C3(),
   {'a':'1..3;±','p':'2..4;±','q':'1..5;±','j':'0|1','k':'1..2;±','g':'eval:p*a+q','d':'eval:g+j*k','r':'eval:d-a^2','v':'eval:g'},
   [B('{{j}}',*m3())],["À gauche de ${{a}}$, la limite est ${{p}}\\times {{a;()}}{{q;+}}={{g}}$, et c'est aussi $f({{a}})$.","À droite de ${{a}}$, la limite est ${{a;()}}^2{{r;+}}={{d}}$.",cc()],H2,{'a':2,'p':3,'q':-1,'j':1,'k':1},["r != 0"]),
 V(sur(cas(('x^2{{p;+}}x','x<{{a}}'),('{{m}}x{{r;+}}','x\\geqslant {{a}}')))+QC+C3(),
   {'a':'1..3;±','p':'2..4;±','m':'2..4;±','j':'0|1','k':'1..2;±','g':'eval:a^2+p*a','d':'eval:g+j*k','r':'eval:d-m*a','v':'eval:d'},
   [B('{{j}}',*m3())],["À gauche de ${{a}}$, la limite est ${{a;()}}^2{{p;+}}\\times {{a;()}}={{g}}$.","À droite de ${{a}}$, la limite est ${{m}}\\times {{a;()}}{{r;+}}={{d}}$, et c'est aussi $f({{a}})$.",cc()],H2,{'a':-1,'p':3,'m':3,'j':0,'k':1},["r != 0"]),
 V(sur(cas(('{{p}}\\mathrm{e}^x{{q;+}}','x<0'),('x^2{{d;+}}','x\\geqslant 0')))+QC+C3('0'),
   {'p':'2..5;±','q':'1..5;±','j':'0|1','k':'1|-1','g':'eval:p+q','d':'eval:g-j*p','v':'eval:d'},
   [B('{{j}}',*m3(a='0'))],["À gauche de $0$, la limite est ${{p}}\\times\\mathrm{e}^0{{q;+}}={{g}}$, car $\\mathrm{e}^0=1$.","À droite de $0$, la limite est $0^2{{d;+}}={{d}}$, et c'est aussi $f(0)$.",cc('0')],H2,{'p':2,'q':3,'j':1,'k':1},["d != 0"])])
M(D,'O2c-image-donnee-a-part',"Dire si une fonction par morceaux est continue : cas 2","L'image au nombre étudié est donnée à part.",N,'TSPE-425',2,60,[
 V(sur(cas(('{{p}}x{{q;+}}','x\\neq {{a}}'),('{{v}}','x={{a}}')))+QC+C3(),
   {'a':'1..4;±','p':'2..5;±','q':'1..6;±','j':'0|2','k':'1..2;±','g':'eval:p*a+q','d':'eval:g','v':'eval:g+j*k/2'},
   [B('{{j}}',*m3())],["Des deux côtés de ${{a}}$, $f(x)={{p}}x{{q;+}}$ : les deux limites sont ${{p}}\\times {{a;()}}{{q;+}}={{g}}$.","La deuxième ligne donne $f({{a}})={{v}}$.",cc()],H2,{'a':2,'p':3,'q':-1,'j':2,'k':1}),
 V(sur(cas(('x^2{{q;+}}','x<{{a}}'),('{{v}}','x={{a}}'),('{{p}}x{{r;+}}','x>{{a}}')))+QC+C3(),
   {'a':'1..3;±','p':'2..4;±','q':'1..5;±','j':'0|1|2','k':'1..2;±','t':'0|1','g':'eval:a^2+q','d':'eval:g+j*(2-j)*k','v':'eval:g+j*(2-j)*k*t+j*(j-1)*k/2','r':'eval:d-p*a'},
   [B('{{j}}',*m3())],["À gauche de ${{a}}$, la limite est ${{a;()}}^2{{q;+}}={{g}}$.","À droite de ${{a}}$, la limite est ${{p}}\\times {{a;()}}{{r;+}}={{d}}$.","La deuxième ligne donne $f({{a}})={{v}}$.",cc()],H2,{'a':2,'p':3,'q':1,'j':1,'k':1,'t':0},["r != 0"])])
# O3
H3="Écris que les deux expressions donnent la même valeur en ${{a}}$, puis résous l'équation d'inconnue $m$."
H30=H3.replace('${{a}}$','$0$')
def par(c,a='{{a}}'): return "Soit $m$ un nombre réel et $f$ la fonction définie sur $\\mathbb{R}$ par\n\n"+c+"\n\n$f$ est continue en $%s$ pour $m=?$."%a
SG="Vérifie le signe quand tu isoles $m$."
M(D,'O3a-constante',"Trouver le nombre qui rend une fonction continue : cas 1","Une constante à trouver.",N,'TSPE-425',2,75,[
 V(par(cas(('x^2{{p;+}}x','x\\leqslant {{a}}'),('{{q}}x+m','x>{{a}}'))),{'a':'1..3;±','p':'2..4;±','q':'2..4;±','s':'eval:a^2+p*a-q*a'},
   [B('{{s}}',('{{eval:a^2+p*a}}','Terme en x oublié',"En ${{a}}$, la deuxième expression ne vaut pas seulement $m$ : compte aussi ${{q}}x$."),('{{eval:a^2+p*a+q*a}}','Signe',SG),('{{eval:p*a-q*a}}','Carré oublié',"Compte aussi le terme $x^2$ de la première expression."))],
   ["En ${{a}}$, la première expression vaut ${{a;()}}^2{{p;+}}\\times {{a;()}}={{eval:a^2+p*a}}$.","La deuxième tend vers ${{q}}\\times {{a;()}}+m={{eval:q*a}}+m$.","On veut ${{eval:q*a}}+m={{eval:a^2+p*a}}$, donc $m={{s}}$."],H3,{'a':2,'p':3,'q':-3},["p != q","q+a != 0","a+p != 0","a+2*q != 0"]),
 V(par(cas(('{{p}}x+m','x<{{a}}'),('x^2{{q;+}}','x\\geqslant {{a}}'))),{'a':'1..3;±','p':'2..4;±','q':'1..6;±','s':'eval:a^2+q-p*a'},
   [B('{{s}}',('{{eval:a^2+q}}','Terme en x oublié',"En ${{a}}$, la première expression ne vaut pas seulement $m$ : compte aussi ${{p}}x$."),('{{eval:a^2+q+p*a}}','Signe',SG),('{{eval:q-p*a}}','Carré oublié',"Compte aussi le terme $x^2$ de la deuxième expression."))],
   ["$f({{a}})={{a;()}}^2{{q;+}}={{eval:a^2+q}}$.","À gauche de ${{a}}$, la limite est ${{p}}\\times {{a;()}}+m={{eval:p*a}}+m$.","On veut ${{eval:p*a}}+m={{eval:a^2+q}}$, donc $m={{s}}$."],H3,{'a':2,'p':3,'q':-1},["p+a != 0","a+2*p != 0"])])
M(D,'O3b-coefficient',"Trouver le nombre qui rend une fonction continue : cas 2","Un coefficient à trouver.",N,'TSPE-425',2,90,[
 V(par(cas(('mx{{q;+}}','x<{{a}}'),('x^2{{r;+}}','x\\geqslant {{a}}'))),{'a':'2..3;±','s':'1..5;±','q':'1..5;±','r':'eval:s*a+q-a^2'},
   [B('{{s}}',('{{eval:s*a}}','Division oubliée',"C'est le produit de $m$ par ${{a}}$ : il reste à diviser."),('{{eval:s*a+q}}','Image au lieu de m',"C'est $f({{a}})$ : écris que la limite à gauche lui est égale."),('{{eval:s*a+2*q}}','Signe et division oubliés',"Enlève ${{q}}$ des deux côtés, puis divise."))],
   ["$f({{a}})={{a;()}}^2{{r;+}}={{eval:s*a+q}}$, et à gauche de ${{a}}$ la limite est ${{a}}m{{q;+}}$.","On veut ${{a}}m{{q;+}}={{eval:s*a+q}}$, soit ${{a}}m={{eval:s*a}}$, donc $m={{s}}$."],H3,{'a':2,'s':3,'q':-1},["r != 0","s*a+q != s","s*a+2*q != s"]),
 V(par(cas(('mx^2{{q;+}}','x\\leqslant {{a}}'),('{{p}}x{{r;+}}','x>{{a}}'))),{'a':'2..3;±','s':'1..3;±','q':'1..5;±','p':'2..4;±','r':'eval:s*a^2+q-p*a'},
   [B('{{s}}',('{{eval:s*a^2}}','Division oubliée',"C'est le produit de $m$ par ${{eval:a^2}}$ : il reste à diviser."),('{{eval:s*a}}','Carré oublié',"Le coefficient $m$ multiplie $x^2$, donc ${{eval:a^2}}$."),('{{eval:s*a^2+q}}','Limite au lieu de m',"C'est la limite à droite : écris que $f({{a}})$ lui est égal."))],
   ["$f({{a}})=m\\times {{a;()}}^2{{q;+}}={{eval:a^2}}m{{q;+}}$, et à droite de ${{a}}$ la limite est ${{p}}\\times {{a;()}}{{r;+}}={{eval:s*a^2+q}}$.","On veut ${{eval:a^2}}m{{q;+}}={{eval:s*a^2+q}}$, soit ${{eval:a^2}}m={{eval:s*a^2}}$, donc $m={{s}}$."],H3,{'a':-2,'s':2,'q':3,'p':3},["r != 0","s*a^2+q != s","s*a^2+q != s*a"])])
M(D,'O3c-avec-une-exponentielle',"Trouver le nombre qui rend une fonction continue : cas 3","Avec une exponentielle.",N,'TSPE-425',2,90,[
 V(par(cas(('m\\,\\mathrm{e}^x{{q;+}}','x<0'),('{{p}}x{{r;+}}','x\\geqslant 0')),'0'),{'s':'2..6;±','q':'1..5;±','p':'2..5;±','r':'eval:s+q'},
   [B('{{s}}',('{{r}}','Constante oubliée',"À gauche de $0$, la limite est $m{{q;+}}$, pas $m$."),('{{eval:r+q}}','Signe',SG),('{{p}}','Même pente',"Être continue ne demande pas la même pente : compare les valeurs en $0$."))],
   ["$f(0)={{r}}$, et à gauche de $0$ la limite est $m\\,\\mathrm{e}^0{{q;+}}=m{{q;+}}$, car $\\mathrm{e}^0=1$.","On veut $m{{q;+}}={{r}}$, donc $m={{s}}$."],H30,{'s':3,'q':-1,'p':4},["r != 0","p != s","p != r","p != r+q"]),
 V(par(cas(('\\mathrm{e}^{ {{k}}x }+m','x\\leqslant 0'),('{{p}}x{{r;+}}','x>0')),'0'),{'k':'2..4;±','p':'2..5;±','r':'2..9;±'},
   [B('{{eval:r-1}}',('{{r}}','Exponentielle de 0',"$\\mathrm{e}^0=1$, pas $0$."),('{{eval:r+1}}','Signe',SG),('{{eval:r-k}}','Exposant au lieu de la puissance',"$\\mathrm{e}^{ {{k}}\\times 0 }=\\mathrm{e}^0=1$."))],
   ["$f(0)=\\mathrm{e}^0+m=1+m$, et à droite de $0$ la limite est ${{r}}$.","On veut $1+m={{r}}$, donc $m={{eval:r-1}}$."],H30,{'k':2,'p':3,'r':5}),
 V(par(cas(('{{k}}x+m','x<{{a}}'),('{{p}}\\mathrm{e}^{x-{{a}}}','x\\geqslant {{a}}'))),{'a':'1..3','k':'2..4;±','p':'2..6;±','s':'eval:p-k*a'},
   [B('{{s}}',('{{p}}','Terme en x oublié',"En ${{a}}$, la première expression ne vaut pas seulement $m$ : compte aussi ${{k}}x$."),('{{eval:p+k*a}}','Signe',SG),('{{eval:-k*a}}','Exponentielle de 0',"$\\mathrm{e}^0=1$, pas $0$."))],
   ["$f({{a}})={{p}}\\mathrm{e}^{ {{a}}-{{a}} }={{p}}\\mathrm{e}^0={{p}}$, et à gauche de ${{a}}$ la limite est ${{k}}\\times {{a}}+m={{eval:k*a}}+m$.","On veut ${{eval:k*a}}+m={{p}}$, donc $m={{s}}$."],H3,{'a':2,'k':3,'p':4},["p+k*a != 0","p+2*k*a != 0"])])
# O4 : c = nombre cherché
CPD="$f$ est continue mais pas dérivable en $x=?$."
HD="Continue : la courbe se trace sans lever le crayon. Pas dérivable : elle n'y a pas de tangente, ou sa tangente est verticale."
U='(x-({{c}}))'; UM='(({{c}})-x)'
g=lambda u:'{{b}}+({{w}})*(-%s+3*(%s+abs(%s))/2-((%s+abs(%s))/2)^2/2)'%(u,u,u,u,u)
TH="En ce nombre, la courbe a une tangente horizontale : $f$ y est dérivable."
def o4a(lignes,s,t,draw):
    return V(VOICI+PC+"\n\n"+courbe(lignes,"Courbe en deux morceaux, avec un saut, une pointe et un sommet arrondi.",FEN,fen(4))+"\n\n"+CPD,
      {'c':'-2..2','b':'-1..1','w':'1|-1','s':'eval:'+s,'t':'eval:'+t},
      [B('{{c}}',('{{s}}','Saut',"En ce nombre, la courbe fait un saut : $f$ n'y est pas continue."),('{{t}}','Tangente horizontale',TH),('{{b}}','Ordonnée',MO))],
      ["En $x={{s}}$, la courbe fait un saut : $f$ n'est pas continue.","En $x={{t}}$, la tangente est horizontale : $f$ est dérivable.","En $x={{c}}$, la courbe se trace sans lever le crayon, mais elle a une pointe : $f$ est continue mais pas dérivable en ${{c}}$."],HD,draw,["b != c","abs(b-c) != 2"])
M(D,'O4a-saut-pointe-sommet',"Repérer où une fonction est continue mais pas dérivable : cas 1","Un saut, une pointe et une tangente horizontale.",N,'TSPE-426',2,45,[
 o4a(['f(x) = {{eval:b-w}}+({{w}})*(x-({{eval:c-2}}))/2 sur [{{eval:c-4}} ; {{eval:c-2}}[   bleu','g(x) = '+g(U)+' sur [{{eval:c-2}} ; {{eval:c+4}}]   bleu'],'c-2','c+2',{'c':1,'b':0,'w':1}),
 o4a(['f(x) = '+g(UM)+' sur [{{eval:c-4}} ; {{eval:c+2}}]   bleu','g(x) = {{eval:b-w}}+({{w}})*(({{eval:c+2}})-x)/2 sur ]{{eval:c+2}} ; {{eval:c+4}}]   bleu'],'c+2','c-2',{'c':-1,'b':0,'w':1})])
def o4b(expr,desc,phr):
    return V(VOICI+"\n\n"+courbe(['f(x) = '+expr+' sur [{{eval:c-4}} ; {{eval:c+4}}]   bleu'],desc,FEN,fen(4))+"\n\n"+CPD,
      {'c':'-2..2','b':'-1..1','w':'1|-1'},
      [B('{{c}}',('{{eval:c-2}}','Tangente horizontale à gauche',TH),('{{eval:c+2}}','Tangente horizontale à droite',TH),('{{b}}','Ordonnée',MO))],
      ["La courbe se trace sans lever le crayon : $f$ est continue.",phr,"En $x={{eval:c-2}}$ et en $x={{eval:c+2}}$, la tangente est horizontale : $f$ y est dérivable."],HD,{'c':1,'b':0,'w':1},["b != c","abs(b-c) != 2"])
M(D,'O4b-tangente-verticale',"Repérer où une fonction est continue mais pas dérivable : cas 2","Une tangente verticale.",N,'TSPE-426',2,45,[
 o4b('{{b}}+({{w}})*3*((sqrt(abs(U)+U)-sqrt(abs(U)-U))/sqrt(2)-sqrt(2)*U/4)'.replace('U',U),"Courbe d'un seul tenant, avec deux sommets arrondis et une tangente verticale entre les deux.","En $x={{c}}$, la tangente est verticale : elle n'a pas de coefficient directeur, donc $f$ n'est pas dérivable en ${{c}}$."),
 o4b('{{b}}+({{w}})*3*(sqrt(abs(U))-sqrt(2)*abs(U)/4)'.replace('U',U),"Courbe d'un seul tenant, avec deux sommets arrondis et une pointe entre les deux.","En $x={{c}}$, la courbe a une pointe où elle devient verticale : elle n'a pas de coefficient directeur, donc $f$ n'est pas dérivable en ${{c}}$.")])

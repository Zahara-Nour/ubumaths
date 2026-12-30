from lib import *
# Les 6 modèles neufs du chapitre « logarithme » de Tle complémentaires (O11, O16, O21, O22).
# Aucune forme indéterminée : ni (ln x)/x en +∞, ni x ln x en 0, ni quotient de polynômes en l'infini.
def ln(p): return '\\ln\\left('+p+'\\right)'
def rd(x): return '{{eval:round(100*(%s))/100;d}}'%x

# --- O11 : nombre d'essais. p (ou t %) = probabilité d'un succès, s % = probabilité voulue
def essais(st,vs,q,qt,p,rien,draw,conds=()):
    X='ln(1-s/100)/ln(%s)'%q                       # q = probabilité d'un échec
    n='{{eval:floor(%s)+1}}'%X
    return V(st,{**vs,'s':'90|95|99'},[B(n,
        ('{{eval:floor(%s)}}'%X,'Arrondi du mauvais côté',"Cette valeur ne suffit pas tout à fait : prends l'entier suivant."),
        ('{{eval:floor(ln(1-s/100)/ln(%s))+1}}'%p,'Seulement des succès',"Le contraire de « au moins un succès » est « aucun succès » : pars de la probabilité d'un échec."),
        ('{{eval:floor(s/100/(%s))+1}}'%p,'Probabilités ajoutées',"Les probabilités ne s'ajoutent pas d'un essai à l'autre : pars de l'évènement contraire, « aucun succès »."))],
      ["Avec $n$ essais, la probabilité "+rien+" est $"+qt+"^{n}$.",
       "On cherche $n$ tel que $1-"+qt+"^{n}\\geqslant{{eval:s/100;d}}$, c'est-à-dire $"+qt+"^{n}\\leqslant{{eval:1-s/100;d}}$.",
       "On applique $\\ln$ : $n\\ln "+qt+"\\leqslant\\ln {{eval:1-s/100;d}}$.",
       "On divise par $\\ln "+qt+"$, qui est négatif, donc le sens change : $n\\geqslant\\dfrac{\\ln {{eval:1-s/100;d}}}{\\ln "+qt.replace("\\left(\\dfrac{ {{eval:m-1}} }{ {{m}} }\\right)","({{eval:m-1}}{/}{{m}})")+"}$.",
       "Ce quotient vaut environ "+'$'+rd(X)+"$ : le plus petit entier possible est $"+n+"$."],
      "Calcule d'abord la probabilité de n'avoir aucun succès en $n$ essais.",draw,
      ['abs(%s-round(%s)) > 0.02'%(X,X),'floor(%s) != floor(s/100/(%s))'%(X,p),'floor(%s) != floor(s/100/(%s))+1'%(X,p)]+list(conds))
S95='soit supérieure ou égale à ${{eval:s/100;d}}$'
Q='1-t/100'; QT='{{eval:1-t/100;d}}'
M('seuils','O11-nombre-d-essais',"Trouver le nombre d'essais pour avoir au moins un succès","Plus petit nombre d'essais, avec le logarithme.","Suites > Modèles d'évolution > seuil",'TCOMP-239',3,180,[
 essais("À un jeu, la probabilité de gagner une partie est ${{eval:t/100;d}}$. Les parties sont indépendantes.\n\nPour que la probabilité de gagner au moins une fois "+S95+", il faut jouer au moins $?$ parties.",{'t':'5|10|15|20|25|30'},Q,QT,'t/100','de ne jamais gagner',{'t':20,'s':95}),
 essais("Dans une usine, ${{t}}$ % des pièces ont un défaut. On prélève des pièces au hasard. La production est si grande que les tirages sont indépendants.\n\nPour que la probabilité de trouver au moins une pièce qui a un défaut "+S95+", il faut prélever au moins $?$ pièces.",{'t':'2|3|4|5|6|8'},Q,QT,'t/100',"de n'avoir aucune pièce avec un défaut",{'t':4,'s':90}),
 essais("Un vaccin donne de la fièvre à ${{t}}$ % des personnes vaccinées, de façon indépendante.\n\nPour que la probabilité d'observer au moins un cas de fièvre "+S95+", il faut vacciner au moins $?$ personnes.",{'t':'2|3|5|8|10|12'},Q,QT,'t/100',"de n'observer aucun cas",{'t':5,'s':99}),
 essais("On lance plusieurs fois un dé équilibré à ${{m}}$ faces, numérotées de $1$ à ${{m}}$.\n\nPour que la probabilité d'obtenir au moins une fois le numéro $1$ "+S95+", il faut lancer le dé au moins $?$ fois.",{'m':'4|6|8|10|12|20'},'(m-1)/m','\\left(\\dfrac{ {{eval:m-1}} }{ {{m}} }\\right)','1/m',"de ne jamais obtenir le numéro $1$",{'m':6,'s':95}),
])

# --- O16 : limite du logarithme d'une fonction, sans forme indéterminée
OL="C'est la limite de l'expression placée dans le logarithme : il reste à prendre son logarithme."
H16="Cherche d'abord la limite de l'expression placée dans le logarithme."
def L(ex_,vers,rep,errs,vs,st,dr,dom=R0,cond=()): return V(soit(ex_,dom)+"\n\n"+lim(vers),vs,[B(rep,*errs)],st,H16,dr,cond)
M('limites','O16d-limite-d-un-logarithme-compose',"Trouver la limite d'une fonction avec ln : cas 4","Logarithme d'une fonction, sans forme indéterminée.",'Fonctions > Limites de fonctions > limites usuelles','TCOMP-338',2,75,[
 L(ln('{{c}}+'+fr('{{a}}','x')),PI,'{{if:c==1|0|\\ln {{c}}}}',[('{{c}}','ln oublié',OL),(PI,"ln de l'infini","$\\dfrac{ {{a}} }{x}$ tend vers $0$, pas vers $+\\infty$.")],{'a':'1..9','c':'1..7'},["${{c}}+\\dfrac{ {{a}} }{x}$ tend vers ${{c}}$.","La limite est donc $\\ln {{c}}{{if:c==1|=0|}}$."],{'a':3,'c':5}),
 L(ln('x{{eval:-a;+}}'),'{{a}}',MI,[('0','ln 0 = 0',"$\\ln 0$ n'existe pas : quand $X$ tend vers $0$, $\\ln X$ tend vers $-\\infty$."),(PI,'Signe',"Quand $X$ tend vers $0$ en restant positif, $\\ln X$ tend vers $-\\infty$.")],{'a':'1..9;±'},["Quand $x$ tend vers ${{a}}$, $x{{eval:-a;+}}$ tend vers $0$ en restant positif.","La limite est donc $-\\infty$."],{'a':2},'sur $\\left]{{a}}\\,;+\\infty\\right[$'),
 L(ln(fr('{{a}}','x+{{b}}')),PI,MI,[('0','ln oublié',OL),(PI,'Signe',"Le quotient tend vers $0$, donc son logarithme tend vers $-\\infty$.")],{'a':'1..9','b':'1..9'},["$\\dfrac{ {{a}} }{x+{{b}}}$ tend vers $0$ en restant positif.","La limite est donc $-\\infty$."],{'a':3,'b':4}),
 L(ln('{{a}}x^2+{{b}}'),MI,PI,[(MI,'Signe',"$x^2$ tend vers $+\\infty$, même quand $x$ tend vers $-\\infty$."),('0',"ln de l'infini","Quand $X$ tend vers $+\\infty$, $\\ln X$ tend vers $+\\infty$.")],{'a':'2..5','b':'1..9'},["${{a}}x^2+{{b}}$ tend vers $+\\infty$.","La limite est donc $+\\infty$."],{'a':2,'b':1},SR),
 L(ln('{{c}}+'+ex('-{{a}}x')),PI,'\\ln {{c}}',[('{{c}}','ln oublié',OL),(PI,"Limite de l'exponentielle","Quand $x$ tend vers $+\\infty$, $-{{a}}x$ tend vers $-\\infty$ : l'exponentielle tend vers $0$.")],{'a':'2..9','c':'2..9'},["$"+ex('-{{a}}x')+"$ tend vers $0$, donc ${{c}}+"+ex('-{{a}}x')+"$ tend vers ${{c}}$.","La limite est donc $\\ln {{c}}$."],{'a':2,'c':3},SR),
],LIBRE)

# --- O21 : tableau complet, limites sans forme indéterminée
il=lambda c:w(PI,MI,c); ii=lambda c:w('+inf','-inf',c); ar=lambda c:w(UP,DN,c)
C21="Étudie le signe de $f'(x)$, puis complète le tableau de variations de $f$, limites comprises."
T21="Dresser le tableau de variations complet d'une fonction avec ln : cas %d"
NL='Fonctions > Limites de fonctions'
Z0="Quand $x$ tend vers $0$, $\\ln x$ tend vers $-\\infty$."
def mono(f,dom,xs,c,g,d,eg,ed,vs,st,h,draw,cond=()):
    # c : signe de f' ; g, d : (écriture du bloc, réponse) des limites à gauche et à droite
    t=tab(', '.join(xs),[("f'(x)",['%s,%s: ?'%tuple(xs)+s_(c)])],['%s: ?'%xs[0]+g[0]+', '+bt(c),'%s: ?'%xs[1]+d[0]+', '+tb(c),'%s,%s: ?flèche'%tuple(xs)])
    return V(soit(f,dom)+"\n\n"+C21+"\n\n"+t,vs,[E0,E(*eg),E0,E(*ed)],st+[sol(t)],h,draw,cond,[s_(c),g[1],ar(c),d[1]])
J0=['0','+inf']
M('etudier','O21d-tableau-complet-fonction-monotone',T21%4,"Fonction monotone, limites sans forme indéterminée.",NL,'TCOMP-230',3,180,[
 mono('{{a}}x{{b;+}}{{k;+}}\\ln x',R0,J0,'w',(ii('-w'),il('-w')),(ii('w'),il('w')),
  [(il('w'),'Signe',Z0+" Il est multiplié par ${{k}}$."),('{{b}}','ln oublié',Z0)],[(il('-w'),'Signe',"${{a}}x$ et ${{k}}\\ln x$ tendent tous les deux vers $"+il('w')+"$.")],
  {'x':'x|x','w':'1|-1','p':'2..9','q':'2..9','b':'1..9;±','a':'eval:w*p','k':'eval:w*q'},
  ["$f'(x)={{a}}{{if:w>0|+|-}}\\dfrac{ {{q}} }{x}$. Comme $x>0$, $f'(x)$ est toujours {{if:w>0|positif|négatif}}.","En $0$, $\\ln x$ tend vers $-\\infty$, donc $f(x)$ tend vers $"+il('-w')+"$.","En $+\\infty$, ${{a}}x$ et ${{k}}\\ln x$ tendent vers $"+il('w')+"$, donc $f(x)$ aussi."],
  "Sur $\\left]0\\,;+\\infty\\right[$, $x$ est positif : quel est le signe de chaque terme de $f'(x)$ ?",{}),
 mono('{{k}}\\ln x{{if:w>0|-|+}}'+fr('{{p}}','x'),R0,J0,'w',(ii('-w'),il('-w')),(ii('w'),il('w')),
  [(il('w'),'Signe',"Quand $x$ tend vers $0$, ${{k}}\\ln x$ et ${{if:w>0|-|}}\\dfrac{ {{p}} }{x}$ tendent tous les deux vers $"+il('-w')+"$.")],[(il('-w'),'Signe',"Le quotient tend vers $0$ : regarde ${{k}}\\ln x$."),('0','ln oublié',"Le quotient tend vers $0$, mais $\\ln x$ tend vers $+\\infty$.")],
  {'w':'1|-1','p':'2..9','q':'2..9','k':'eval:w*q'},
  ["$f'(x)=\\dfrac{ {{k}} }{x}{{if:w>0|+|-}}\\dfrac{ {{p}} }{x^2}$. Comme $x>0$, $f'(x)$ est toujours {{if:w>0|positif|négatif}}.","En $0$, ${{k}}\\ln x$ et ${{if:w>0|-|}}\\dfrac{ {{p}} }{x}$ tendent vers $"+il('-w')+"$, donc $f(x)$ aussi.","En $+\\infty$, le quotient tend vers $0$ et ${{k}}\\ln x$ vers $"+il('w')+"$ : $f(x)$ tend vers $"+il('w')+"$."],
  "Sur $\\left]0\\,;+\\infty\\right[$, $x$ et $x^2$ sont positifs : quel est le signe de chaque terme de $f'(x)$ ?",{}),
 mono(ln('{{c}}+'+fr('{{p}}','x')),R0,J0,'-1',('+inf',PI),('\\ln {{c}}','\\ln {{c}}'),
  [(MI,'Quotient pris pour 0',"Quand $x$ tend vers $0$, $\\dfrac{ {{p}} }{x}$ tend vers $+\\infty$ : son logarithme aussi.")],[('{{c}}','ln oublié',"L'expression dans le logarithme tend vers ${{c}}$ : il reste à prendre son logarithme."),('0','ln oublié',"L'expression dans le logarithme tend vers ${{c}}$, pas vers $1$.")],
  {'c':'2..9','p':'1..9'},
  ["$f'(x)=\\dfrac{u'(x)}{u(x)}$ avec $u(x)={{c}}+\\dfrac{ {{p}} }{x}$ positif et $u'(x)=-\\dfrac{ {{p}} }{x^2}$ négatif : $f'(x)$ est toujours négatif.","En $0$, $u(x)$ tend vers $+\\infty$, donc $f(x)$ aussi.","En $+\\infty$, $u(x)$ tend vers ${{c}}$, donc $f(x)$ tend vers $\\ln {{c}}$."],
  "Dérive avec la formule de $\\ln u$ : le dénominateur est positif, il reste le signe de $u'(x)$.",{}),
 mono(ln('{{c}}+'+ex('{{a}}x')),SR,['-inf','+inf'],'a',(w('\\ln {{c}}','+inf','a'),w('\\ln {{c}}',PI,'a')),(w('+inf','\\ln {{c}}','a'),w(PI,'\\ln {{c}}','a')),
  [(w(PI,'\\ln {{c}}','a'),'Limites échangées',"Cherche d'abord vers quoi tend ${{a}}x$ quand $x$ tend vers $-\\infty$.")],[(w('\\ln {{c}}',PI,'a'),'Limites échangées',"Cherche d'abord vers quoi tend ${{a}}x$ quand $x$ tend vers $+\\infty$.")],
  {'a':'2..5;±','c':'2..9'},
  ["$f'(x)=\\dfrac{ {{a}}"+ex('{{a}}x')+" }{ {{c}}+"+ex('{{a}}x')+" }$. Une exponentielle est toujours positive : $f'(x)$ est toujours {{if:a>0|positif|négatif}}.","En $"+w(MI,PI,'a')+"$, l'exponentielle tend vers $0$, donc $f(x)$ tend vers $\\ln {{c}}$.","En $"+w(PI,MI,'a')+"$, l'exponentielle tend vers $+\\infty$, donc $f(x)$ aussi."],
  "Dérive avec la formule de $\\ln u$, puis cherche le signe de chaque facteur.",{}),
],LIBRE)
def chg(f,dom,g,r,d,c,m,lg,er,em,el,vs,st,h,cond=()):
    # c : signe de f' à droite de r ; m : valeur en r ; lg : signe de la limite infinie aux deux bords
    t=tab('%s, ?%s, %s'%(g,r,d),[("f'(x)",['%s,%s: ?'%(g,r)+s_('-(%s)'%c),'%s: z'%r,'%s,%s: ?'%(r,d)+s_(c)])],['%s: ?'%g+ii(lg)+', '+tb(c),'%s: ?'%r+m+', '+bt(c),'%s: ?'%d+ii(lg)+', '+tb(c),'%s,%s: ?flèche'%(g,r),'%s,%s: ?flèche'%(r,d)])
    return V(soit(f,dom)+"\n\n"+C21+"\n\n"+t,vs,[E(*er),E0,E0,E(*el),E0,E(*em),E0,E(*el)],st+[sol(t)],h,{},cond,[r,s_('-(%s)'%c),s_(c),il(lg),ar('-(%s)'%c),m,ar(c),il(lg)])
AVs=lambda c,r:"négatif avant $%s$, positif après"%r if c=='1' else "{{if:%s>0|négatif avant $%s$, positif après|positif avant $%s$, négatif après}}"%(c,r,r)
EP=ex('{{p}}')
M('etudier','O21e-tableau-complet-fonction-qui-change-de-sens',T21%5,"Fonction qui change de sens, limites sans forme indéterminée.",NL,'TCOMP-230',3,240,[
 chg('{{a}}\\left(\\ln x\\right)^2{{c;+}}',R0,'0','1','+inf','a','{{c}}','a',[('0','ln x = 0',"$\\ln x=0$ donne $x=1$, pas $x=0$."),(e,'ln x = 1',"Résous $\\ln x=0$, et non $\\ln x=1$.")],[('{{eval:a+c}}','ln 1 pris pour 1',"$\\ln 1=0$.")],[(il('-a'),'Signe',"Un carré est positif : $\\left(\\ln x\\right)^2$ tend vers $+\\infty$, et il est multiplié par ${{a}}$.")],
  {'a':'2..5;±','c':'1..9;±'},["$f'(x)={{a}}\\times2\\times\\dfrac{1}{x}\\times\\ln x=\\dfrac{ {{eval:2*a}}\\ln x }{x}$, nul pour $\\ln x=0$, soit $x=1$.","$f'(x)$ est "+AVs('a','1')+". De plus, $f(1)={{c}}$.","En $0$ et en $+\\infty$, $\\left(\\ln x\\right)^2$ tend vers $+\\infty$, donc $f(x)$ tend vers $"+il('a')+"$."],"Dérive avec la formule de $u^2$. Où $\\ln x$ change-t-il de signe ?",['a+c != 0']),
 chg('{{a}}\\ln x\\left(\\ln x{{eval:-2*p;+}}\\right)',R0,'0',EP,'+inf','a','{{eval:-a*p^2}}','a',[('{{p}}','Exponentielle oubliée',"$\\ln x={{p}}$ donne $x="+EP+"$."),(ex('{{eval:2*p}}'),'Dérivée',"C'est la valeur où $f$ s'annule : résous $f'(x)=0$.")],[('{{eval:a*p^2}}','Signe',"En $"+EP+"$, le premier logarithme vaut ${{p}}$ et la parenthèse vaut ${{eval:-p}}$.")],[(il('-a'),'Signe',"$\\ln x$ et la parenthèse tendent vers le même infini : leur produit tend vers $+\\infty$. Il est multiplié par ${{a}}$.")],
  {'a':'2..5;±','p':'-3|-2|2|3'},["On développe : $f(x)={{a}}\\left(\\ln x\\right)^2{{eval:-2*a*p;+}}\\ln x$.","$f'(x)=\\dfrac{ {{eval:2*a}}\\left(\\ln x{{eval:-p;+}}\\right) }{x}$, nul pour $\\ln x={{p}}$, soit $x="+EP+"$.","$f'(x)$ est "+AVs('a',EP)+". De plus, $f\\left("+EP+"\\right)={{a}}\\times{{if:p>0|{{p}}\\times({{eval:-p}})|({{p}})\\times{{eval:-p}}}}={{eval:-a*p^2}}$.","En $0$ et en $+\\infty$, les deux facteurs tendent vers le même infini : $f(x)$ tend vers $"+il('a')+"$."],"Développe, dérive, puis résous $f'(x)=0$ en passant par l'exponentielle."),
 chg('{{k}}'+ln('{{eval:d^2}}-x^2'),'sur $\\left]-{{d}}\\,;{{d}}\\right[$','-{{d}}','0','{{d}}','-k','{{k}}\\ln {{eval:d^2}}','-k',[('1','Dérivée',"$u'(x)=-2x$ : pour quelle valeur de $x$ est-il nul ?")],[('{{eval:k*d^2}}','ln oublié',"Il reste à prendre le logarithme de ${{eval:d^2}}$."),('0','Image oubliée',"Remplace $x$ par $0$ dans $f(x)$.")],[(il('k'),'Signe',"${{eval:d^2}}-x^2$ tend vers $0$ : son logarithme tend vers $-\\infty$, et il est multiplié par ${{k}}$."),('0','ln 0 = 0',"$\\ln 0$ n'existe pas : quand $X$ tend vers $0$, $\\ln X$ tend vers $-\\infty$.")],
  {'k':'2..5;±','d':'2..6'},["$f'(x)={{k}}\\times\\dfrac{-2x}{ {{eval:d^2}}-x^2 }$. Le dénominateur est positif sur l'intervalle : $f'(x)$ est du signe de ${{eval:-2*k}}x$, nul en $0$.","$f'(x)$ est "+AVs('-k','0')+". De plus, $f(0)={{k}}\\ln {{eval:d^2}}$.","En $-{{d}}$ et en ${{d}}$, ${{eval:d^2}}-x^2$ tend vers $0$ en restant positif : son logarithme tend vers $-\\infty$, donc $f(x)$ tend vers $"+il('-k')+"$."],"Dérive avec la formule de $\\ln u$ : sur cet intervalle, $u(x)$ est positif."),
 chg('{{k}}'+ln('x^2+{{h}}'),SR,'-inf','0','+inf','k','{{k}}\\ln {{h}}','k',[('-{{h}}','Dérivée',"Résous $2x=0$ : le dénominateur ne s'annule jamais.")],[('{{eval:k*h}}','ln oublié',"Il reste à prendre le logarithme de ${{h}}$."),('0','Image oubliée',"Remplace $x$ par $0$ dans $f(x)$.")],[(il('-k'),'Signe',"$x^2+{{h}}$ tend vers $+\\infty$ des deux côtés, son logarithme aussi. Il est multiplié par ${{k}}$.")],
  {'k':'2..5;±','h':'2..9'},["$f'(x)={{k}}\\times\\dfrac{2x}{x^2+{{h}}}$. Le dénominateur est positif : $f'(x)$ est du signe de ${{eval:2*k}}x$, nul en $0$.","$f'(x)$ est "+AVs('k','0')+". De plus, $f(0)={{k}}\\ln {{h}}$.","En $-\\infty$ et en $+\\infty$, $x^2+{{h}}$ et son logarithme tendent vers $+\\infty$ tous les deux, donc $f(x)$ tend vers $"+il('k')+"$."],"Dérive avec la formule de $\\ln u$ : ici, $u(x)$ est toujours positif."),
],LIBRE)

# --- O22 : nombre de solutions
T22="Trouver le nombre de solutions de f(x) = k avec ln : cas %d"
QN="\n\nL'équation $f(x)={{k}}$ admet exactement $?$ solution(s)."
CV='Fonctions > Continuité > valeurs intermédiaires'
UNE="$f$ est strictement monotone : elle ne prend jamais deux fois la même valeur."
def nb1(f,dom,un,vs,st,msg,cond=()):
    n=lambda a,b:'{{if:%s|%s|%s}}'%(un,a,b)
    return V(soit(f,dom)+QN,vs,[B(n('1','0'),('2','Deux solutions',UNE),(n('0','1'),'Position de k',msg))],st,"Dresse le tableau de variations de $f$, avec les valeurs ou les limites au bout de la flèche, puis place ${{k}}$.",{},cond)
KL="Compare ${{k}}$ à $\\ln {{c}}\\approx"+rd('ln(c)')+"$ : cette hauteur est-elle au-dessus ou en dessous ?"
M('etudier','O22c-nombre-de-solutions-fonction-monotone',T22%3,"Fonction monotone.",CV,'TCOMP-233',3,150,[
 nb1('{{a}}x{{b;+}}{{q;+}}\\ln x',R0,'q>0',{'x':'x|x','a':'2..9','b':'1..9;±','q':'2..9','k':'-9..9'},["$f'(x)={{a}}+\\dfrac{ {{q}} }{x}>0$ : $f$ est strictement croissante sur $\\left]0\\,;+\\infty\\right[$.","Elle tend vers $-\\infty$ en $0$ et vers $+\\infty$ en $+\\infty$ : elle prend une seule fois chaque valeur, donc ${{k}}$ aussi."],"$f$ va de $-\\infty$ à $+\\infty$ : elle prend toutes les valeurs, même négatives."),
 nb1(ln('{{c}}+'+fr('{{p}}','x')),R0,'k>ln(c)',{'c':'3|5|8|12|20|30','p':'1..9','k':'1..4'},["$f'(x)$ est du signe de $u'(x)=-\\dfrac{ {{p}} }{x^2}$ : $f$ est strictement décroissante sur $\\left]0\\,;+\\infty\\right[$.","Elle tend vers $+\\infty$ en $0$ et vers $\\ln {{c}}\\approx"+rd('ln(c)')+"$ en $+\\infty$.","{{if:k>ln(c)|${{k}}$ est plus grand que $\\ln {{c}}$ : il y a une seule solution.|${{k}}$ est plus petit que $\\ln {{c}}$ : $f(x)$ n'atteint jamais ${{k}}$, donc $0$ solution.}}"],KL),
 nb1(ln('{{c}}+'+ex('{{p}}x')),SR,'k>ln(c)',{'c':'3|5|8|12|20|30','p':'2..5','k':'1..4'},["$f'(x)$ est du signe de $u'(x)={{p}}"+ex('{{p}}x')+"$ : $f$ est strictement croissante sur $\\mathbb{R}$.","Elle tend vers $\\ln {{c}}\\approx"+rd('ln(c)')+"$ en $-\\infty$ et vers $+\\infty$ en $+\\infty$.","{{if:k>ln(c)|${{k}}$ est plus grand que $\\ln {{c}}$ : il y a une seule solution.|${{k}}$ est plus petit que $\\ln {{c}}$ : $f(x)$ n'atteint jamais ${{k}}$, donc $0$ solution.}}"],KL),
 nb1(ln('x^2+{{c}}'),'sur $\\left[0\\,;+\\infty\\right[$','k>ln(c)',{'c':'3|5|8|12|20|30','k':'1..4'},["$f'(x)=\\dfrac{2x}{x^2+{{c}}}$ est positif pour $x>0$ : $f$ est strictement croissante sur $\\left[0\\,;+\\infty\\right[$.","$f(0)=\\ln {{c}}\\approx"+rd('ln(c)')+"$, et $f$ tend vers $+\\infty$ en $+\\infty$.","{{if:k>ln(c)|${{k}}$ est plus grand que $\\ln {{c}}$ : il y a une seule solution.|${{k}}$ est plus petit que $\\ln {{c}}$, la plus petite valeur de $f$ : $0$ solution.}}"],KL),
])
UF="Fais le compte flèche par flèche : ${{k}}$ est-il compris entre les valeurs au bout de chacune ?"
EXM="Compare ${{k}}$ à l'extremum de $f$, puis aux valeurs de $f$ aux bornes de l'intervalle."
def z(c0,c2,c1,v): # v = réponses quand le compte vaut 0, 2, 1
    return '{{if:%s|%s|{{if:%s|%s|{{if:%s|%s|%s}}}}}}'%(c0,v[0],c2,v[1],c1,v[2],v[0])
def nb2(f,dom,c0,c2,c1,vs,st,fin,cond=()):
    return V(soit(f,dom)+QN,vs,[B(z(c0,c2,c1,'021'),(z(c0,c2,c1,'212'),'Compte par flèche',UF),(z(c0,c2,c1,'100'),'Position de k',EXM))],st+[z(c0,c2,c1,fin)],"Dresse le tableau de variations de $f$, avec les valeurs aux bornes de l'intervalle, puis place ${{k}}$.",{},cond)
Db="sur $\\left[1\\,;{{b}}\\right]$"
FIN=lambda m,x0,plus:("${{k}}$ n'est jamais atteint : $0$ solution.","${{k}}$ est atteint une fois avant $%s$ et une fois après : $2$ solutions."%x0,"${{k}}$ n'est atteint que sur l'un des deux intervalles : $1$ solution.")
mv='a-a*ln(a)'; vv='b-a*ln(b)'
M('etudier','O22d-nombre-de-solutions-sur-un-intervalle',T22%4,"Fonction qui change de sens sur un intervalle fermé.",CV,'TCOMP-233',3,210,[
 nb2('x-{{a}}\\ln x',Db,'k<'+mv,'k<=min(1,%s)'%vv,'k<=max(1,%s)'%vv,{'a':'2..5','b':'8|10|12|15|20','k':'-4..6'},
  ["$f'(x)=\\dfrac{x-{{a}} }{x}$ : $f$ décroît sur $\\left[1\\,;{{a}}\\right]$, puis croît sur $\\left[{{a}}\\,;{{b}}\\right]$.","$f({{a}})\\approx"+rd(mv)+"$ est le minimum, tandis que $f(1)=1$ et $f({{b}})\\approx"+rd(vv)+"$ sont les valeurs aux bornes."],FIN('minimum','{{a}}',1),['abs(k-(%s)) > 0.05'%mv,'abs(k-(%s)) > 0.05'%vv]),
 nb2('{{a}}\\ln x-x',Db,'k>-(%s)'%mv,'k>=max(-1,-(%s))'%vv,'k>=min(-1,-(%s))'%vv,{'a':'2..5','b':'8|10|12|15|20','k':'-6..4'},
  ["$f'(x)=\\dfrac{ {{a}}-x }{x}$ : $f$ croît sur $\\left[1\\,;{{a}}\\right]$, puis décroît sur $\\left[{{a}}\\,;{{b}}\\right]$.","$f({{a}})\\approx"+rd('-(%s)'%mv)+"$ est le maximum, tandis que $f(1)=-1$ et $f({{b}})\\approx"+rd('-(%s)'%vv)+"$ sont les valeurs aux bornes."],FIN('maximum','{{a}}',1),['abs(k+%s) > 0.05'%mv,'abs(k+%s) > 0.05'%vv]),
 nb2('{{a}}\\left(\\ln x\\right)^2{{c;+}}','sur $\\left['+ex('-1')+'\\,;'+ex('2')+'\\right]$','k<c','k>c && k<=a+c','k>=c && k<=4*a+c',{'a':'2..4','c':'1..6;±','t':'-2|0|1|2|3|5|7|9|18','k':'eval:c+t'},
  ["$f'(x)=\\dfrac{ {{eval:2*a}}\\ln x }{x}$ : $f$ décroît sur $\\left["+ex('-1')+"\\,;1\\right]$, puis croît sur $\\left[1\\,;"+ex('2')+"\\right]$.","$f(1)={{c}}$ est le minimum, tandis que $f\\left("+ex('-1')+"\\right)={{eval:a+c}}$ et $f\\left("+ex('2')+"\\right)={{eval:4*a+c}}$ sont les valeurs aux bornes."],
  ("${{k}}$ n'est jamais atteint : $0$ solution.","${{k}}$ est atteint une fois avant $1$ et une fois après : $2$ solutions.","{{if:k==c|${{k}}$ est le minimum de $f$ : la seule solution est $1$.|${{k}}$ n'est atteint que sur le deuxième intervalle : $1$ solution.}}")),
])

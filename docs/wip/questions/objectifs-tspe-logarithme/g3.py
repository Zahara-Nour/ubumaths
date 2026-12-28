from lib import *
D='tspe-objectifs-logarithme-courbe'
def soD(f): return "Soit $f$ la fonction définie par $f(x)="+f+"$.\n\nSon ensemble de définition est $D=?$."
def dv(f,vs,blank,st,h,dr,cond=()): return V(soD(f),vs,[blank],st,h,dr,cond)
# O12
T12="Trouver l'ensemble de définition d'une fonction avec ln : cas %d"
H12="$\\ln A$ existe seulement si $A>0$ : écris cette inéquation, puis résous-la."
C0="$\\ln 0$ n'existe pas : la borne est exclue."
SG="Vérifie le sens de l'inégalité : le signe du coefficient de $x$ compte."
z_='{{eval:-b/a}}'; w_='{{eval:b/a}}'
M(D,'O12a-definition-expression-affine',T12%1,"Logarithme d'une expression affine.",LR,'TSPE-438',1,60,[
 dv(ln('{{a}}x{{b;+}}'),{'a':'2..5','b':'1..9;±'},S(Io(z_,PI),(Io(MI,z_),'Sens',SG),('['+z_+';+\\infty[','Borne gardée',C0),(Io('0',PI),'x > 0',"C'est ${{a}}x{{b;+}}$ qui doit être strictement positif, pas $x$.")),
  ["Il faut ${{a}}x{{b;+}}>0$, soit ${{a}}x>{{eval:-b}}$.","$x>"+z_+"$, donc $D=\\left]"+z_+"\\,;+\\infty\\right[$."],H12,{'a':2,'b':-3}),
 dv(ln('{{b}}-{{a}}x'),{'a':'2..5','b':'1..9'},S(Io(MI,w_),(Io(w_,PI),'Sens',"On divise par $-{{a}}$, qui est négatif : le sens de l'inégalité change."),(']-\\infty;'+w_+']','Borne gardée',C0),(Io('0',PI),'x > 0',"C'est ${{b}}-{{a}}x$ qui doit être strictement positif, pas $x$.")),
  ["Il faut ${{b}}-{{a}}x>0$, soit $-{{a}}x>-{{b}}$.","On divise par $-{{a}}<0$ : $x<"+w_+"$, donc $D=\\left]-\\infty\\,;"+w_+"\\right[$."],H12,{'a':2,'b':5}),
 dv('{{m}}x{{c;+}}-'+ln('x{{b;+}}'),{'m':'2..5','c':'1..9;±','b':'1..9;±'},S(Io('{{eval:-b}}',PI),(R,'Condition oubliée',"$f(x)$ contient un logarithme : il faut $x{{b;+}}>0$."),('[{{eval:-b}};+\\infty[','Borne gardée',C0),(Io('{{b}}',PI),'Signe',"$x{{b;+}}>0$ donne $x>{{eval:-b}}$.")),
  ["Seul le logarithme impose une condition : $x{{b;+}}>0$.","$x>{{eval:-b}}$, donc $D=\\left]{{eval:-b}}\\,;+\\infty\\right[$."],H12,{'m':2,'c':1,'b':3})])
RAC="Le trinôme doit être strictement positif : regarde son signe de chaque côté des racines."
EXT=']-\\infty;{{r}}[\\cup]{{s}};+\\infty['
M(D,'O12b-definition-trinome',T12%2,"Logarithme d'un trinôme.",LR,'TSPE-438',2,90,[
 dv(ln('x^2{{eval:-(r+s);+}}x{{eval:r*s;+}}'),{'r':'-6..6','s':'2..7'},S(EXT,(Io('{{r}}','{{s}}'),'Entre les racines',RAC),(']-\\infty;{{r}}]\\cup[{{s}};+\\infty[','Bornes gardées',C0),(Io('{{s}}',PI),'Intervalle oublié',"Le trinôme est aussi positif avant la plus petite racine.")),
  ["Le trinôme a pour racines ${{r}}$ et ${{s}}$.","Le coefficient de $x^2$ est positif : le trinôme est strictement positif à l'extérieur des racines."],H12,{'r':-2,'s':5},['r != 0','r < s','abs(r+s) > 1']),
 dv(ln('-x^2{{eval:r+s;+}}x{{eval:-r*s;+}}'),{'r':'-6..6','s':'2..7'},S(Io('{{r}}','{{s}}'),(EXT,'Extérieur des racines',RAC),('[{{r}};{{s}}]','Bornes gardées',C0)),
  ["Le trinôme a pour racines ${{r}}$ et ${{s}}$.","Le coefficient de $x^2$ est négatif : le trinôme est strictement positif entre les racines."],H12,{'r':-2,'s':5},['r != 0','r < s','abs(r+s) > 1']),
 dv(ln('x^2+{{k}}'),{'k':'1..9'},S(R,(Io('0',PI),'x > 0',"C'est $x^2+{{k}}$ qui doit être strictement positif, pas $x$."),(Io(MI,'0')+'\\cup'+Io('0',PI),'0 exclu',"Pour $x=0$, $x^2+{{k}}$ vaut ${{k}}$, qui est strictement positif.")),
  ["Un carré est positif, donc $x^2+{{k}}\\geqslant {{k}}>0$.","La condition est toujours vérifiée : $D=\\mathbb{R}$."],H12,{'k':4}),
 dv(ln('x^2-{{eval:k^2}}'),{'k':'2..9'},S(']-\\infty;-{{k}}[\\cup]{{k}};+\\infty[',(Io('{{k}}',PI),'Intervalle oublié',"$x^2>{{eval:k^2}}$ est aussi vrai pour $x<-{{k}}$."),(Io('-{{k}}','{{k}}'),'Entre les racines',RAC),(Io('{{eval:k^2}}',PI),'Racine oubliée',"$x^2>{{eval:k^2}}$ : compare $x$ à ${{k}}$ et à $-{{k}}$.")),
  ["$x^2-{{eval:k^2}}=(x-{{k}})(x+{{k}})$ a pour racines $-{{k}}$ et ${{k}}$.","Il est strictement positif à l'extérieur des racines."],H12,{'k':3})])
H12c="Écris une condition par logarithme et par dénominateur, puis garde les $x$ qui vérifient toutes les conditions."
M(D,'O12c-definition-deux-conditions',T12%3,"Deux conditions à réunir.",LR,'TSPE-438',2,90,[
 dv('\\ln x+'+ln('{{b}}-x'),{'b':'2..9'},S(Io('0','{{b}}'),(Io('0',PI),'Condition oubliée',"Il faut aussi ${{b}}-x>0$."),(Io(MI,'{{b}}'),'Condition oubliée',"Il faut aussi $x>0$."),('[0;{{b}}]','Bornes gardées',C0)),
  ["Il faut $x>0$ et ${{b}}-x>0$, soit $x>0$ et $x<{{b}}$.","Les deux ensemble : $D=\\left]0\\,;{{b}}\\right[$."],H12c,{'b':4}),
 dv(ln('x{{eval:-a;+}}')+'-'+ln('x{{eval:-b;+}}'),{'a':'-6..6','b':'-6..6'},S(Io('{{eval:max(a,b)}}',PI),(Io('{{eval:min(a,b)}}',PI),'Condition oubliée',"Les deux logarithmes doivent exister : garde la condition la plus forte."),(Io('{{eval:min(a,b)}}','{{eval:max(a,b)}}'),'Conditions mal réunies',"Cherche les $x$ plus grands que ${{a}}$ et aussi plus grands que ${{b}}$."),('[{{eval:max(a,b)}};+\\infty[','Borne gardée',C0)),
  ["Il faut $x>{{a}}$ et $x>{{b}}$.","Les deux ensemble : $x>{{eval:max(a,b)}}$."],H12c,{'a':2,'b':-3},['a != b','a != 0','b != 0']),
 dv(fr(ln('x+{{a}}'),'x-{{b}}'),{'a':'1..6','b':'1..6'},S(']-{{a}};{{b}}[\\cup]{{b}};+\\infty[',(Io('-{{a}}',PI),'Dénominateur oublié',"Le dénominateur ne doit pas être nul : exclus ${{b}}$."),(Io('{{b}}',PI),'Intervalle oublié',"Entre $-{{a}}$ et ${{b}}$, le logarithme existe et le dénominateur n'est pas nul."),(R+'\\setminus\\{ {{b}} \\}','Condition du ln oubliée',"Il faut aussi $x+{{a}}>0$.")),
  ["Il faut $x+{{a}}>0$ et $x-{{b}}\\ne0$, soit $x>-{{a}}$ et $x\\ne {{b}}$.","On retire ${{b}}$ de $\\left]-{{a}}\\,;+\\infty\\right[$."],H12c,{'a':2,'b':3}),
 dv(fr('{{k}}','\\ln x'),{'k':'1..9'},S(Io('0','1')+'\\cup'+Io('1',PI),(Io('0',PI),'Dénominateur oublié',"$\\ln 1=0$ : le dénominateur s'annule pour $x=1$."),(Io('1',PI),'Intervalle oublié',"Entre $0$ et $1$, $\\ln x$ existe et n'est pas nul."),(R+'\\setminus\\{ 1 \\}','Condition du ln oubliée',"Il faut aussi $x>0$.")),
  ["Il faut $x>0$ et $\\ln x\\ne0$, soit $x>0$ et $x\\ne1$.","$D=\\left]0\\,;1\\right[\\cup\\left]1\\,;+\\infty\\right[$."],H12c,{'k':3})])
# O13
def cb(expr,desc,ind='',t='petite',x='-4 ; 6',y='-5 ; 5'): return ('```courbe\nx: %s\ny: %s\ngrille: 1 ; 1\nf(x) = %s   bleu\ntaille: %s\ndescription: %s\n```'%(x,y,expr,t,desc)).replace('\n','\n'+ind)
def ch4(l): return '````choix\n'+'\n'.join('- '+cb(a,b,'  ') for a,b in l)+'\n````'
H13="Cherche où la courbe s'approche d'une droite verticale, puis par quel point simple elle passe : $\\ln 1=0$."
vk="{{if:k>0|vers le haut|vers le bas}}"
F13=[
 (['\\ln x{{k;+}}','\\ln x{{eval:-k;+}}',ln('x{{k;+}}'),ln('x{{eval:-k;+}}')],
  [('ln(x){{k;+}}',"Courbe croissante, définie pour x > 0, qui passe par le point (1 ; {{k}})."),('ln(x){{eval:-k;+}}',"Courbe croissante, définie pour x > 0, qui passe par le point (1 ; {{eval:-k}})."),('ln(x{{k;+}})',"Courbe croissante, définie pour x > {{eval:-k}}, qui coupe l'axe des abscisses en {{eval:1-k}}."),('ln(x{{eval:-k;+}})',"Courbe croissante, définie pour x > {{k}}, qui coupe l'axe des abscisses en {{eval:1+k}}.")],
  {'k':'2|3|-2|-3'},{'k':2},["$f$ existe pour $x>0$ et $f(1)=\\ln 1{{k;+}}={{k}}$.","La courbe s'approche de l'axe des ordonnées et passe par le point $(1\\,;{{k}})$."],
  [('1','Signe de k',"Pour $x=1$, $\\ln x=0$ : la courbe passe par $(1\\,;{{k}})$."),('2','k dans le logarithme',"${{k}}$ est ajouté au logarithme : la courbe se déplace verticalement, pas horizontalement."),('3','k dans le logarithme',"${{k}}$ est ajouté au logarithme : la courbe se déplace verticalement, pas horizontalement.")]),
 ([ln('x{{eval:-a;+}}'),ln('x{{a;+}}'),'\\ln x{{a;+}}','\\ln x{{eval:-a;+}}'],
  [('ln(x{{eval:-a;+}})',"Courbe croissante, définie pour x > {{a}}, qui coupe l'axe des abscisses en {{eval:1+a}}."),('ln(x{{a;+}})',"Courbe croissante, définie pour x > {{eval:-a}}, qui coupe l'axe des abscisses en {{eval:1-a}}."),('ln(x){{a;+}}',"Courbe croissante, définie pour x > 0, qui passe par le point (1 ; {{a}})."),('ln(x){{eval:-a;+}}',"Courbe croissante, définie pour x > 0, qui passe par le point (1 ; {{eval:-a}}).")],
  {'a':'2|3|-2|-3'},{'a':2},["$f$ existe pour $x>{{a}}$ et $f({{eval:1+a}})=\\ln 1=0$.","La courbe s'approche de la droite d'équation $x={{a}}$ et passe par le point $({{eval:1+a}}\\,;0)$."],
  [('1','Sens du décalage',"$x{{eval:-a;+}}>0$ donne $x>{{a}}$ : la courbe commence à droite de ${{a}}$."),('2','Décalage vertical',"${{eval:-a}}$ est dans le logarithme : la courbe se déplace horizontalement, pas verticalement."),('3','Décalage vertical',"${{eval:-a}}$ est dans le logarithme : la courbe se déplace horizontalement, pas verticalement.")]),
 (['-\\ln x','\\ln x',ln('-x'),ex('-x')],
  [('-ln(x)',"Courbe décroissante, définie pour x > 0, qui passe par le point (1 ; 0)."),('ln(x)',"Courbe croissante, définie pour x > 0, qui passe par le point (1 ; 0)."),('ln(-x)',"Courbe décroissante, définie pour x < 0, qui passe par le point (-1 ; 0)."),('exp(-x)',"Courbe décroissante, définie pour tout x, qui passe par le point (0 ; 1).")],
  {'z':'1'},{'z':1},["$f$ existe pour $x>0$, et $f(1)=0$.","Le signe moins change le sens de variation : la courbe est décroissante."],
  [('1','Signe oublié',"Le signe moins change le sens de variation."),('2','Signe dans le logarithme',"Le signe moins est devant le logarithme, pas dedans : il faut toujours $x>0$."),('3','Exponentielle',"Cette courbe existe aussi pour $x<0$ : c'est celle d'une exponentielle.")]),
 (['{{m}}\\ln x','-{{m}}\\ln x','\\ln x+{{m}}',ln('x+{{m}}')],
  [('{{m}}*ln(x)',"Courbe croissante, définie pour x > 0, qui passe par les points (1 ; 0) et (e ; {{m}})."),('-{{m}}*ln(x)',"Courbe décroissante, définie pour x > 0, qui passe par les points (1 ; 0) et (e ; -{{m}})."),('ln(x)+{{m}}',"Courbe croissante, définie pour x > 0, qui passe par le point (1 ; {{m}})."),('ln(x+{{m}})',"Courbe croissante, définie pour x > -{{m}}, qui coupe l'axe des abscisses en {{eval:1-m}}.")],
  {'m':'2|3'},{'m':2},["$f$ existe pour $x>0$, et $f(1)={{m}}\\ln 1=0$.","${{m}}>0$ : la courbe est croissante, comme celle de $\\ln$, mais elle monte plus vite."],
  [('1','Signe',"${{m}}$ est positif : la courbe est croissante, comme celle de $\\ln$."),('2','Somme au lieu de produit',"${{m}}\\ln 1=0$ : la courbe passe par $(1\\,;0)$."),('3','Nombre dans le logarithme',"${{m}}$ multiplie le logarithme : il faut toujours $x>0$.")])]
M(D,'O13a-de-l-expression-a-la-courbe',"Reconnaître une courbe avec ln : de l'expression à la courbe","Quatre courbes au choix.",LC,'TSPE-594',2,60,[
 V("La courbe de la fonction $f$ définie par $f(x)="+f[0]+"$ est :\n\n"+ch4(c),vs,[B('0',*er)],st,H13,dr) for f,c,vs,dr,st,er in F13])
M(D,'O13b-de-la-courbe-a-l-expression',"Reconnaître une courbe avec ln : de la courbe à l'expression","Quatre expressions au choix.",LC,'TSPE-594',2,60,[
 V("Voici la courbe d'une fonction $f$.\n\n"+cb(*c[0],t='moyenne')+"\n\nL'expression de $f(x)$ est :\n\n"+choix(['$'+x+'$' for x in f]),vs,[B('0',*er)],st,H13,dr) for f,c,vs,dr,st,er in F13])
# O14
H14="Les courbes de $\\exp$ et de $\\ln$ sont symétriques par rapport à la droite d'équation $y=x$ : les coordonnées s'échangent."
EC="La symétrie par rapport à la droite d'équation $y=x$ échange les deux coordonnées."
def pt(dep,cd,vers,s,x,y,vs,dr,ex_x,ex_y): return V("Le point $A\\left("+x+"\\,;"+y+"\\right)$ est sur la courbe de la fonction $\\"+dep+"$.\n\nSon symétrique $B$ par rapport à la droite d'équation $y=x$ est sur la courbe de la fonction $\\"+vers+"$.\n\nLes coordonnées de $B$ sont $x_B=?$ et $y_B=?$.",vs,[B(y,(x,'Coordonnées non échangées',EC),*ex_x),B(x,(y,'Coordonnées non échangées',EC),*ex_y)],["Dans cette symétrie, l'abscisse et l'ordonnée s'échangent.","$B$ a pour coordonnées $\\left("+y+"\\,;"+x+"\\right)$."],H14,dr)
OPP='Opposé'; OP_="C'est la symétrie par rapport à la droite d'équation $y=x$, pas par rapport à un axe : aucun signe ne change."
M(D,'O14a-point-symetrique',"Passer de la courbe de l'exponentielle à celle de ln : cas 1","Coordonnées du point symétrique.",LC,'TSPE-442',1,45,[
 pt('exp',0,'ln',0,'{{a}}',ex('{{a}}'),{'a':'2..6;±'},{'a':2},[],[('{{eval:-a}}',OPP,OP_)]),
 pt('exp',0,'ln',0,'\\ln {{k}}','{{k}}',{'k':'2..9'},{'k':3},[('-{{k}}',OPP,OP_)],[('-\\ln {{k}}',OPP,OP_)]),
 pt('ln',0,'exp',0,'{{k}}','\\ln {{k}}',{'k':'2..9'},{'k':5},[('-\\ln {{k}}',OPP,OP_)],[('-{{k}}',OPP,OP_)]),
 pt('ln',0,'exp',0,ex('{{a}}'),'{{a}}',{'a':'2..6;±'},{'a':3},[('{{eval:-a}}',OPP,OP_)],[])])
cbe=lambda y:"```courbe\nx: -2 ; 3\ny: 0 ; 8\ngrille: 0.5 ; 1\nf(x) = exp(x)   bleu\ntaille: grande\ndescription: Courbe de la fonction exponentielle, croissante, qui passe par le point (0 ; 1).\n```"
def app2(k): return '{{eval:round(e^%s)}}'%k
def app(k): return '{{eval:round(10*ln(%s))/10;d}}'%k
M(D,'O14b-lire-ln-sur-la-courbe',"Passer de la courbe de l'exponentielle à celle de ln : cas 2","Lire une valeur approchée de ln k sur la courbe de l'exponentielle.",LC,'TSPE-442',2,60,[
 V("Voici la courbe de la fonction exponentielle.\n\n"+cbe(0)+"\n\nPar lecture graphique, une valeur approchée de $\\ln {{k}}$ est $?$.",{'k':'2..7'},[B(app('k'),('{{k}}','Nombre recopié',"${{k}}$ se lit sur l'axe des ordonnées ; $\\ln {{k}}$ se lit sur l'axe des abscisses."),(app2('k'),'Image de k','Tu as calculé $'+ex('{{k}}')+'$. On cherche au contraire le nombre dont l\'exponentielle vaut ${{k}}$.'),precision={'type':'tolerance','mode':'absolute','tolerance':0.2})],
  ["$\\ln {{k}}$ est le nombre $x$ tel que $"+e+"^{x}={{k}}$ : c'est l'abscisse du point de la courbe d'ordonnée ${{k}}$.","On lit $\\ln {{k}}\\approx "+app('k')+"$."],"$\\ln {{k}}$ est le nombre $x$ tel que $"+e+"^{x}={{k}}$ : pars de l'axe des ordonnées.",{'k':3},justes=['1.1'])])
# O15
T15="Trouver la limite d'une fonction avec ln : cas %d"
def L(f,ou,ans,errs,vs,st,h,dr,cond=(),dom=R0): return V(soit(f,dom)+"\n\n"+lim(ou),vs,[B(ans,*errs)],st,h,dr,cond)
def op(c): return inf('-(%s)'%c)
l0="$\\displaystyle\\lim_{x\\to0}\\ln x=-\\infty$"; li="$\\displaystyle\\lim_{x\\to+\\infty}\\ln x=+\\infty$"
SL="$\\ln x$ tend vers $-\\infty$ en $0$, puis applique la règle des signes."; SLi="$\\ln x$ tend vers $+\\infty$ en $+\\infty$, puis applique la règle des signes."
H15="Commence par la limite de $\\ln x$ : $-\\infty$ en $0$, $+\\infty$ en $+\\infty$. Applique ensuite les règles sur les limites."
M(D,'O15a-limite-en-0',T15%1,"Opérations sur les limites, en 0.",LC,'TSPE-441',2,60,[
 L('{{b}}x{{c;+}}{{a;+}}\\ln x','0',op('a'),[(inf('a'),'Signe',SL),('{{c}}','ln x pris pour 0',"$\\ln x$ ne tend pas vers $0$ : c'est en $1$ que $\\ln$ s'annule.")],{'b':'2..5','c':'1..9;±','a':'2..5;±'},[l0+", donc ${{a}}\\ln x$ tend vers $"+op('a')+"$.","${{b}}x{{c;+}}$ tend vers ${{c}}$ : la limite est $"+op('a')+"$."],H15,{'b':2,'c':1,'a':3}),
 L('{{a}}\\ln x{{if:a>0|-|+}}'+fr('{{b}}','x'),'0',op('a'),[(inf('a'),'Signe',SL),('0','Compensation',"Les deux termes tendent vers le même infini : ils ne se compensent pas.")],{'a':'2..5;±','b':'1..9'},[l0+" et $\\displaystyle\\lim_{x\\to0}\\dfrac{ {{b}} }{x}=+\\infty$, avec $x>0$.","Les deux termes tendent vers $"+op('a')+"$ : la somme aussi."],H15,{'a':2,'b':3}),
 L(fr('{{a}}\\ln x{{b;+}}','x'),'0',op('a'),[(inf('a'),'Signe',SL),('0','Croissance comparée',"La croissance comparée donne la limite en $+\\infty$, pas en $0$ : ici, aucune indétermination.")],{'a':'2..5;±','b':'1..9;±'},["Le numérateur tend vers $"+op('a')+"$.","Le dénominateur tend vers $0$ en restant positif : le quotient tend vers $"+op('a')+"$."],H15,{'a':2,'b':3}),
 L('{{c}}{{if:a>0|+|-}}'+fr('{{eval:abs(a)}}','\\ln x'),'0','{{c}}',[(op('a'),'Inverse mal pris',"Quand le dénominateur tend vers $-\\infty$, le quotient tend vers $0$."),(inf('a'),'Inverse mal pris',"Quand le dénominateur tend vers $-\\infty$, le quotient tend vers $0$."),('{{eval:a+c}}','ln x pris pour 1',"$\\ln x$ tend vers $-\\infty$ en $0$ : cherche la limite du quotient.")],{'a':'2..5;±','c':'1..9'},[l0+", donc $\\dfrac{ {{a}} }{\\ln x}$ tend vers $0$.","La limite est ${{c}}$."],H15,{'a':2,'c':4},dom='sur $\\left]0\\,;1\\right[$')])
M(D,'O15b-limite-en-plus-infini',T15%2,"Opérations sur les limites, en +∞.",LC,'TSPE-441',2,60,[
 L('{{c}}{{b;+}}x{{a;+}}\\ln x','+\\infty',inf('a'),[(op('a'),'Signe',SLi),('{{c}}','ln x pris pour une constante',"$\\ln x$ tend vers $+\\infty$, lentement, mais sans limite finie.")],{'a':'2..5;±','m':'2..5','b':'eval:m*sign(a)','c':'1..9'},[li+", donc ${{a}}\\ln x$ tend vers $"+inf('a')+"$.","${{b}}x$ tend aussi vers $"+inf('a')+"$ : la somme tend vers $"+inf('a')+"$."],H15,{'a':2,'m':3,'c':1}),
 L('{{c}}{{if:a>0|+|-}}'+fr('{{eval:abs(a)}}','\\ln x'),'+\\infty','{{c}}',[(inf('a'),'Quotient mal pris',"Quand le dénominateur tend vers $+\\infty$, le quotient tend vers $0$."),('{{eval:a+c}}','ln x pris pour 1',"$\\ln x$ tend vers $+\\infty$ : cherche la limite du quotient.")],{'a':'2..5;±','c':'1..9'},[li+", donc $\\dfrac{ {{a}} }{\\ln x}$ tend vers $0$.","La limite est ${{c}}$."],H15,{'a':2,'c':4},dom='sur $\\left]1\\,;+\\infty\\right[$'),
 L('x\\left({{b}}{{a;+}}\\ln x\\right)','+\\infty',inf('a'),[(op('a'),'Signe',SLi),('0','Croissance comparée',"Les deux facteurs tendent vers l'infini : il n'y a pas d'indétermination.")],{'a':'2..5;±','b':'1..9'},["${{b}}{{a;+}}\\ln x$ tend vers $"+inf('a')+"$, et $x$ tend vers $+\\infty$.","Le produit tend vers $"+inf('a')+"$."],H15,{'a':-2,'b':3}),
 L('{{c}}-{{a}}\\left(\\ln x\\right)^2','+\\infty','-\\infty',[('+\\infty','Signe',"Le carré tend vers $+\\infty$, puis le signe moins change la limite."),('{{c}}','ln x pris pour 0',"$\\ln x$ tend vers $+\\infty$, son carré aussi.")],{'a':'2..5','c':'1..9'},["$\\left(\\ln x\\right)^2$ tend vers $+\\infty$, donc $-{{a}}\\left(\\ln x\\right)^2$ tend vers $-\\infty$.","La limite est $-\\infty$."],H15,{'a':2,'c':5})])
H15c="Trouve d'abord la limite de ce qui est dans le logarithme, puis compose : $\\ln X$ quand $X$ tend vers cette limite."
OL="C'est la limite de ce qui est dans le logarithme : il reste à appliquer $\\ln$."
q='{{eval:a/c}}'
M(D,'O15c-limite-d-un-logarithme-compose',T15%3,"Logarithme d'une fonction.",LC,'TSPE-441',2,75,[
 L(ln(fr('{{a}}x+{{b}}','{{c}}x+{{d}}')),'+\\infty',ln(q),[(q,'ln oublié',OL),(PI,'ln de l\'infini',"Le quotient ne tend pas vers $+\\infty$ : il tend vers le quotient des termes de plus haut degré."),('0','Limite 1 supposée',"Le quotient tend vers $"+q+"$, pas vers $1$.")],{'a':'2..9','b':'1..9','c':'2..9','d':'1..9'},["$\\dfrac{ {{a}}x+{{b}} }{ {{c}}x+{{d}} }$ tend vers $"+q+"$.","Par composition, la limite est $"+ln(q)+"$."],H15c,{'a':6,'b':1,'c':2,'d':3},['a != c','a*d != b*c']),
 L(ln('{{c}}+'+fr('{{a}}','x')),'+\\infty','{{if:c==1|0|\\ln {{c}}}}',[('{{c}}','ln oublié',OL),(PI,'ln de l\'infini',"$\\dfrac{ {{a}} }{x}$ tend vers $0$, pas vers $+\\infty$.")],{'a':'1..9','c':'1..5'},["${{c}}+\\dfrac{ {{a}} }{x}$ tend vers ${{c}}$.","Par composition, la limite est $\\ln {{c}}{{if:c==1|=0|}}$."],H15c,{'a':3,'c':1}),
 L(ln('x{{eval:-a;+}}'),'{{a}}','-\\infty',[('0','ln 0 = 0',"$\\ln 0$ n'existe pas : quand $X$ tend vers $0$, $\\ln X$ tend vers $-\\infty$."),(PI,'Signe',"Quand $X$ tend vers $0$ en restant positif, $\\ln X$ tend vers $-\\infty$.")],{'a':'1..9;±'},["Quand $x$ tend vers ${{a}}$, $x{{eval:-a;+}}$ tend vers $0$ en restant positif.","Par composition, la limite est $-\\infty$."],H15c,{'a':3},dom='sur $\\left]{{a}}\\,;+\\infty\\right[$'),
 L(ln(fr('{{a}}','x+{{b}}')),'+\\infty','-\\infty',[('0','ln oublié',OL),(PI,'Signe',"Le quotient tend vers $0$, donc son logarithme tend vers $-\\infty$.")],{'a':'1..9','b':'1..9'},["$\\dfrac{ {{a}} }{x+{{b}}}$ tend vers $0$ en restant positif.","Par composition, la limite est $-\\infty$."],H15c,{'a':3,'b':1}),
 L(ln('{{a}}x^2+{{b}}'),'-\\infty',PI,[(MI,'Signe',"$x^2$ tend vers $+\\infty$, même quand $x$ tend vers $-\\infty$."),('0','ln de l\'infini',"Quand $X$ tend vers $+\\infty$, $\\ln X$ tend vers $+\\infty$.")],{'a':'2..5','b':'1..9'},["${{a}}x^2+{{b}}$ tend vers $+\\infty$.","Par composition, la limite est $+\\infty$."],H15c,{'a':2,'b':1},dom='sur $\\mathbb{R}$')],LIBRE)
# O16
T16="Trouver la limite d'une fonction avec ln et des puissances de x : cas %d"
xn=' {{if:n==1|x|x^{ {{n}} }}}'
CC="Par croissance comparée, une puissance de $x$ l'emporte sur $\\ln x$."
H16="C'est une forme indéterminée : par croissance comparée, une puissance de $x$ l'emporte sur $\\ln x$."
M(D,'O16a-quotient-en-plus-infini',T16%1,"Quotient, en +∞.",'Limites de fonctions > croissances comparées','TSPE-443',2,60,[
 L('{{c}}{{k;+}}'+fr('\\ln x',xn),'+\\infty','{{c}}',[(inf('k'),'Logarithme qui gagne',CC),('{{eval:c+k}}','Quotient pris pour 1',"Le quotient ne tend pas vers $1$. "+CC)],{'k':'2..9;±','n':'1..3','c':'1..9'},["$\\displaystyle\\lim_{x\\to+\\infty}\\dfrac{\\ln x}{"+xn+"}=0$, par croissance comparée.","La limite est ${{c}}$."],H16,{'k':3,'n':2,'c':5}),
 L(fr('{{a}}\\ln x{{b;+}}',xn),'+\\infty','0',[(inf('a'),'Logarithme qui gagne',CC),('{{a}}','Quotient pris pour 1',"$\\dfrac{\\ln x}{"+xn+"}$ ne tend pas vers $1$. "+CC)],{'a':'2..9;±','b':'2..9;±','n':'1..3'},["$f(x)={{a}}\\times\\dfrac{\\ln x}{"+xn+"}{{b;+}}\\times\\dfrac{1}{"+xn+"}$.","Les deux termes tendent vers $0$ : la limite est $0$."],H16,{'a':2,'b':3,'n':1}),
 L(fr('{{a}}x{{b;+}}\\ln x','{{c}}x'),'+\\infty','{{eval:a/c}}',[(PI,'Indétermination non levée',"Divise le numérateur par $x$ : $\\dfrac{\\ln x}{x}$ tend vers $0$."),('{{eval:(a+b)/c}}','Quotient pris pour 1',"$\\dfrac{\\ln x}{x}$ ne tend pas vers $1$. "+CC),('0','Dénominateur qui gagne',"Le numérateur contient ${{a}}x$, du même ordre que le dénominateur.")],{'a':'2..9','b':'2..9;±','c':'2..5'},["$f(x)="+'{{eval:a/c}}'+"{{if:b>0|+|-}}\\dfrac{ {{eval:abs(b)}} }{ {{c}} }\\times\\dfrac{\\ln x}{x}$, et $\\dfrac{\\ln x}{x}$ tend vers $0$.","La limite est ${{eval:a/c}}$."],H16,{'a':6,'b':2,'c':3},['a+b != 0','a != c'])])
CC0="En $0$, par croissance comparée, une puissance de $x$ l'emporte sur $\\ln x$ : le produit tend vers $0$."
M(D,'O16b-produit-en-0',T16%2,"Produit, en 0.",'Limites de fonctions > croissances comparées','TSPE-443',2,60,[
 L('{{k}}'+xn+'\\ln x{{c;+}}','0','{{c}}',[(op('k'),'Logarithme qui gagne',CC0),(inf('k'),'Signe et logarithme',CC0)],{'k':'2..9;±','n':'1..3','c':'1..9;±'},["$\\displaystyle\\lim_{x\\to0}"+xn+"\\ln x=0$, par croissance comparée.","La limite est ${{c}}$."],H16,{'k':3,'n':2,'c':5}),
 L(xn+'\\left({{a}}\\ln x{{b;+}}\\right)','0','0',[(op('a'),'Logarithme qui gagne',CC0),('{{b}}','Facteur oublié',"${{b}}$ est aussi multiplié par $"+xn+"$, qui tend vers $0$.")],{'a':'2..9;±','b':'1..9;±','n':'1..3'},["On développe : $f(x)={{a}}"+xn+"\\ln x{{if:b==1|+|{{if:b==-1|-|{{b;+}}}}}}"+xn+"$.","Les deux termes tendent vers $0$ : la limite est $0$."],H16,{'a':2,'b':3,'n':1}),
 L('\\left(x+{{b}}\\right)\\ln x','0','-\\infty',[('0','Croissance comparée de trop',"$x+{{b}}$ ne tend pas vers $0$, mais vers ${{b}}$ : ce n'est pas une forme indéterminée."),(PI,'Signe',"$\\ln x$ tend vers $-\\infty$ en $0$.")],{'b':'1..9'},["$x+{{b}}$ tend vers ${{b}}$, et $\\ln x$ tend vers $-\\infty$.","${{b}}>0$ : le produit tend vers $-\\infty$."],"Cherche la limite de chaque facteur : est-ce vraiment une forme indéterminée ?",{'b':2})])
H16c="C'est une forme indéterminée : factorise par la puissance de $x$, puis utilise $\\dfrac{\\ln x}{x^{n}}\\to0$."
M(D,'O16c-difference-en-plus-infini',T16%3,"Différence, en +∞.",'Limites de fonctions > croissances comparées','TSPE-443',2,75,[
 L('{{a}}'+xn+'-{{k}}\\ln x','+\\infty',PI,[(MI,'Logarithme qui gagne',CC),('0','Compensation',"Les deux termes ne se compensent pas. "+CC)],{'a':'2..9','n':'1..3','k':'2..9'},["$f(x)="+xn+"\\left({{a}}-{{k}}\\times\\dfrac{\\ln x}{"+xn+"}\\right)$.","La parenthèse tend vers ${{a}}>0$ : la limite est $+\\infty$."],H16c,{'a':2,'n':1,'k':5}),
 L('{{k}}\\ln x-{{a}}'+xn+'{{c;+}}','+\\infty',MI,[(PI,'Logarithme qui gagne',CC),('{{c}}','Compensation',"Les deux premiers termes ne se compensent pas. "+CC)],{'a':'2..9','n':'1..3','k':'2..9','c':'1..9;±'},["$f(x)="+xn+"\\left({{k}}\\times\\dfrac{\\ln x}{"+xn+"}-{{a}}\\right){{c;+}}$.","La parenthèse tend vers $-{{a}}<0$ : la limite est $-\\infty$."],H16c,{'a':2,'n':1,'k':5,'c':3}),
 L('x^2-{{b}}x-{{k}}\\ln x','+\\infty',PI,[(MI,'Termes négatifs',"Factorise par $x^2$ : le terme de plus haut degré l'emporte."),('0','Compensation',"Les termes ne se compensent pas. "+CC)],{'b':'2..9','k':'2..9'},["$f(x)=x^2\\left(1-\\dfrac{ {{b}} }{x}-{{k}}\\times\\dfrac{\\ln x}{x^2}\\right)$.","La parenthèse tend vers $1$ : la limite est $+\\infty$."],H16c,{'b':3,'k':5})])

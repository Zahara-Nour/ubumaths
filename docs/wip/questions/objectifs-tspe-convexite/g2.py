from lib import *
D='tspe-objectifs-convexite-etudier'
P7="Étudier le signe de la dérivée d'une fonction composée : cas %d"
C7="Complète le tableau de signes de $f'(x)$."
opp=lambda r:('{{eval:-%s}}'%r,'Signe',"Résous l'équation $f'(x)=0$ : attention au signe.")
ordr=lambda r:('{{%s}}'%r,'Ordre',"Les valeurs de $x$ se rangent dans l'ordre croissant.")
def s1(r,a): return tab('-inf, ?{{%s}}, +inf'%r,[("f'(x)",['-inf,{{%s}}: ?'%r+s_('-(%s)'%a),'{{%s}}: z'%r,'{{%s}},+inf: ?'%r+s_(a)])])
inv=lambda c:"{{if:%s>0|négatif avant ${{r}}$, positif après|positif avant ${{r}}$, négatif après}}"%c
H7="Calcule $f'(x)$ avec la formule de la composée, puis cherche quels facteurs sont toujours positifs."
M(D,'O7a-signe-derivee-selon-u-prime',P7%1,"Seul le signe de u′ compte.",VE,'TSPE-416',2,120,[
 soitT(ex('{{eval:w*x^2-2*w*r*x+c}}'),SR,C7,s1('r','w'),[E(opp('r')),E0,E0],{**X,'w':'1..3;±','r':'1..5;±','c':'1..6;±'},{'w':-2,'r':3,'c':1},['3','+','-'],
  ["$f'(x)=\\left({{eval:2*w*x-2*w*r}}\\right)"+ex('{{eval:w*x^2-2*w*r*x+c}}')+"$.","Une exponentielle est toujours strictement positive : $f'(x)$ est du signe de ${{eval:2*w*x-2*w*r}}$, "+inv('w')+"."],H7,extra=[('signes inversés',['3','-','+'])]),
 soitT('\\sqrt{ {{eval:x^2-2*r*x+r^2+h}} }',SR,C7,s1('r','1'),[E(opp('r')),E0,E0],{**X,'r':'1..5;±','h':'1..9'},{'r':-2,'h':3},['-2','-','+'],
  ["$f'(x)="+fr('{{eval:2*x-2*r}}','2\\sqrt{ {{eval:x^2-2*r*x+r^2+h}} }')+"$.","Une racine carrée non nulle est strictement positive : $f'(x)$ est du signe de ${{eval:2*x-2*r}}$, négatif avant ${{r}}$, positif après."],H7),
 soitT(ex('{{eval:w*x^3-3*w*r^2*x}}'),SR,C7,tab('-inf, ?-{{r}}, ?{{r}}, +inf',[("f'(x)",['-inf,-{{r}}: ?'+s_('w'),'-{{r}}: z','-{{r}},{{r}}: ?'+s_('-w'),'{{r}}: z','{{r}},+inf: ?'+s_('w')])]),
  [E(ordr('r')),E(('{{eval:r^2}}','Racine oubliée',"Résous $x^2={{eval:r^2}}$.")),E0,E0,E0],{**X,'w':'1|-1','r':'2..4'},{'w':1,'r':2},['-2','2','+','-','+'],
  ["$f'(x)=\\left({{eval:3*w*x^2-3*w*r^2}}\\right)"+ex('{{eval:w*x^3-3*w*r^2*x}}')+"$.","Une exponentielle est toujours strictement positive : $f'(x)$ est du signe du trinôme ${{eval:3*w*x^2-3*w*r^2}}$, qui s'annule en $-{{r}}$ et en ${{r}}$."],H7)])
U2='{{eval:x^2-(p+q)*x+p*q}}'
M(D,'O7b-signe-derivee-selon-u-aussi',P7%2,"Le signe de u compte aussi.",VE,'TSPE-416',3,180,[
 soitT('\\left('+U2+'\\right)^2',SR,C7,tab('-inf, ?{{p}}, ?{{m}}, ?{{q}}, +inf',[("f'(x)",['-inf,{{p}}: ?-','{{p}}: z','{{p}},{{m}}: ?+','{{m}}: z','{{m}},{{q}}: ?-','{{q}}: z','{{q}},+inf: ?+'])]),
  [E(ordr('q')),E(('{{eval:p+q}}','Milieu',"Le facteur $u'(x)$ s'annule au milieu de ${{p}}$ et ${{q}}$ : divise la somme par $2$.")),E(ordr('p')),E0,E0,E0,E0],{**X,'d':'1..3','m':'-3..3','p':'eval:m-d','q':'eval:m+d'},{'m':1,'d':2},['-1','1','3','-','+','-','+'],
  ["$f=u^2$ avec $u(x)="+U2+"$, donc $f'(x)=2\\left({{eval:2*x-(p+q)}}\\right)\\left("+U2+"\\right)$.","${{eval:2*x-(p+q)}}$ s'annule en ${{m}}$ ; $"+U2+"$ s'annule en ${{p}}$ et en ${{q}}$, et il est négatif entre les deux.","On termine par la règle des signes."],"Dans $2\\,u'(x)\\,u(x)$, aucun des deux facteurs n'est de signe constant : étudie-les tous les deux.",['m != 0','p != 0','q != 0']),
 soitT('\\left({{eval:a*x-a*r}}\\right)^4',SR,C7,s1('r','1'),[E(opp('r')),E0,E0],{**X,'a':'2..5;±','r':'1..5;±'},{'a':-2,'r':3},['3','-','+'],
  ["$f=u^4$ avec $u(x)={{eval:a*x-a*r}}$, donc $f'(x)=4\\times{{a;()}}\\times\\left({{eval:a*x-a*r}}\\right)^3$, soit $f'(x)={{eval:4*a}}\\left({{eval:a*x-a*r}}\\right)^3$.","$\\left({{eval:a*x-a*r}}\\right)^3$ a le signe de ${{eval:a*x-a*r}}$, {{if:a>0|négatif avant ${{r}}$, positif après|positif avant ${{r}}$, négatif après}}. On multiplie par ${{eval:4*a}}$, qui est {{if:a>0|positif|négatif}}."],"Un cube a le même signe que le nombre élevé au cube. N'oublie pas le facteur $u'(x)$.",extra=[('signes inversés',['3','+','-'])])])
# O8 : f(x)=(kc x - c(kz+1)) e^{kx}, f' = c k^2 (x-z) e^{kx}, f(z) = -c e^{kz}
F8='\\left({{eval:k*c*x-c*(k*z+1)}}\\right)'+ex('{{k}}x')
D8="$f'(x)={{eval:k*c}}"+ex('{{k}}x')+"{{k;+}}"+F8+"$, soit $f'(x)=\\left({{eval:c*k^2*x-c*k^2*z}}\\right)"+ex('{{k}}x')+"$, du signe de ${{eval:c*k^2*x-c*k^2*z}}$, qui s'annule en ${{z}}$."
zf=('{{eval:z+1/k}}','Zéro de f',"C'est la valeur qui annule $f(x)$ : cherche celle qui annule $f'(x)$.")
ez=('{{eval:-c}}','Exponentielle oubliée',"Multiplie par l'exponentielle : $"+ex('{{eval:k*z}}')+"$.")
sg=['-inf,{{z}}: ?'+s_('-c'),'{{z}}: z','{{z}},+inf: ?'+s_('c')]
vz='{{z}}: ?{{eval:-c}}'+ex('{{eval:k*z}}')+', '+bt('c')
FL=['-inf,{{z}}: ?flèche','{{z}},+inf: ?flèche']
M(D,'O8a-variations-produit-exponentielle',"Dresser le tableau de variations d'une fonction composée","Fonction de la forme (ax + b)e^(kx).",VE,'TSPE-416',3,210,[
 soitT(F8,SR,"Étudie le signe de $f'(x)$, puis complète le tableau de variations de $f$.",tab('-inf, ?{{z}}, +inf',[("f'(x)",sg)],[vz]+FL),
  [E(zf,opp('z')),E0,E0,E0,E(ez),E0],{**X,'k':'-3|-2|2|3','c':'2..4;±','z':'1..3;±'},{'k':-2,'c':3,'z':1},['1','-','+',DN,'-3'+e+'^{-2}',UP],[D8],
  "Dérive le produit et factorise par l'exponentielle : que vaut le signe de l'autre facteur ?",extra=[('variations inversées',['1','+','-',UP,'-3'+e+'^{-2}',DN])])])
# O9
P9="Dresser un tableau de variations complet d'une fonction composée : cas %d"
C9="Complète son tableau de variations, limites comprises."
H9="Dérive $f$, étudie le signe de $f'(x)$, puis cherche les limites."
pos=(MI,"Limite de l'exposant","C'est la limite de l'exposant : une exponentielle est toujours positive.")
aut=lambda c:('{{if:%s>0|0|+\\infty}}'%c,'Signe',"Cherche d'abord la limite de l'exposant, puis compose avec l'exponentielle.")
U9='{{eval:w*x^2-2*w*r*x+w*r^2+t}}'
l9='{{if:w>0|+inf|0}}'
M(D,'O9a-tableau-complet-exponentielle-trinome',P9%1,"Exponentielle d'un trinôme.",'Limites de fonctions','TSPE-415',3,240,[
 soitT(ex(U9),SR,C9,tab('-inf, ?{{r}}, +inf',[("f'(x)",['-inf,{{r}}: ?'+s_('-w'),'{{r}}: z','{{r}},+inf: ?'+s_('w')])],['-inf: ?'+l9+', '+tb('w'),'{{r}}: ?'+ex('{{t}}')+', '+bt('w'),'+inf: ?'+l9+', '+tb('w'),'-inf,{{r}}: ?flèche','{{r}},+inf: ?flèche']),
  [E(opp('r')),E0,E0,E(pos,aut('w')),E0,E(('{{t}}','Exponentielle oubliée',"C'est la valeur de l'exposant en ${{r}}$ : prends son exponentielle.")),E0,E(pos,aut('w'))],
  {**X,'w':'1|-1','r':'1..4;±','t':'-3|-2|2|3|4'},{'w':-1,'r':2,'t':3},['2','+','-','0',UP,e+'^{3}',DN,'0'],
  ["$f'(x)=\\left({{eval:2*w*x-2*w*r}}\\right)"+ex(U9)+"$, du signe de ${{eval:2*w*x-2*w*r}}$, qui s'annule en ${{r}}$. L'exposant vaut alors ${{t}}$.","En $-\\infty$ comme en $+\\infty$, l'exposant tend vers ${{if:w>0|+\\infty|-\\infty}}$, donc $f(x)$ tend vers ${{if:w>0|+\\infty|0}}$."],H9,['w*r^2+t != 0'])])
K9={'j':'2..3','k':'eval:-j'}
cc=lambda a,m:(a,'Puissance qui gagne',"En $+\\infty$, c'est une forme $\\infty\\times0$ : l'exponentielle l'emporte.")
M(D,'O9b-tableau-complet-produit',P9%2,"Produit avec une exponentielle, croissances comparées.",'Limites de fonctions','TSPE-415',3,270,[
 soitT(F8,SR,C9,tab('-inf, ?{{z}}, +inf',[("f'(x)",sg)],['-inf: ?'+i_('c')+', '+tb('c'),vz,'+inf: ?0, '+tb('c')]+FL),
  [E(zf,opp('z')),E0,E0,E(('{{if:c>0|-\\infty|+\\infty}}','Signe',"En $-\\infty$, l'exponentielle tend vers $+\\infty$ : regarde le signe de l'autre facteur."),('0','Limites échangées',"C'est en $+\\infty$ que l'exponentielle tend vers $0$.")),E0,E(ez),E0,E(cc('{{if:c>0|-\\infty|+\\infty}}',0))],
  {**X,**K9,'c':'2..4;±','z':'1..3;±'},{'j':2,'c':3,'z':1},['1','-','+',PI,DN,'-3'+e+'^{-2}',UP,'0'],
  [D8,"En $-\\infty$, $"+ex('{{k}}x')+"$ tend vers $+\\infty$ et l'autre facteur vers ${{if:c>0|+\\infty|-\\infty}}$ : $f(x)$ tend vers ${{if:c>0|+\\infty|-\\infty}}$.","En $+\\infty$, par croissances comparées, $f(x)$ tend vers $0$."],H9),
 soitT('{{c}}x^2'+ex('{{if:j==1|-x|-2x}}'),SR,C9,tab('-inf, ?0, ?{{z}}, +inf',[("f'(x)",['-inf,0: ?-','0: z','0,{{z}}: ?+','{{z}}: z','{{z}},+inf: ?-'])],['-inf: ?+inf, top','0: ?0, bottom','{{z}}: ?{{y}}'+ex('-2')+', top','+inf: ?0, bottom','-inf,0: ?flèche','0,{{z}}: ?flèche','{{z}},+inf: ?flèche']),
  [E(('{{z}}','Ordre',"Les valeurs de $x$ se rangent dans l'ordre croissant.")),E(('{{eval:-z}}','Signe',"Résous l'équation $f'(x)=0$ : attention au signe.")),E0,E0,E0,E((MI,'Signe',"$x^2$ est toujours positif."),('0','Limites échangées',"C'est en $+\\infty$ que l'exponentielle tend vers $0$.")),E0,E(('{{c}}','Facteur x² oublié',"$x^2$ vaut $0$ quand $x$ vaut $0$ : le produit est nul.")),E0,E(('{{y}}','Exponentielle oubliée',"Multiplie par l'exponentielle : $"+ex('-2')+"$.")),E0,E(cc(PI,0))],
  {'j':'1|2','n':'2..4','c':'eval:n*j^2','z':'eval:2/j','y':'eval:4*n'},{'j':2,'n':2},['0','1','-','+','-',PI,DN,'0',UP,'8'+e+'^{-2}',DN,'0'],
  ["$f'(x)={{eval:2*c}}x"+ex('{{if:j==1|-x|-2x}}')+"-{{eval:c*j}}x^2"+ex('{{if:j==1|-x|-2x}}')+"$, soit $f'(x)={{c}}x\\left(2-{{if:j==1|x|2x}}\\right)"+ex('{{if:j==1|-x|-2x}}')+"$, du signe de $x\\left(2-{{if:j==1|x|2x}}\\right)$, qui s'annule en $0$ et en ${{z}}$.","En $-\\infty$, les deux facteurs tendent vers $+\\infty$. En $+\\infty$, par croissances comparées, $f(x)$ tend vers $0$."],H9)])
def mono(exp,s,g,d,bl,vs,dr,j,st,cond=()):
    return soitT(exp,SR,C9,tab('-inf, +inf',[("f'(x)",['-inf,+inf: ?'+s_(s)])],['-inf: ?'+g+', '+bt(s),'+inf: ?'+d+', '+tb(s),'-inf,+inf: ?flèche']),bl,vs,dr,j,st,H9,cond)
Q1='1+{{b}}'+ex('-x'); Q2=e+'^{x}+{{d}}'
M(D,'O9c-tableau-complet-monotone',P9%3,"Fonction monotone à limites finies.",'Limites de fonctions','TSPE-415',3,210,[
 mono(fr('{{a}}',Q1),'a','0','{{a}}',[E0,E(('{{a}}','Côtés échangés',"C'est la limite en $+\\infty$ : en $-\\infty$, $"+ex('-x')+"$ tend vers $+\\infty$."),('{{if:a>0|-\\infty|+\\infty}}','Quotient',"C'est le dénominateur qui a une limite infinie, pas le quotient.")),E0,E(('0','Côtés échangés',"C'est la limite en $-\\infty$ : en $+\\infty$, $"+ex('-x')+"$ tend vers $0$."),('{{eval:a/(1+b)}}','Valeur en 0',"C'est $f(0)$ : en $+\\infty$, $"+ex('-x')+"$ tend vers $0$."))],
  {'a':'2..9;±','b':'2..9'},{'a':6,'b':2},['+','0',UP,'6'],
  ["$f'(x)="+fr('{{eval:a*b}}'+ex('-x'),'\\left('+Q1+'\\right)^2')+"$, toujours {{if:a>0|positif|négatif}}.","En $-\\infty$, $"+ex('-x')+"$ tend vers $+\\infty$, donc $f(x)$ tend vers $0$. En $+\\infty$, $"+ex('-x')+"$ tend vers $0$, donc $f(x)$ tend vers ${{a}}$."]),
 mono(fr('{{a}}',Q2),'-a','{{m}}','0',[E0,E(('0','Côtés échangés',"C'est la limite en $+\\infty$ : en $-\\infty$, $"+e+"^{x}$ tend vers $0$."),('{{a}}','Dénominateur oublié',"Le dénominateur tend vers ${{d}}$ : il faut diviser.")),E0,E(('{{m}}','Côtés échangés',"C'est la limite en $-\\infty$ : en $+\\infty$, $"+e+"^{x}$ tend vers $+\\infty$."))],
  {'m':'2..5;±','d':'2..5','a':'eval:m*d'},{'m':3,'d':2},['-','3',DN,'0'],
  ["$f'(x)="+fr('{{eval:-a}}'+e+'^{x}','\\left('+Q2+'\\right)^2')+"$, toujours {{if:a>0|négatif|positif}}.","En $-\\infty$, $"+e+"^{x}$ tend vers $0$, donc $f(x)$ tend vers ${{m}}$, quotient de ${{a}}$ par ${{d}}$. En $+\\infty$, $"+e+"^{x}$ tend vers $+\\infty$, donc $f(x)$ tend vers $0$."])])
# O10
def gsig(d): return "La fonction $g$ est :\n\n"+choix(["strictement {{if:%s>0|positive|négative}} "%d[0]+d[1],"strictement {{if:%s>0|négative|positive}} "%d[0]+d[1],"tantôt positive, tantôt négative "+d[1]])
def fvar(c,I): return "La fonction $f$ est :\n\n"+choix(["strictement {{if:%s>0|croissante|décroissante}} "%c+I,"strictement {{if:%s>0|décroissante|croissante}} "%c+I,"croissante puis décroissante, ou l'inverse, "+I])
bg=lambda m:B('0',('1','Signe',m),('2','Changement de signe',"Compare la valeur extrême de $g$ avec $0$ : $g(x)$ peut-il changer de signe ?"))
bf=B('0',('1','Sens',"Regarde le signe de $f'(x)$ : positif, $f$ croît ; négatif, $f$ décroît."),('2','Dérivée de signe constant',"$f'(x)$ garde le même signe : $f$ ne change pas de sens de variation."))
IR='sur $\\mathbb{R}$'; I0=R0
P10="Trouver le signe d'une dérivée avec une fonction auxiliaire : cas %d"
H10="Compare la valeur extrême de $g$ avec $0$, puis regarde le facteur qui multiplie $g(x)$ dans $f'(x)$."
def aux(f,dd,fp,g,t,c,cf,vs,dr,st,m,cond=()):
    return V(soit(f,dd)+"\n\nOn a $f'(x)="+fp+"$, où $g(x)="+g+"$. Voici le tableau de variations de $g$.\n\n"+t+"\n\n"+gsig((c,dd))+"\n\n"+fvar(cf,dd),vs,[bg(m),bf],st,H10,dr,cond)
sf="{{if:s>0||-}}"; 
M(D,'O10b-auxiliaire-de-signe-constant',P10%1,"La fonction auxiliaire garde le même signe.",VE,'TSPE-416',3,120,[
 aux('{{if:s>0||-}}x{{if:s>0|+|-}}\\left(x{{k;+}}\\right)'+ex('-x'),IR,sf+ex('-x')+'\\,g(x)',e+'^{x}-x{{eval:1-k;+}}',tab('-inf, 0, +inf',(),['-inf: +inf, top','0: {{m}}, bottom','+inf: +inf, top'],'g(x)'),'1','s',
  {'s':'1|-1','m':'2..9','k':'eval:2-m'},{'s':-1,'m':4},["Le minimum de $g$ est ${{m}}$, qui est strictement positif : $g(x)>0$ pour tout réel $x$.","$"+ex('-x')+"$ est strictement positif, donc $f'(x)$ est strictement {{if:s>0|positif|négatif}} : $f$ est strictement {{if:s>0|croissante|décroissante}}."],"Le minimum de $g$ est ${{m}}$ : est-il positif ou négatif ?",['m != 3','m != 2']),
 aux('-x-\\left(x{{eval:1-n;+}}\\right)'+ex('-x'),IR,fr('g(x)',e+'^{x}'),'x-{{n}}-'+e+'^{x}',tab('-inf, 0, +inf',(),['-inf: -inf, bottom','0: {{eval:-n-1}}, top','+inf: -inf, bottom'],'g(x)'),'-1','-1',
  {'n':'2..9'},{'n':3},["Le maximum de $g$ est ${{eval:-n-1}}$, qui est strictement négatif : $g(x)<0$ pour tout réel $x$.","$"+e+"^{x}$ est strictement positif, donc $f'(x)$ est strictement négatif : $f$ est strictement décroissante."],"Le maximum de $g$ est ${{eval:-n-1}}$ : est-il positif ou négatif ?"),
 aux(fr(e+'^{x}-{{d}}','x'),I0,fr('g(x)','x^2'),'\\left(x-1\\right)'+e+'^{x}+{{d}}',tab('0, +inf',(),['0: {{eval:d-1}}, bottom','+inf: +inf, top'],'g(x)'),'1','1',
  {'d':'2..9'},{'d':4},["Sur cet intervalle, $g$ est strictement croissante à partir de ${{eval:d-1}}$, qui est strictement positif : $g(x)>0$.","$x^2$ est strictement positif, donc $f'(x)$ est strictement positif : $f$ est strictement croissante."],"Les valeurs de $g$ partent de ${{eval:d-1}}$ et augmentent : sont-elles positives ou négatives ?")])
def aux2(f,dd,fp,g,dom,t,vs,dr,st,cond=()):
    a,b=dom
    q=tab(a+', {{r}}, '+b,[("g(x)",[a+',{{r}}: ?-','{{r}}: z','{{r}},'+b+': ?+']),("f'(x)",[a+',{{r}}: ?'+s_('-s'),'{{r}}: z','{{r}},'+b+': ?'+s_('s')])],['{{r}}: {{y}}, '+bt('s'),a+',{{r}}: ?flèche','{{r}},'+b+': ?flèche'])
    j=['-','+','+','-',UP,DN] if dr['s']<0 else ['-','+','-','+',DN,UP]
    return V(soit(f,dd)+"\n\nOn a $f'(x)="+fp+"$, où $g(x)="+g+"$. Voici le tableau de variations de $g$.\n\n"+t+"\n\nComplète le tableau de $f$.\n\n"+q,vs,[E0]*6,st+[sol(q)],"$g$ est croissante et s'annule en ${{r}}$ : quel est son signe avant ${{r}}$ ? après ? Regarde ensuite le facteur qui multiplie $g(x)$.",dr,cond,j,[('variations inversées',j[:4]+j[4:][::-1]),('signe de g inversé',['+','-']+j[2:])])
gst=lambda f:["$g$ est strictement croissante et $g({{r}})=0$ : $g(x)$ est négatif avant ${{r}}$, positif après.",f+" est strictement positif, donc $f'(x)$ {{if:s>0|a le même signe que|est du signe contraire de}} $g(x)$."]
M(D,'O10c-auxiliaire-qui-s-annule',P10%2,"La fonction auxiliaire s'annule une fois.",VE,'TSPE-416',3,150,[
 aux2('{{if:s>0||-}}x^2{{eval:s*b;+}}x{{if:s>0|+|-}}'+fr('{{N}}','x'),I0,fr(sf+'g(x)','x^2'),'2x^3+{{b}}x^2-{{N}}',('0','+inf'),tab('0, {{r}}, +inf',(),['0: -{{N}}, bottom','{{r}}: 0, center','+inf: +inf, top'],'g(x)'),{'s':'1|-1','b':'2..5','r':'1..3','N':'eval:2*r^3+b*r^2','y':'eval:s*(r^2+b*r+N/r)'},{'s':-1,'b':3,'r':2},gst("$x^2$")),
 aux2('{{if:s>0||-}}x{{if:s>0|-|+}}\\left(x{{eval:-r;+}}\\right)'+ex('{{r}}-x'),IR,sf+ex('{{r}}-x')+'\\,g(x)',ex('x{{eval:-r;+}}')+'+x{{eval:-1-r;+}}',('-inf','+inf'),tab('-inf, {{r}}, +inf',(),['-inf: -inf, bottom','{{r}}: 0, center','+inf: +inf, top'],'g(x)'),{'s':'1|-1','r':'1..5;±','y':'eval:s*r'},{'s':1,'r':2},gst("$"+ex('{{r}}-x')+"$"),['r != -1'])])
def aux3(f,dd,fp,g,gp,egp,dom,vals,em,vs,dr,j,st,cond=()):
    a,b=dom
    t=tab(a+', ?{{r}}, '+b,[("g'(x)",[a+',{{r}}: ?-','{{r}}: z','{{r}},'+b+': ?+'])],['{{r}}: ?{{m}}, bottom',a+',{{r}}: ?flèche','{{r}},'+b+': ?flèche'],'g(x)')
    return V(soit(f,dd)+"\n\nOn a $f'(x)="+fp+"$, où $g(x)="+g+"$. On étudie d'abord $g$ "+dd+".\n\n$g'(x)=?$\n\n"+t+"\n\n"+gsig(('1',dd))+"\n\n"+fvar('1',dd),vs,
     [B(gp,egp),E(vals),E0,E0,E0,E(em),E0,bg("Le minimum de $g$ est ${{m}}$ : est-il positif ou négatif ?"),bf],st+[sol(t)],"Dérive $g$, dresse son tableau, puis compare son minimum avec $0$.",dr,cond,j)
M(D,'O10a-etudier-la-fonction-auxiliaire',"Étudier une fonction auxiliaire pour trouver le signe d'une dérivée","Pas à pas : g′, tableau de g, signe de g, variations de f.",VE,'TSPE-416',3,300,[
 aux3('x+\\left(x{{eval:2-m-r;+}}\\right)'+ex('{{r}}-x'),IR,ex('{{r}}-x')+'\\,g(x)',ex('x{{eval:-r;+}}')+'-x{{eval:m+r-1;+}}',ex('x{{eval:-r;+}}')+'-1',(ex('x{{eval:-r;+}}'),'Terme en x oublié',"La dérivée de $-x$ est $-1$."),('-inf','+inf'),('{{eval:-r}}','Signe',"Résous $g'(x)=0$ : l'exponentielle vaut $1$ quand son exposant est nul."),('{{eval:m-1}}','Exponentielle oubliée',"L'exponentielle vaut $1$ en ${{r}}$, pas $0$."),{'r':'1..4;±','m':'1..6'},{'r':2,'m':3},[ex('x-2')+'-1','2','-','+',DN,'3',UP,'0','0'],
  ["$g'(x)="+ex('x{{eval:-r;+}}')+"-1$ : il s'annule quand l'exposant est nul, en ${{r}}$, et il est positif après ${{r}}$.","Le minimum de $g$ est $g({{r}})={{m}}$, strictement positif : $g(x)>0$. Comme $"+ex('{{r}}-x')+">0$, $f'(x)>0$ et $f$ est strictement croissante."],['m+r != 1','m+r != 2']),
 aux3('x^2-{{eval:3*r}}x-'+fr('{{d}}','x'),I0,fr('g(x)','x^2'),'2x^3-{{eval:3*r}}x^2+{{d}}','6x^2-{{eval:6*r}}x',('6x^2-{{eval:6*r}}x+{{d}}','Constante dérivée',"La dérivée d'une constante est $0$."),('0','+inf'),('{{eval:3*r}}','Mauvais zéro',"Factorise $g'(x)$ par $6x$."),('{{d}}','Valeur en 0',"C'est $g(0)$ : calcule $g({{r}})$."),{'r':'1..3','m':'1..6','d':'eval:r^3+m'},{'r':2,'m':3},['6x^2-12x','2','-','+',DN,'3',UP,'0','0'],
  ["$g'(x)=6x^2-{{eval:6*r}}x=6x(x-{{r}})$, du signe de $x-{{r}}$ puisque $x>0$.","Le minimum de $g$ est $g({{r}})={{m}}$, strictement positif : $g(x)>0$. Comme $x^2>0$, $f'(x)>0$ et $f$ est strictement croissante."])],LIBRE)

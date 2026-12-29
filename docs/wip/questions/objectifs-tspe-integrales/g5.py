# Groupe 5 « Inégalités et suites d'intégrales » : O17 à O23. Relancer : python3 g5.py
from lib import *
D='tspe-objectifs-integrales-suites'
# O17
T17="Comparer deux intégrales : cas %d"
def cmp(I_,J_,c,opp,vs,st,h,dr,cond=()):
    return V("On pose $I="+I_+"$ et $J="+J_+"$.\n\nQuelle phrase est vraie ?\n\n"+choix(['$I'+si(c,'<','>')+'J$','$I'+si(c,'>','<')+'J$','$I=J$']),vs,[B('0',('1','Sens contraire',opp),('2','Égales',"Les deux fonctions n'ont la même valeur qu'en un ou deux points de l'intervalle : les intégrales sont différentes."))],st,h,dr,cond)
H17="Compare d'abord les deux fonctions entre les bornes. Regarde ensuite dans quel ordre sont les bornes."
OP="Compare les fonctions sur l'intervalle donné, pas ailleurs : pour $x$ entre $0$ et $1$, $x^2\\leqslant x$, mais pour $x\\geqslant1$, $x^2\\geqslant x$."
OD="Les bornes sont dans l'ordre décroissant : l'inégalité entre les intégrales est dans l'autre sens que celle entre les fonctions."
bas=si('s','0','1'); hau=si('s','1','{{n}}')
OU=si('s','Pour $x$ entre $0$ et $1$','Pour $x$ entre $1$ et ${{n}}$')
CRO="Les bornes sont dans l'ordre croissant : l'ordre est conservé, donc $I%sJ$."
DCR="Les bornes sont dans l'ordre décroissant : l'ordre est inversé, donc $I%sJ$."
xp='x^{ {{p}} }'; xq='x^{ {{q}} }'
PQ={'s':'1|-1','p':'2..6','q':'2..6','n':'2..5'}
M(D,'O17a-bornes-croissantes',T17%1,"Bornes dans l'ordre croissant.",NPI,'TSPE-481',2,60,[
 cmp(it(bas,hau,xp),it(bas,hau,xq),'s*(p-q)',OP,PQ,[OU+", une puissance de $x$ "+si('s','diminue','augmente')+" quand l'exposant augmente : $"+xp+si('s*(p-q)','\\leqslant ','\\geqslant ')+xq+"$.",CRO%si('s*(p-q)','<','>')],H17,{'s':1,'p':2,'q':3,'n':2},['p != q']),
 cmp(it(bas,hau,ex('x^2')),it(bas,hau,ex('x')),'s',OP,{'s':'1|-1','n':'2..5'},[OU+", $x^2"+si('s','\\leqslant ','\\geqslant ')+"x$. La fonction exponentielle est croissante, donc $"+ex('x^2')+si('s','\\leqslant ','\\geqslant ')+ex('x')+"$.",CRO%si('s','<','>')],H17,{'s':-1,'n':2}),
 cmp(it(si('s','1',e),si('s',e,ex('2')),'(\\ln x)^2'),it(si('s','1',e),si('s',e,ex('2')),'\\ln x'),'s',"Regarde où se trouve $\\ln x$ par rapport à $1$ sur cet intervalle.",{'s':'1|-1'},["Entre les bornes, $\\ln x$ est "+si('s','compris entre $0$ et $1$','supérieur ou égal à $1$')+", donc $(\\ln x)^2"+si('s','\\leqslant ','\\geqslant ')+"\\ln x$.",CRO%si('s','<','>')],"Entre quelles valeurs se trouve $\\ln x$ sur cet intervalle ?",{'s':1})])
M(D,'O17b-bornes-decroissantes',T17%2,"Bornes dans l'ordre décroissant.",NPI,'TSPE-481',2,60,[
 cmp(it(hau,bas,xp),it(hau,bas,xq),'s*(q-p)',OD,PQ,[OU+", $"+xp+si('s*(p-q)','\\leqslant ','\\geqslant ')+xq+"$.",DCR%si('s*(q-p)','<','>')],H17,{'s':1,'p':2,'q':3,'n':2},['p != q']),
 cmp(it(hau,bas,'\\sqrt x'),it(hau,bas,'x'),'s',OD,{'s':'1|-1','n':'2..9'},[OU+", $\\sqrt x"+si('s','\\geqslant ','\\leqslant ')+"x$.",DCR%si('s','<','>')],H17,{'s':1,'n':2}),
 cmp(it('{{b}}','{{a}}','\\dfrac{1}{1+x^2}'),it('{{b}}','{{a}}','1'),'-1',OD,{'a':'-3..1','b':'2..6'},["$1+x^2\\geqslant1$ pour tout $x$, donc $\\dfrac{1}{1+x^2}\\leqslant1$.",DCR%'>'],H17,{'a':0,'b':2})])
# O18
T18="Encadrer une intégrale : cas %d"
LO="Il manque la largeur de l'intervalle : intègre les constantes ${{%s}}$ et ${{%s}}$ entre les deux bornes."
def enc(avant,integ,b1,b2,vs,st,h,dr,cond=()): return V(avant+"\n\n$?\\leqslant "+integ+"\\leqslant ?$",vs,[b1,b2],st,h,dr,cond)
LA="Il manque la largeur de l'intervalle : une constante $m$ intégrée de $a$ à $b$ donne $m(b-a)$."
SW="C'est l'autre côté : la plus petite valeur se met à gauche, la plus grande à droite."
IAB=it('{{a}}','{{b}}')
M(D,'O18a-encadrement-donne',T18%1,"Encadrement de la fonction donné.",NAA,'TSPE-608',1,60,[
 enc("$f$ est une fonction continue. Pour tout $x$ de $\\left[{{a}}\\,;{{b}}\\right]$, ${{m}}\\leqslant f(x)\\leqslant{{M}}$. En intégrant cet encadrement, on obtient :",IAB,
  B(ev('m*(b-a)'),('{{m}}','Largeur oubliée',LA),(ev('m*b'),'Multiplié par b',"La largeur de l'intervalle est $b-a$, pas $b$.")),B(ev('M*(b-a)'),('{{M}}','Largeur oubliée',LA),(ev('M*b'),'Multiplié par b',"La largeur de l'intervalle est $b-a$, pas $b$.")),
  {'a':'-4..3','b':'2..8','m':'-6..4','M':'2..9'},["$"+it('{{a}}','{{b}}','{{m;()}}')+"={{m;()}}\\times{{eval:b-a}}={{eval:m*(b-a)}}$ et $"+it('{{a}}','{{b}}','{{M}}')+"={{M}}\\times{{eval:b-a}}={{eval:M*(b-a)}}$.","Donc ${{eval:m*(b-a)}}\\leqslant "+IAB+"\\leqslant{{eval:M*(b-a)}}$."],"L'ordre est conservé quand on intègre. Que vaut l'intégrale d'une constante ?",{'a':1,'b':4,'m':2,'M':5},['a != 0','b-a >= 2','m < M','m != 0'])])
MO="La fonction $f$ définie par $f(x)=%s$ est monotone sur $\\left[%s\\,;%s\\right]$. En encadrant $f$ par ses valeurs aux bornes, on obtient :"
H18="Calcule la valeur de $f$ aux deux bornes : laquelle est la plus petite ? N'oublie pas la largeur de l'intervalle."
M(D,'O18b-fonction-monotone',T18%2,"Fonction monotone donnée par son expression.",NAA,'TSPE-608',2,90,[
 enc(MO%(fr('{{k}}','x^2+{{c}}'),'0','{{b}}'),it('0','{{b}}'),B(ev('b*k/(b^2+c)'),(ev('k/(b^2+c)'),'Largeur oubliée',LA),(ev('b*k/c'),'Côtés échangés',SW)),B(ev('b*k/c'),(ev('k/c'),'Largeur oubliée',LA),(ev('b*k/(b^2+c)'),'Côtés échangés',SW)),{'k':'1..6','c':'1..5','b':'2..4'},
  ["$f$ est décroissante : pour tout $x$ de $\\left[0\\,;{{b}}\\right]$, $f({{b}})\\leqslant f(x)\\leqslant f(0)$, c'est-à-dire ${{eval:k/(b^2+c)}}\\leqslant f(x)\\leqslant{{eval:k/c}}$.","La largeur de l'intervalle est ${{b}}$ : ${{eval:b*k/(b^2+c)}}\\leqslant "+it('0','{{b}}')+"\\leqslant{{eval:b*k/c}}$."],H18,{'k':3,'c':1,'b':2}),
 enc(MO%('\\sqrt{x{{c;+}}}','{{eval:p^2-c}}','{{eval:q^2-c}}'),it('{{eval:p^2-c}}','{{eval:q^2-c}}'),B(ev('p*(q^2-p^2)'),('{{p}}','Largeur oubliée',LA),(ev('q*(q^2-p^2)'),'Côtés échangés',SW)),B(ev('q*(q^2-p^2)'),('{{q}}','Largeur oubliée',LA),(ev('p*(q^2-p^2)'),'Côtés échangés',SW)),{'p':'1..3','q':'2..4','c':'1..9'},
  ["$f$ est croissante : pour tout $x$ de l'intervalle, $f({{eval:p^2-c}})\\leqslant f(x)\\leqslant f({{eval:q^2-c}})$, c'est-à-dire ${{p}}\\leqslant f(x)\\leqslant{{q}}$.","La largeur de l'intervalle est ${{eval:q^2-p^2}}$ : ${{eval:p*(q^2-p^2)}}\\leqslant "+it('{{eval:p^2-c}}','{{eval:q^2-c}}')+"\\leqslant{{eval:q*(q^2-p^2)}}$."],H18,{'p':1,'q':2,'c':3},['p < q']),
 enc(MO%(ex('-x^2'),'0','{{b}}'),it('0','{{b}}'),B('{{b}}'+ex('-{{eval:b^2}}'),(ex('-{{eval:b^2}}'),'Largeur oubliée',LA),('{{b}}','Côtés échangés',SW)),B('{{b}}',('1','Largeur oubliée',LA),('{{b}}'+ex('-{{eval:b^2}}'),'Côtés échangés',SW)),{'b':'2..6'},
  ["$f$ est décroissante sur $\\left[0\\,;{{b}}\\right]$ : $f({{b}})\\leqslant f(x)\\leqslant f(0)$, c'est-à-dire $"+ex('-{{eval:b^2}}')+"\\leqslant f(x)\\leqslant1$.","La largeur de l'intervalle est ${{b}}$ : ${{b}}"+ex('-{{eval:b^2}}')+"\\leqslant "+it('0','{{b}}')+"\\leqslant{{b}}$."],H18,{'b':2})])
# O19
T19="Majorer ou minorer une intégrale : cas %d"
H19="On ne sait pas calculer l'intégrale demandée, mais on sait calculer celle de l'autre fonction. L'ordre est conservé."
NI="C'est une valeur de la fonction : il faut l'**intégrer** entre les deux bornes."
def maj(dom,ineg,integ,sens,b,vs,st,h,dr,cond=()): return V("Pour tout $x$ de $"+dom+"$, $"+ineg+"$. En intégrant cette inégalité, on obtient (valeur exacte) :\n\n$"+integ+sens+"?$",vs,[b],st,h,dr,cond)
M(D,'O19a-inegalite-donnee',T19%1,"Inégalité entre les deux fonctions donnée.",NPI,'TSPE-489',2,75,[
 maj('\\left[0\\,;{{b}}\\right]',fr('x^{ {{n}} }','1+x^2')+'\\leqslant x^{ {{n}} }',it('0','{{b}}',fr('x^{ {{n}} }','1+x^2')),'\\leqslant ',B(ev('b^(n+1)/(n+1)'),(ev('b^n'),'Valeur au lieu de l\'intégrale',NI),(ev('b^(n+1)'),'Division oubliée',"Dérive ta primitive de $x^{ {{n}} }$ pour vérifier le facteur.")),{'b':'1..3','n':'3..5'},
  ["On intègre entre $0$ et ${{b}}$ : $"+it('0','{{b}}',fr('x^{ {{n}} }','1+x^2'))+"\\leqslant "+it('0','{{b}}','x^{ {{n}} }')+"$.","$"+it('0','{{b}}','x^{ {{n}} }')+"=\\left[\\dfrac{x^{ {{eval:n+1}} }}{ {{eval:n+1}} }\\right]_{ 0 }^{ {{b}} }={{eval:b^(n+1)/(n+1)}}$."],H19,{'b':2,'n':3}),
 maj('\\left[1\\,;{{b}}\\right]',ex('-x^2')+'\\leqslant '+ex('-x'),it('1','{{b}}',ex('-x^2')),'\\leqslant ',B(ex('-1')+'-'+ex('-{{b}}'),(ex('-{{b}}')+'-'+ex('-1'),'Signe',"Une primitive de $"+ex('-x')+"$ est $-"+ex('-x')+"$. Un majorant d'une intégrale positive ne peut pas être négatif."),(ex('-1'),"Valeur au lieu de l'intégrale",NI)),{'b':'2..9'},
  ["On intègre entre $1$ et ${{b}}$ : $"+it('1','{{b}}',ex('-x^2'))+"\\leqslant "+it('1','{{b}}',ex('-x'))+"$.","$"+it('1','{{b}}',ex('-x'))+"=\\left[-"+ex('-x')+"\\right]_{ 1 }^{ {{b}} }="+ex('-1')+"-"+ex('-{{b}}')+"$."],H19,{'b':2}),
 maj('\\left[0\\,;{{b}}\\right]',ex('x^2')+'\\geqslant 1+x^2',it('0','{{b}}',ex('x^2')),'\\geqslant ',B(ev('b+b^3/3'),(ev('1+b^2'),"Valeur au lieu de l'intégrale",NI),(ev('b^3/3'),'Terme 1 oublié',"Il manque l'intégrale du terme $1$."),(ev('1+b^3/3'),'Intégrale de 1 égale à 1',"L'intégrale de la constante $1$ est la largeur de l'intervalle.")),{'b':'2..6'},
  ["On intègre entre $0$ et ${{b}}$ : $"+it('0','{{b}}',ex('x^2'))+"\\geqslant "+it('0','{{b}}','\\left(1+x^2\\right)')+"$.","$"+it('0','{{b}}','\\left(1+x^2\\right)')+"=\\left[x+\\dfrac{x^3}{3}\\right]_{ 0 }^{ {{b}} }={{eval:b+b^3/3}}$."],H19,{'b':2})])
H19b="Pour faire apparaître la fonction à intégrer, par quoi faut-il multiplier l'encadrement ? Tu pourras ensuite intégrer."
FA="C'est l'encadrement du facteur. Il faut d'abord le multiplier par l'autre facteur, puis intégrer."
Xn='x^{ {{n}} }'; N1='{{eval:n+1}}'
def enf(enca,f,b1,b2,st1,st2,dr): return enc("Pour tout $x$ de $\\left[0\\,;1\\right]$, $"+enca+"$. À l'aide de cet encadrement, on obtient :",it('0','1',f),b1,b2,{'n':'2..8'},["$"+Xn+"\\geqslant0$ sur $\\left[0\\,;1\\right]$ : en multipliant, $"+st1+"$.","$"+it('0','1',Xn)+"=\\dfrac{1}{ "+N1+" }$, donc $"+st2+"$."],H19b,dr)
DI="Vérifie l'intégrale de $"+Xn+"$ entre $0$ et $1$."
M(D,'O19b-facteur-a-encadrer',T19%2,"Encadrement d'un facteur donné.",NPI,'TSPE-489',3,90,[
 enf('1\\leqslant '+ex('x')+'\\leqslant '+e,Xn+ex('x'),B(fr('1',N1),('1','Facteur seul',FA),(fr('1','{{n}}'),'Primitive',DI)),B(fr(e,N1),(e,'Facteur seul',FA),(fr(e,'{{n}}'),'Primitive',DI)),Xn+'\\leqslant '+Xn+ex('x')+'\\leqslant '+e+Xn,fr('1',N1)+'\\leqslant '+it('0','1',Xn+ex('x'))+'\\leqslant '+fr(e,N1),{'n':3}),
 enf('\\dfrac{1}{2}\\leqslant\\dfrac{1}{1+x}\\leqslant1',fr(Xn,'1+x'),B(fr('1','{{eval:2*(n+1)}}'),('\\dfrac{1}{2}','Facteur seul',FA),(fr('1','{{eval:2*n}}'),'Primitive',DI)),B(fr('1',N1),('1','Facteur seul',FA),(fr('1','{{n}}'),'Primitive',DI)),'\\dfrac{1}{2}'+Xn+'\\leqslant'+fr(Xn,'1+x')+'\\leqslant '+Xn,fr('1','{{eval:2*(n+1)}}')+'\\leqslant '+it('0','1',fr(Xn,'1+x'))+'\\leqslant '+fr('1',N1),{'n':2}),
 enf(ex('-1')+'\\leqslant '+ex('-x')+'\\leqslant1',Xn+ex('-x'),B(fr(ex('-1'),N1),(ex('-1'),'Facteur seul',FA),(fr(ex('-1'),'{{n}}'),'Primitive',DI)),B(fr('1',N1),('1','Facteur seul',FA),(fr('1','{{n}}'),'Primitive',DI)),ex('-1')+Xn+'\\leqslant '+Xn+ex('-x')+'\\leqslant '+Xn,fr(ex('-1'),N1)+'\\leqslant '+it('0','1',Xn+ex('-x'))+'\\leqslant '+fr('1',N1),{'n':4})])
# O20
T20="Trouver le sens de variation d'une suite d'intégrales : cas %d"
CD=['$(I_n)$ est croissante','$(I_n)$ est décroissante',"$(I_n)$ n'est ni croissante, ni décroissante"]
def sens(txt,integ,c,er,vs,st,h,dr,cond=()):
    o=[CD[c]]+[x for x in CD if x!=CD[c]] if isinstance(c,int) else ['$(I_n)$ est '+si(c,'croissante','décroissante'),'$(I_n)$ est '+si(c,'décroissante','croissante'),CD[2]]
    return V("Pour tout entier naturel $n$"+txt+", on pose $I_n="+integ+"$.\n\nQuel est le sens de variation de cette suite ?\n\n"+choix(o),vs,[B('0',*er_(er))],st,h,dr,cond)
H20="Écris $I_{n+1}-I_n$ comme une seule intégrale, puis cherche le signe de la fonction à intégrer."
NN=('Ni l\'un ni l\'autre',"La fonction à intégrer dans $I_{n+1}-I_n$ garde un signe constant entre les bornes : on peut conclure.")
P01=('Croissante',"Entre $0$ et $1$, $x^{n+1}\\leqslant x^n$ : les puissances de $x$ diminuent quand $n$ augmente.")
DF="$I_{n+1}-I_n="
M(D,'O20a-n-dans-la-fonction',T20%1,"L'entier n est dans la fonction.",NSU,'TSPE-491',2,75,[
 sens('',it('0','1',fr('x^n','x+{{c}}')),1,[P01,NN],{'c':'1..9'},[DF+it('0','1',fr('x^n(x-1)','x+{{c}}'))+"$.","Entre $0$ et $1$, $x-1\\leqslant0$ : la différence est négative, donc $(I_n)$ est décroissante."],H20,{'c':1}),
 sens('',it('1','{{b}}','x^n'+ex('-x')),0,[('Décroissante',"Regarde les bornes : pour $x\\geqslant1$, $x^{n+1}\\geqslant x^n$."),NN],{'b':'2..9'},[DF+it('1','{{b}}','x^n(x-1)'+ex('-x'))+"$.","Entre $1$ et ${{b}}$, $x-1\\geqslant0$ : la différence est positive, donc $(I_n)$ est croissante."],H20,{'b':2}),
 sens('',it('0','{{b}}',ex('-nx')),1,[('Croissante',"Pour $x\\geqslant0$, $"+ex('-(n+1)x')+"\\leqslant "+ex('-nx')+"$ : l'exposant diminue quand $n$ augmente."),NN],{'b':'1..9'},[DF+it('0','{{b}}',ex('-nx')+'\\left('+ex('-x')+'-1\\right)')+"$.","Pour $x\\geqslant0$, $"+ex('-x')+"\\leqslant1$ : la différence est négative, donc $(I_n)$ est décroissante."],H20,{'b':1}),
 sens('',it('-1','0',co('k')+'x^n'),2,[('Croissante',"Calcule $I_0$, $I_1$ et $I_2$ : le signe de $x^n$ dépend de la parité de $n$ quand $x$ est négatif."),('Décroissante',"Calcule $I_0$, $I_1$ et $I_2$ : le signe de $x^n$ dépend de la parité de $n$ quand $x$ est négatif.")],{'k':'1..6'},["$I_0={{k}}$, $I_1={{eval:-k/2}}$ et $I_2={{eval:k/3}}$.","$I_1<I_0$, mais $I_2>I_1$ : la suite n'est ni croissante, ni décroissante."],"Ici, $x$ est négatif : quel est le signe de $x^n$ ? Calcule les premiers termes.",{'k':1})])
H20b="Avec la relation de Chasles, $I_{n+1}-I_n$ est une intégrale sur un petit intervalle. Quel est le signe de la fonction sur cet intervalle ?"
M(D,'O20b-n-dans-une-borne',T20%2,"L'entier n est dans une borne.",NSU,'TSPE-491',2,75,[
 sens('',it('0','n',si('s','','\\left(-')+ex('-x^2')+si('s','','\\right)')),'s',[('Sens contraire',"D'après la relation de Chasles, $I_{n+1}-I_n$ est l'intégrale de $n$ à $n+1$ : la fonction y est "+si('s','positive','négative')+"."),NN],{'s':'1|-1'},["D'après la relation de Chasles, "+DF+it('n','n+1',si('s','','\\left(-')+ex('-x^2')+si('s','','\\right)'))+"$.","La fonction est "+si('s','positive','négative')+", donc la différence aussi : $(I_n)$ est "+si('s','croissante','décroissante')+"."],H20b,{'s':1}),
 sens('',it('-n','0',si('s','','\\left(-')+fr('{{k}}','1+x^2')+si('s','','\\right)')),'s',[('Sens contraire',"D'après la relation de Chasles, $I_{n+1}-I_n$ est l'intégrale de $-n-1$ à $-n$ : la fonction y est "+si('s','positive','négative')+"."),NN],{'s':'1|-1','k':'1..9'},["D'après la relation de Chasles, "+DF+it('-n-1','-n',si('s','','\\left(-')+fr('{{k}}','1+x^2')+si('s','','\\right)'))+"$.","La fonction est "+si('s','positive','négative')+", donc la différence aussi : $(I_n)$ est "+si('s','croissante','décroissante')+"."],H20b,{'s':1,'k':1}),
 sens('',it('0','n','(x-{{r}})'),2,[('Croissante',"$x-{{r}}$ est négatif quand $x<{{r}}$ : regarde ce qui se passe pour les petites valeurs de $n$."),('Décroissante',"$x-{{r}}$ est positif quand $x>{{r}}$ : regarde ce qui se passe pour les grandes valeurs de $n$.")],{'r':'2..9'},["D'après la relation de Chasles, "+DF+it('n','n+1','(x-{{r}})')+"$.","Cette différence est négative tant que $n<{{r}}$, puis positive : la suite n'est ni croissante, ni décroissante."],H20b,{'r':3})])
# O21
T21="Trouver la limite d'une suite d'intégrales : cas %d"
LIM="$\\displaystyle\\lim_{n\\to+\\infty}I_n=?$"
def limi(txt,integ,sup,b,vs,st,h,dr,cond=()): return V("Pour tout entier $n"+txt+"$, on pose $I_n="+integ+"$."+("\n\n"+sup if sup else '')+"\n\n"+LIM,vs,[b],st,h,dr,cond)
AD="On admet que, pour tout $x$ de $\\left[0\\,;1\\right]$, $%s$."
H21="Intègre l'encadrement entre $0$ et $1$. Vers quoi tendent les deux suites qui encadrent $I_n$ ?"
XI="$"+it('0','1','x^n')+"=\\dfrac{1}{n+1}$. "
IN1=('+\\infty','Limite infinie',"$I_n$ est encadrée par deux suites qui ont une limite finie.")
M(D,'O21a-encadrement',T21%1,"Encadrement de la fonction donné.",NSU,'TSPE-491',2,90,[
 limi('\\geqslant0',it('0','1',fr('{{k}}x^n','1+x')),AD%('0\\leqslant'+fr('{{k}}x^n','1+x')+'\\leqslant{{k}}x^n'),B('0',('{{k}}','Limite de k',"Entre $0$ et $1$, l'intégrale de $x^n$ n'est pas $1$ : calcule-la en fonction de $n$."),IN1),{'k':'2..9'},[XI+"En intégrant, $0\\leqslant I_n\\leqslant\\dfrac{ {{k}} }{n+1}$.","$\\dfrac{ {{k}} }{n+1}$ tend vers $0$ : d'après le théorème des gendarmes, $I_n$ tend vers $0$."],H21,{'k':2}),
 limi('\\geqslant0',it('0','1',fr('{{k}}','1+x^n')),AD%('{{k}}-{{k}}x^n\\leqslant'+fr('{{k}}','1+x^n')+'\\leqslant{{k}}'),B('{{k}}',('0','Limite nulle',"C'est l'intégrale de ${{k}}x^n$ qui tend vers $0$. Que devient ${{k}}$ moins cette intégrale ?"),(ev('k/2'),'Valeur en x = 1',"Tu as pris la valeur en $x=1$ : c'est l'intégrale entière qu'il faut encadrer."),IN1),{'k':'2..9'},[XI+"En intégrant, ${{k}}-\\dfrac{ {{k}} }{n+1}\\leqslant I_n\\leqslant{{k}}$.","Les deux suites tendent vers ${{k}}$ : d'après le théorème des gendarmes, $I_n$ tend vers ${{k}}$."],H21,{'k':3}),
 limi('\\geqslant0',it('0','1','\\left({{c}}+x^n'+ex('-x')+'\\right)'),AD%('{{c}}\\leqslant{{c}}+x^n'+ex('-x')+'\\leqslant{{c}}+x^n'),B('{{c}}',('0','Limite nulle',"Seul le terme en $x^n$ a une intégrale qui tend vers $0$. Que devient le terme ${{c}}$ ?"),(ev('c+1'),'Intégrale de xⁿ égale à 1',"Entre $0$ et $1$, l'intégrale de $x^n$ n'est pas $1$ : calcule-la en fonction de $n$."),IN1),{'c':'2..9'},[XI+"En intégrant, ${{c}}\\leqslant I_n\\leqslant{{c}}+\\dfrac{1}{n+1}$.","Les deux suites tendent vers ${{c}}$ : d'après le théorème des gendarmes, $I_n$ tend vers ${{c}}$."],H21,{'c':2})])
H21b="On connaît une primitive : calcule $I_n$ en fonction de $n$, puis cherche sa limite."
IFI=('+\\infty','Limite infinie',"L'intervalle s'agrandit, mais $I_n$ reste bornée. Calcule-la en fonction de $n$.")
ZE=('0','Limite nulle',"C'est la limite de la fonction, pas celle de l'intégrale. Calcule $I_n$ en fonction de $n$.")
M(D,'O21b-calcul-direct',T21%2,"Intégrale qui se calcule en fonction de n.",NSU,'TSPE-491',2,90,[
 limi('\\geqslant1',it('1','n',fr('{{k}}','x^2')),'',B('{{k}}',ZE,IFI,('-{{k}}','Signe',"Une primitive de $\\dfrac{1}{x^2}$ est $-\\dfrac{1}{x}$, et la valeur en $1$ se retranche.")),{'k':'2..9'},["$I_n=\\left[-\\dfrac{ {{k}} }{x}\\right]_{ 1 }^{ n }={{k}}-\\dfrac{ {{k}} }{n}$.","$\\dfrac{ {{k}} }{n}$ tend vers $0$, donc $I_n$ tend vers ${{k}}$."],H21b,{'k':2}),
 limi('\\geqslant0',it('0','n','{{k}}'+ex('-{{a}}x')),'',B(ev('k/a'),ZE,IFI,('{{k}}','Facteur oublié',"Dérive ta primitive de $"+ex('-{{a}}x')+"$ : le facteur n'est pas le bon.")),{'k':'2..9','a':'2..5'},["$I_n=\\left[-{{eval:k/a}}"+ex('-{{a}}x')+"\\right]_{ 0 }^{ n }={{eval:k/a}}-{{eval:k/a}}"+ex('-{{a}}n')+"$.","$"+ex('-{{a}}n')+"$ tend vers $0$, donc $I_n$ tend vers ${{eval:k/a}}$."],H21b,{'k':6,'a':2},['k != a']),
 limi('\\geqslant1',it('1','n',fr('{{k}}','x')),'',B('+\\infty',ZE,('{{k}}','Limite finie',"Une primitive de $\\dfrac{1}{x}$ est $\\ln$ : que vaut la limite de $\\ln n$ ?")),{'k':'2..9'},["$I_n=\\left[{{k}}\\ln x\\right]_{ 1 }^{ n }={{k}}\\ln n$.","$\\ln n$ tend vers $+\\infty$, donc $I_n$ aussi."],H21b,{'k':2})])
# O22
T22="Trouver une relation entre deux termes d'une suite d'intégrales : cas %d"
K0=[2]
def rec(integ,b1,b2,vs,st,h,dr): return V("Pour tout entier naturel $n$, on pose $I_n="+integ+"$. On cherche deux expressions $A$ et $B$, sans intégrale, telles que, pour tout $n$, $I_{n+1}=A+B\\times I_n$.\n\n$A=?$\n\n$B=?$",vs,[b1,b2],st,h,dr)
H22="Pars de $I_{n+1}$ et intègre par parties : dérive la puissance, pour faire baisser l'exposant."
SG="Vérifie le signe de la seconde intégrale dans l'intégration par parties."
RG="On part de $I_{n+1}$ : la dérivée de %s est $(n+1)%s$."
K1=lambda x:'{{if:k==1|%s|\\dfrac{ %s }{ {{k}} }}}'%(x,x)
EK=pe('k')
KN='{{if:k==1|(n+1)|\\dfrac{ n+1 }{ {{k}} }}}'  # parenthèses : -(n+1), pas -n+1
FK="Dérive ta primitive de $"+ex('%s{{if:k==1||{{k}}}}x')+"$ : le facteur n'est pas le bon."
M(D,'O22a-par-parties',T22%1,"Relation obtenue par une intégration par parties.",NSU,'TSPE-491',3,180,[
 *[rec(it('0','1','x^n'+ex('{{if:k==1||{{k}}}}x')),B(K1(EK),('-'+K1(EK),'Signe',"Vérifie le signe du crochet."),('0','Crochet nul',"Le crochet n'est pas nul en $1$.")),B('-'+KN,(KN,'Signe',SG),('-'+K1('n'),'Rang décalé',RG%('$x^{n+1}$','x^n'))),{'k':'1..4'},
  ["Avec $u(x)=x^{n+1}$ et $v'(x)="+ex('{{if:k==1||{{k}}}}x')+"$ : $I_{n+1}=\\left["+K1('x^{n+1}'+ex('{{if:k==1||{{k}}}}x'))+"\\right]_{ 0 }^{ 1 }-"+KN+"I_n$.","Le crochet vaut $"+K1(EK)+"$ : $A="+K1(EK)+"$ et $B=-"+KN+"$."],H22,{'k':k0}) for k0 in K0],
 rec(it('0','1','x^n'+ex('-x')),B('-'+ex('-1'),(ex('-1'),'Signe',"Une primitive de $"+ex('-x')+"$ est $-"+ex('-x')+"$ : vérifie le signe du crochet."),('0','Crochet nul',"Le crochet n'est pas nul en $1$.")),B('n+1',('-(n+1)','Signe',"Deux signes moins se suivent : celui de l'intégration par parties et celui de $v(x)=-"+ex('-x')+"$."),('n','Rang décalé',RG%('$x^{n+1}$','x^n'))),{},
  ["Avec $u(x)=x^{n+1}$ et $v'(x)="+ex('-x')+"$ : $I_{n+1}=\\left[-x^{n+1}"+ex('-x')+"\\right]_{ 0 }^{ 1 }+(n+1)I_n$.","Le crochet vaut $-"+ex('-1')+"$ : $A=-"+ex('-1')+"$ et $B=n+1$."],H22,{}),
 rec(it('1',e,'(\\ln x)^n'),B(e,('-'+e,'Signe',"Vérifie le signe du crochet."),('1','Crochet',"Le crochet est $x(\\ln x)^{n+1}$ : calcule sa valeur en $"+e+"$ et en $1$.")),B('-(n+1)',('n+1','Signe',SG),('-n','Rang décalé',RG%('$(\\ln x)^{n+1}$','\\times\\dfrac{1}{x}\\times(\\ln x)^n'))),{},
  ["Avec $u(x)=(\\ln x)^{n+1}$ et $v'(x)=1$ : $I_{n+1}=\\left[x(\\ln x)^{n+1}\\right]_{ 1 }^{ "+e+" }-(n+1)I_n$.","Le crochet vaut $"+e+"$ : $A="+e+"$ et $B=-(n+1)$."],"Pars de $I_{n+1}=1\\times(\\ln x)^{n+1}$ sous l'intégrale, et intègre par parties en dérivant la puissance de $\\ln x$.",{})])
H22b="Par linéarité, écris cette somme comme une seule intégrale et mets la fonction au même dénominateur. Un facteur se simplifie."
R2="Vérifie l'exposant après simplification, puis la primitive : on divise par le nouvel exposant."
SI="La somme se simplifie : il reste une intégrale à calculer, qui dépend de $n$."
def som(cond,integ,g,b,vs,st,dr): return V("Pour tout entier naturel $n"+cond+"$, on pose $J_n="+integ+"$.\n\n$"+g+"=?$",vs,[b],st,H22b,dr)
M(D,'O22b-somme',T22%2,"Relation obtenue en ajoutant les intégrales.",NSU,'TSPE-491',2,120,[
 som('',it('0','1',fr('{{k}}x^n','1+x')),'J_n+J_{n+1}',B(fr('{{k}}','n+1'),(fr('{{k}}','n+2'),'Rang décalé',R2),(fr('{{k}}','n'),'Rang décalé',R2),('{{k}}','n oublié',SI)),{'k':'2..9'},["$J_n+J_{n+1}="+it('0','1',fr('{{k}}x^n(1+x)','1+x'))+"="+it('0','1','{{k}}x^n')+"$.","Donc $J_n+J_{n+1}=\\dfrac{ {{k}} }{n+1}$."],{'k':3}),
 som('',it('0','1',fr('x^n','x+{{c}}')),'J_{n+1}+{{c}}J_n',B(fr('1','n+1'),(fr('1','n+2'),'Rang décalé',R2),(fr('{{c}}','n+1'),'Facteur en trop',"${{c}}$ se simplifie avec le dénominateur : vérifie ta factorisation."),('1','n oublié',SI)),{'c':'2..9'},["$J_{n+1}+{{c}}J_n="+it('0','1',fr('x^n(x+{{c}})','x+{{c}}'))+"="+it('0','1','x^n')+"$.","Donc $J_{n+1}+{{c}}J_n=\\dfrac{1}{n+1}$."],{'c':2}),
 som('',it('0','1',fr('{{k}}x^n','1+x^2')),'J_n+J_{n+2}',B(fr('{{k}}','n+1'),(fr('{{k}}','n+3'),'Rang décalé',R2),(fr('{{k}}','n+2'),'Rang décalé',R2),('{{k}}','n oublié',SI)),{'k':'2..9'},["$J_n+J_{n+2}="+it('0','1',fr('{{k}}x^n(1+x^2)','1+x^2'))+"="+it('0','1','{{k}}x^n')+"$.","Donc $J_n+J_{n+2}=\\dfrac{ {{k}} }{n+1}$."],{'k':2})])
# O23
T23="Calculer un terme d'une suite d'intégrales : cas 1"
def ter(integ,rel,L,b,vs,st,dr): return V("Pour tout entier naturel $n$, on pose $"+L+"_n="+integ+"$. On admet que, pour tout $n$, $"+rel+"$.\n\n$"+L+"_{ {{m}} }=?$ (valeur exacte)",vs,[b],st,"Commence par calculer $"+L+"_0$ avec une primitive. Applique ensuite la relation avec $n=0$, puis avec les rangs suivants.",dr)
m2=lambda a,b:'{{if:m==1|%s|%s}}'%(a,b); m3=lambda a,b:'{{if:m==2|%s|%s}}'%(a,b)
RD="Rang décalé : pour trouver le premier terme cherché, on remplace $n$ par $0$, donc $n+1$ par $1$."
PT="Vérifie le premier terme : n'oublie pas de retrancher la valeur de la primitive en la borne du bas."
e1=ex('-1')
M(D,'O23a-terme-par-recurrence',T23,"Relation donnée, premier terme à calculer.",NSU,'TSPE-491',3,150,[
 ter(it('0','1','x^n'+ex('-x')),'I_{n+1}=(n+1)I_n-'+e1,'I',B(m2('1-2'+e1,'2-5'+e1),(m2('-'+e1,'-2'+e1),'Rang décalé',RD),(m2('-2'+e1,'-5'+e1),'Premier terme',PT)),{'m':'1|2'},["$I_0="+it('0','1',ex('-x'))+"=1-"+e1+"$.","$I_1=1\\times I_0-"+e1+"=1-2"+e1+"$"+m2('.'," ; $I_2=2I_1-"+e1+"=2-5"+e1+"$.")],{'m':1}),
 ter(it('1',e,'(\\ln x)^n'),'I_{n+1}='+e+'-(n+1)I_n','I',B(m3(e+'-2','6-2'+e),(m3('0',e),'Rang décalé',RD),(m3(e,'-2'+e),'Premier terme',PT)),{'m':'2|3'},["$I_0="+it('1',e,'1')+"="+e+"-1$.","$I_1="+e+"-I_0=1$ ; $I_2="+e+"-2I_1="+e+"-2$"+m3('.'," ; $I_3="+e+"-3I_2=6-2"+e+"$.")],{'m':2}),
 ter(it('0','1',fr('x^n','x+{{c}}')),'J_{n+1}=\\dfrac{1}{n+1}-{{c}}J_n','J',B(m2('1-{{c}}','{{eval:1/2-c}}+{{eval:c^2}}')+'\\ln\\left({{eval:(c+1)/c}}\\right)',(m2('\\dfrac{1}{2}-{{c}}','{{eval:1/3-c/2}}+{{eval:c^2}}')+'\\ln\\left({{eval:(c+1)/c}}\\right)','Rang décalé',RD),(m2('1-{{c}}','{{eval:1/2-c}}+{{eval:c^2}}')+'\\ln({{eval:c+1}})','Premier terme',PT)),{'m':'1|2','c':'2..5'},["$J_0="+it('0','1',fr('1','x+{{c}}'))+"=\\ln({{eval:c+1}})-\\ln({{c}})=\\ln\\left({{eval:(c+1)/c}}\\right)$.","$J_1=1-{{c}}J_0=1-{{c}}\\ln\\left({{eval:(c+1)/c}}\\right)$"+m2('.'," ; $J_2=\\dfrac{1}{2}-{{c}}J_1={{eval:1/2-c}}+{{eval:c^2}}\\ln\\left({{eval:(c+1)/c}}\\right)$.")],{'m':1,'c':2})])

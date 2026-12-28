from lib import *
# Groupe 4 : étudier une suite u(n+1) = f(u(n)) (objectifs 14 à 18, 12 modèles)
D='tspe-objectifs-continuite-suites'
NF='=Suites > Suites récurrentes > point fixe'; N='=Suites > Suites récurrentes'; P='TSPE-432'
def L_(e): return '\\displaystyle\\lim_{n\\to+\\infty}'+e
# O14
Q14="Trouver la limite de f(uₙ) : cas "
H14="Cherche d'abord la limite de $u_n$, puis applique la fonction, qui est continue."
LU="C'est la limite de $u_n$ : il reste à appliquer la fonction."
def o14(un,vs,fu,ans,errs,steps,draw,conds=()):
    return V("La suite $(u_n)$ est définie pour tout entier naturel $n$ par $u_n="+un+"$.\n\n$"+L_(fu)+"=?$",vs,[B(ans,*errs)],steps,H14,draw,conds)
M(D,'O14a-exponentielle-ou-racine',Q14+'1',"Exponentielle ou racine carrée d'un quotient.",NF,'TSPE-427',1,60,[
 o14('\\dfrac{ {{eval:c*m}}n{{b;+}} }{ {{c}}n+1}',{'c':'2..5','m':'2..5;±','b':'2..9;±'},'\\mathrm{e}^{u_n}','\\mathrm{e}^{ {{m}} }',
  [('{{m}}','Limite de uₙ',LU),('+\\infty','Infini',"$u_n$ a une limite finie : $\\mathrm{e}^{u_n}$ aussi."),('\\mathrm{e}^{ {{b}} }','Premier terme',"C'est $\\mathrm{e}^{u_0}$ : on cherche la limite quand $n$ tend vers $+\\infty$.")],
  ["$"+L_('u_n')+"=\\dfrac{ {{eval:c*m}} }{ {{c}} }={{m}}$.","La fonction exponentielle est continue en ${{m}}$ : $"+L_('\\mathrm{e}^{u_n}')+"=\\mathrm{e}^{ {{m}} }$."],{'c':2,'m':-3,'b':5},["m != b"]),
 o14('\\dfrac{ {{eval:c*m^2}}n{{b;+}} }{ {{c}}n+1}',{'c':'2..4','m':'2..6','b':'2..9'},'\\sqrt{u_n}','{{m}}',
  [('{{eval:m^2}}','Limite de uₙ',LU),('+\\infty','Infini',"$u_n$ a une limite finie : $\\sqrt{u_n}$ aussi."),('\\sqrt{ {{b}} }','Premier terme',"C'est $\\sqrt{u_0}$ : on cherche la limite quand $n$ tend vers $+\\infty$.")],
  ["$"+L_('u_n')+"=\\dfrac{ {{eval:c*m^2}} }{ {{c}} }={{eval:m^2}}$.","La fonction racine carrée est continue en ${{eval:m^2}}$ : $"+L_('\\sqrt{u_n}')+"=\\sqrt{ {{eval:m^2}} }={{m}}$."],{'c':2,'m':3,'b':5},["b != m^2"]),
 o14('\\dfrac{ {{a}}n{{b;+}} }{n^2+1}',{'a':'2..9;±','b':'2..9;±'},'\\mathrm{e}^{u_n}','1',
  [('0','Limite de uₙ',LU),('+\\infty','Infini',"$u_n$ a une limite finie : $\\mathrm{e}^{u_n}$ aussi."),('\\mathrm{e}^{ {{b}} }','Premier terme',"C'est $\\mathrm{e}^{u_0}$ : on cherche la limite quand $n$ tend vers $+\\infty$.")],
  ["Le dénominateur a le plus grand degré : $"+L_('u_n')+"=0$.","La fonction exponentielle est continue en $0$ : $"+L_('\\mathrm{e}^{u_n}')+"=\\mathrm{e}^0=1$."],{'a':3,'b':5})])
def quatreval(a2,a3,a4,a6): return '{{if:k==2|%s|{{if:k==3|%s|{{if:k==4|%s|%s}}}}}}'%(a2,a3,a4,a6)
S2='\\frac{\\sqrt{2}}{2}'; S3='\\frac{\\sqrt{3}}{2}'; DM='\\frac{1}{2}'
COS=quatreval('0',DM,S2,S3); SIN=quatreval('1',S3,S2,DM)
def o14b(f,ok,no,nom,autre):
    return o14('\\dfrac{\\pi n{{b;+}} }{ {{k}}n+1}',{'k':'2|3|4|6','b':'2..9;±'},'\\%s(u_n)'%f,ok,
     [('\\frac{\\pi}{ {{k}} }','Limite de uₙ',LU),(no,'Cosinus et sinus échangés',"C'est le %s de $\\dfrac{\\pi}{ {{k}} }$ : on demande le %s."%(autre,nom))],
     ["$"+L_('u_n')+"=\\dfrac{\\pi}{ {{k}} }$.","La fonction %s est continue en $\\dfrac{\\pi}{ {{k}} }$ : $"%nom+L_('\\%s(u_n)'%f)+"=\\%s\\left(\\dfrac{\\pi}{ {{k}} }\\right)=%s$."%(f,ok)],{'k':3,'b':5})
M(D,'O14b-cosinus-ou-sinus',Q14+'2',"Cosinus ou sinus d'un quotient.",NF,'TSPE-427',2,60,[o14b('cos',COS,SIN,'cosinus','sinus'),o14b('sin',SIN,COS,'sinus','cosinus')])
# O15
Q15="Conjecturer le comportement d'une suite sur un graphique : cas "
H15="Construis l'escalier depuis $u_0$ : monte ou descends jusqu'à la courbe, puis va à l'horizontale jusqu'à la droite $y=x$, et recommence."
SENS=choix(["croissante","décroissante","ni croissante, ni décroissante"],fixe=True)
def o15(f,x0,x1,dom,vs,sens,limite,errs,steps,draw,conds=()):
    g="```courbe\nx: %s ; %s\ny: %s ; %s\ngrille: 1 ; 1\nf(x) = %s sur [%s ; %s]   rouge   nom=C_f\ng(x) = x   bleu\ntaille: moyenne\ndescription: Courbe de la fonction f et droite d'équation y = x.\n```"%(x0,x1,x0,x1,f,dom,x1)
    ok,no=sens
    return V("Une suite vérifie $u_0={{z}}$ et $u_{n+1}=f(u_n)$. Voici la courbe de $f$, en rouge, et la droite d'équation $y=x$, en bleu.\n\n"+g+"\n\nLa suite $(u_n)$ semble :\n\n"+SENS+"\n\nSa limite semble être $?$.",
      vs,[B(ok,*[(a,'Sens de variation',m) for a,m in no]),B(limite,*errs)],steps,H15,draw,conds)
U0=('{{z}}','Premier terme',"C'est $u_0$ : suis l'escalier jusqu'au bout.")
CMP="Compare $u_1=f(u_0)$ et $u_0$ : en $x={{z}}$, la courbe est-elle au-dessus de la droite ?"
MONO=("{{eval:(1-w)/2}}",[("{{eval:(1+w)/2}}",CMP),('2',"Construis quelques termes : l'escalier avance toujours dans le même sens.")])
def mono(f,vs,draw): return o15(f,'-1','{{eval:L+3}}','0',{'L':'2..5','w':'1|-1',**vs},MONO,'{{L}}',[U0],
  ["En $x={{z}}$, la courbe est {{if:w>0|au-dessus|au-dessous}} de la droite : $u_1{{if:w>0|>|<}}u_0$, et l'escalier continue dans le même sens.","Il se rapproche du point d'intersection, d'abscisse ${{L}}$ : la suite semble {{if:w>0|croissante|décroissante}}, de limite ${{L}}$."],draw)
Z={'z':'eval:(1-w)/2*(L+2)'}
M(D,'O15a-suite-monotone',Q15+'1',"Suite monotone.",N,P,2,75,[
 mono('sqrt(x+{{eval:L*(L-1)}})',Z,{'L':3,'w':1}),mono('(x+{{L}})/2',Z,{'L':4,'w':-1})])
def spirale(f,vs,draw): return o15(f,'-1','{{eval:L+4}}','0',vs,('2',[('0',"Construis $u_2$ : est-il encore plus grand que $u_1$ ?"),('1',"Construis $u_2$ : est-il encore plus petit que $u_1$ ?")]),'{{L}}',[U0],
  ["L'escalier tourne autour du point d'intersection : les termes sont tour à tour plus petits et plus grands que ${{L}}$.","La suite n'est ni croissante ni décroissante, et elle se rapproche de ${{L}}$."],draw)
M(D,'O15b-termes-de-part-et-d-autre',Q15+'2',"Termes de part et d'autre de la limite.",N,P,2,75,[
 spirale('{{eval:L*(L+1)}}/(x+1)',{'L':'2..4','s':'1|-1','z':'eval:L+s'},{'L':3,'s':-1}),
 spirale('{{eval:3*L}}/2-x/2',{'L':'2..5','s':'2|-2','z':'eval:L+s'},{'L':4,'s':-2})])
VX='(x^2+{{eval:p*q}})/{{eval:p+q}}'
PQ={'p':'1..2','h':'3..4','q':'eval:p+h'}
AUT=lambda a:('{{%s}}'%a,'Autre point',"C'est l'autre point d'intersection : l'escalier partant de ${{z}}$ ne va pas vers lui.")
DEUX="La courbe coupe la droite en deux points, d'abscisses ${{p}}$ et ${{q}}$."
FIN="En $x={{z}}$, la courbe est {{if:w>0|au-dessus|au-dessous}} de la droite : la suite semble {{if:w>0|croissante|décroissante}}. L'escalier va vers le point d'abscisse ${{%s}}$."
M(D,'O15c-deux-points-d-intersection',Q15+'3',"Deux points d'intersection : la limite dépend de u₀.",N,P,3,90,[
 o15(VX,'-1','{{eval:q+2}}','0',{**PQ,'w':'1|-1','z':'eval:p-w'},MONO,'{{p}}',[AUT('q'),U0],[DEUX,FIN%'p'],{'p':1,'h':3,'w':-1}),
 o15('x+(x-{{p}})*({{q}}-x)/{{eval:2*h}}','-1','{{eval:q+2}}','0',{**PQ,'w':'1|-1','z':'eval:(1+w)/2*(p+1)+(1-w)/2*(q+1)'},MONO,'{{q}}',[AUT('p'),U0],[DEUX,FIN%'q'],{'p':1,'h':3,'w':1}),
 o15(VX,'-1','{{eval:q+2}}','0',{**PQ,'z':'eval:q+1'},('0',[('1',CMP),('2',"Construis quelques termes : l'escalier avance toujours dans le même sens.")]),'+\\infty',[AUT('q'),AUT('p')],
  [DEUX,"En $x={{z}}$, à droite de ces deux points, la courbe est au-dessus de la droite : la suite semble croissante.","L'escalier monte sans s'arrêter : la limite semble être $+\\infty$."],{'p':1,'h':3})])
# O16
Q16="Trouver un intervalle qui contient tous les termes d'une suite : cas "
H16="Cherche un intervalle qui contient $u_0$ et tel que, si $x$ est dedans, $f(x)$ y est aussi."
def J(a,b): return '$\\left[%s\\,;%s\\right]$'%tuple('{{%s}}'%z if len(z)==1 else '{{eval:%s}}'%z for z in (a,b))
def o16(xs,vals,u0,rep,vs,steps,draw):
    # une valeur au milieu d'une flèche n'a pas d'écriture dans un tableau : elle est donnée dans une phrase
    mil=[(x,v) for x,(v,p) in zip(xs,vals) if p=='middle']
    plus="\n\nDe plus, "+' et '.join('$f(%s)=%s$'%m for m in mil)+'.' if mil else ''
    xs,vals=zip(*[(x,(v,p)) for x,(v,p) in zip(xs,vals) if p!='middle'])
    t="```variation\nvariable: x\ndomain: "+', '.join(xs)+"\n\nvariation: f(x)\n"+'\n'.join('  %s: %s, %s'%(x,v,p) for x,(v,p) in zip(xs,vals))+"\n```"
    pas0="$u_0={{%s}}$ n'est pas dans cet intervalle."%u0
    mess=[m or pas0 for _,m in rep[1:]]
    return V("Voici le tableau de variations d'une fonction $f$.\n\n"+t+plus+"\n\nUne suite vérifie $u_0={{"+u0+"}}$ et $u_{n+1}=f(u_n)$. Un intervalle qui contient tous les termes de cette suite est :\n\n"+choix([r for r,_ in rep]),
      vs,[B('0',*[(str(n+1),'Intervalle %d'%(n+1),m) for n,m in enumerate(mess)])],steps,H16,draw)
A2='{{eval:a-2}}'; A1='{{eval:a+1}}'; A_='{{a}}'; B_='{{b}}'
AB={'a':'-4..3','r':'3..5','b':'eval:a+r'}
REC="Par récurrence, tous les termes sont donc dans "
M(D,'O16a-fonction-croissante',Q16+'1',"Fonction croissante.",N,P,2,75,[
 o16([A2,A_,B_,'{{eval:b+3}}'],[('{{eval:a-1}}','bottom'),(A1,'middle'),(B_,'middle'),('{{eval:b+4}}','top')],'a',
  [(J('a','b'),''),(J('a+1','b'),None),(J('a-2','a+1'),"Calcule $u_1$, puis place $u_2=f(u_1)$ : il dépasse ${{eval:a+1}}$."),(J('b','b+3'),None)],AB,
  ["$f$ est croissante : si ${{a}}\\leqslant x\\leqslant {{b}}$, alors ${{eval:a+1}}\\leqslant f(x)\\leqslant {{b}}$, donc $f(x)$ est dans "+J('a','b')+".","$u_0={{a}}$ est dans cet intervalle. "+REC+J('a','b')+"."],{'a':-1,'r':4}),
 o16([A2,A_,B_,'{{eval:b+3}}'],[('{{eval:a-1}}','bottom'),(A_,'middle'),('{{eval:b-1}}','middle'),('{{eval:b+2}}','top')],'b',
  [(J('a','b'),''),(J('a','b-1'),None),(J('b-1','b+3'),"Calcule $u_1$, puis place $u_2=f(u_1)$ : il est plus petit que ${{eval:b-1}}$."),(J('a-2','a'),None)],AB,
  ["$f$ est croissante : si ${{a}}\\leqslant x\\leqslant {{b}}$, alors ${{a}}\\leqslant f(x)\\leqslant {{eval:b-1}}$, donc $f(x)$ est dans "+J('a','b')+".","$u_0={{b}}$ est dans cet intervalle. "+REC+J('a','b')+"."],{'a':-1,'r':4})])
M(D,'O16b-fonction-decroissante-ou-non-monotone',Q16+'2',"Fonction décroissante ou non monotone.",N,P,3,90,[
 o16([A2,A_,B_,'{{eval:b+2}}'],[('{{eval:b+3}}','top'),(B_,'middle'),(A1,'middle'),('{{eval:a-1}}','bottom')],'a',
  [(J('a','b'),''),(J('a+1','b'),None),(J('a-2','a+1'),"Calcule $u_1=f({{a}})$ : il n'est pas dans cet intervalle."),(J('b','b+2'),None)],AB,
  ["$f$ est décroissante : si ${{a}}\\leqslant x\\leqslant {{b}}$, alors ${{eval:a+1}}\\leqslant f(x)\\leqslant {{b}}$, donc $f(x)$ est dans "+J('a','b')+".","$u_0={{a}}$ est dans cet intervalle. "+REC+J('a','b')+"."],{'a':-1,'r':4}),
 o16([A_,'{{c}}','{{d}}'],[('{{eval:a+2}}','bottom'),('{{m}}','top'),(A1,'bottom')],'a',
  [(J('a','m'),''),(J('a+1','m'),None),(J('a','a+2'),"Calcule $u_1$, puis place $u_2=f(u_1)$ : il dépasse ${{eval:a+2}}$."),(J('c','m'),None)],
  {'a':'-4..3','r':'3..4','c':'eval:a+r','s':'1..2','m':'eval:c+s','d':'eval:m+2'},
  ["Sur "+J('a','d')+", $f(x)$ reste entre ${{eval:a+1}}$ et ${{m}}$ : si $x$ est dans "+J('a','m')+", $f(x)$ y est aussi.","$u_0={{a}}$ est dans cet intervalle. "+REC+J('a','m')+"."],{'a':-1,'r':3,'s':1})])
# O17
Q17="Trouver la limite d'une suite convergente : cas "
H17="$f$ est continue : quelle équation la limite $\\ell$ vérifie-t-elle ?"
def o17(u0,f,adm,vs,ans,errs,steps,draw,conds=(),hint=H17):
    return V("La suite $(u_n)$ est définie par $u_0="+u0+"$ et $u_{n+1}="+f+"$. "+adm+"\n\n$"+L_('u_n')+"=?$",vs,[B(ans,*errs)],steps,hint,draw,conds)
POS="On admet que tous ses termes sont positifs et qu'elle converge."
NEG=lambda a:(a,'Solution négative',"Tous les termes sont positifs : la limite ne peut pas être négative.")
AUTRE=lambda a,m:(a,'Autre solution',m)
M(D,'O17a-racine-carree',Q17+'1',"Avec une racine carrée.",N,P,2,90,[
 o17('0','\\sqrt{ {{p}}u_n+{{q}} }',POS,{'r':'3..7','s':'1..5','p':'eval:r-s','q':'eval:r*s'},'{{r}}',[NEG('-{{s}}')],
  ["La limite $\\ell$ vérifie $\\ell=\\sqrt{ {{p}}\\ell+{{q}} }$, donc $\\ell^2-{{p}}\\ell-{{q}}=0$.","Les solutions sont ${{r}}$ et $-{{s}}$. Comme $\\ell\\geqslant 0$, $\\ell={{r}}$."],{'r':5,'s':2},["r-s >= 2"]),
 o17('0','\\sqrt{ {{q}}-{{p}}u_n}',POS,{'r':'3..7','p':'2..3','q':'eval:r^2+p*r'},'{{r}}',[NEG('{{eval:-r-p}}')],
  ["La limite $\\ell$ vérifie $\\ell=\\sqrt{ {{q}}-{{p}}\\ell}$, donc $\\ell^2+{{p}}\\ell-{{q}}=0$.","Les solutions sont ${{r}}$ et ${{eval:-r-p}}$. Comme $\\ell\\geqslant 0$, $\\ell={{r}}$."],{'r':4,'p':2})])
CARRE='\\dfrac{u_n^2+{{eval:p*q}} }{ {{eval:p+q}} }'; INV='{{eval:p+q}}-\\dfrac{ {{eval:p*q}} }{u_n}'
EC="La limite $\\ell$ vérifie $\\ell=\\dfrac{\\ell^2+{{eval:p*q}} }{ {{eval:p+q}} }$, donc $\\ell^2-{{eval:p+q}}\\ell+{{eval:p*q}}=0$."
EI="La limite $\\ell$ vérifie $\\ell={{eval:p+q}}-\\dfrac{ {{eval:p*q}} }{\\ell}$, donc $\\ell^2-{{eval:p+q}}\\ell+{{eval:p*q}}=0$."
E0="La limite $\\ell$ vérifie $\\ell=\\dfrac{\\ell^2}{ {{q}} }$, donc $\\ell(\\ell-{{q}})=0$."
KQ={'p':'1..5','h':'2..5','q':'eval:p+h'}
def dans(a,b): return "On admet que tous ses termes sont dans $\\left[%s\\,;%s\\right]$ et qu'elle converge."%(a,b)
HI="Résous $f(\\ell)=\\ell$ : une seule des deux solutions est dans l'intervalle."
OUT="Cette solution n'est pas dans l'intervalle qui contient tous les termes."
M(D,'O17b-choisir-avec-l-intervalle',Q17+'2',"Deux solutions : choisir avec l'intervalle.",N,P,2,120,[
 o17('0',CARRE,dans('0','{{p}}'),KQ,'{{p}}',[AUTRE('{{q}}',OUT)],[EC,"Les solutions sont ${{p}}$ et ${{q}}$. Seule ${{p}}$ est dans $\\left[0\\,;{{p}}\\right]$ : $\\ell={{p}}$."],{'p':2,'h':3},hint=HI),
 o17('{{eval:q+2}}',INV,dans('{{eval:p+1}}','{{eval:q+2}}'),KQ,'{{q}}',[AUTRE('{{p}}',OUT)],[EI,"Les solutions sont ${{p}}$ et ${{q}}$. Seule ${{q}}$ est dans $\\left[{{eval:p+1}}\\,;{{eval:q+2}}\\right]$ : $\\ell={{q}}$."],{'p':2,'h':3},hint=HI),
 o17('{{eval:q-1}}','\\dfrac{u_n^2}{ {{q}} }',dans('0','{{eval:q-1}}'),{'q':'3..9'},'0',[AUTRE('{{q}}',OUT)],[E0,"Les solutions sont $0$ et ${{q}}$. Seule $0$ est dans $\\left[0\\,;{{eval:q-1}}\\right]$ : $\\ell=0$."],{'q':5},hint=HI)])
def sens(s): return "On admet qu'elle est %s et qu'elle converge."%s
HS="Résous $f(\\ell)=\\ell$, puis compare chaque solution à $u_0$ : la suite monte-t-elle ou descend-elle ?"
DEC="La suite est décroissante : sa limite ne peut pas être plus grande que $u_0$."; CRO="La suite est croissante : sa limite ne peut pas être plus petite que $u_0$."
M(D,'O17c-choisir-avec-le-sens-de-variation',Q17+'3',"Deux solutions : choisir avec u₀ et le sens de variation.",N,P,3,120,[
 o17('{{eval:q-1}}',CARRE,sens('décroissante'),KQ,'{{p}}',[AUTRE('{{q}}',DEC)],[EC,"Les solutions sont ${{p}}$ et ${{q}}$. La suite décroît à partir de ${{eval:q-1}}$, donc $\\ell\\leqslant {{eval:q-1}}$ : $\\ell={{p}}$."],{'p':2,'h':3},hint=HS),
 o17('{{eval:p+1}}',INV,sens('croissante'),KQ,'{{q}}',[AUTRE('{{p}}',CRO)],[EI,"Les solutions sont ${{p}}$ et ${{q}}$. La suite croît à partir de ${{eval:p+1}}$, donc $\\ell\\geqslant {{eval:p+1}}$ : $\\ell={{q}}$."],{'p':2,'h':3},hint=HS),
 o17('{{eval:q-1}}','\\dfrac{u_n^2}{ {{q}} }',sens('décroissante'),{'q':'3..9'},'0',[AUTRE('{{q}}',DEC)],[E0,"Les solutions sont $0$ et ${{q}}$. La suite décroît à partir de ${{eval:q-1}}$, donc $\\ell\\leqslant {{eval:q-1}}$ : $\\ell=0$."],{'q':5},hint=HS)])
# O18 : f croissante sur [a ; b], une borne est le point fixe l, l'autre est u0
Q18="Mener l'étude complète d'une suite : cas "
CD=choix(["croissante","décroissante"],fixe=True)
def o18(carre,a,b,l,u0,autre,monte):
    fx='\\dfrac{x^2+{{eval:p*q}} }{ {{eval:p+q}} }' if carre else '{{eval:p+q}}-\\dfrac{ {{eval:p*q}} }{x}'
    der='\\dfrac{2x}{ {{eval:p+q}} }' if carre else '\\dfrac{ {{eval:p*q}} }{x^2}'
    I='\\left[%s\\,;%s\\right]'%(a,b); s=['croissante','décroissante'][not monte]
    ef=('{{eval:%s^2+p*q}}'%l,'Division oubliée',"Il reste à diviser par ${{eval:p+q}}$.") if carre else ('{{%s}}'%autre,'Soustraction oubliée',"C'est $\\dfrac{ {{eval:p*q}} }{ {{%s}} }$ : il reste à le soustraire de ${{eval:p+q}}$."%l)
    ok,no=('0','1') if monte else ('1','0')
    return V("La suite $(u_n)$ est définie par $u_0=%s$ et $u_{n+1}=f(u_n)$, avec $f(x)=%s$.\n\n**1.** Sur $%s$, la fonction $f$ est :\n\n"%(u0,fx,I)+CD
      +"\n\n**2.** $f({{%s}})=?$. Avec les variations de $f$, on démontre alors par récurrence que tous les termes de la suite sont dans $%s$.\n\n**3.** La suite $(u_n)$ est :\n\n"%(l,I)+CD
      +"\n\n**4.** Elle converge, car elle est :\n\n"+choix(["croissante et majorée","décroissante et minorée"],fixe=True)+"\n\n**5.** $"+L_('u_n')+"=?$",KQ,
      [B('0',('1','Variations de f',"Calcule $f'(x)$ et cherche son signe sur $%s$."%I)),B('{{%s}}'%l,ef),
       B(ok,(no,'Sens de variation',"Compare $u_1$ et $u_0$ : comme $f$ est croissante, tous les termes suivants se rangent dans le même ordre.")),
       B(ok,(no,'Mauvaise borne',"Reprends le sens de variation : une suite croissante doit être majorée, une suite décroissante doit être minorée.")),
       B('{{%s}}'%l,('{{%s}}'%autre,'Autre solution',"Cette solution de $f(\\ell)=\\ell$ n'est pas dans $%s$."%I))],
      ["$f'(x)=%s$ est positif sur $%s$ : $f$ est croissante."%(der,I),"$f({{%s}})={{%s}}$ et $f(%s)$ est dans $%s$. Comme $f$ est croissante, si $x$ est dans $%s$, $f(x)$ y est aussi ; et $u_0$ y est."%(l,l,u0,I,I),
       "$u_1=f(%s)%su_0$ et $f$ est croissante : par récurrence, la suite est %s. Elle est %s par ${{%s}}$, donc elle converge."%(u0,'>' if monte else '<',s,'majorée' if monte else 'minorée',l),
       "$f$ est continue, donc $\\ell=f(\\ell)$, soit $\\ell^2-{{eval:p+q}}\\ell+{{eval:p*q}}=0$ : les solutions sont ${{p}}$ et ${{q}}$. Seule ${{%s}}$ est dans $%s$."%(l,I)],
      "Suis l'ordre des questions : chaque réponse sert à la suivante.",{'p':2,'h':3})
M(D,'O18a-suite-croissante',Q18+'1',"Suite croissante majorée, questions enchaînées.",N,P,3,300,[
 o18(True,'0','{{p}}','p','0','q',True),o18(False,'{{eval:p+1}}','{{q}}','q','{{eval:p+1}}','p',True)])
M(D,'O18b-suite-decroissante',Q18+'2',"Suite décroissante minorée, questions enchaînées.",N,P,3,300,[
 o18(True,'{{p}}','{{eval:q-1}}','p','{{eval:q-1}}','q',False),o18(False,'{{q}}','{{eval:q+2}}','q','{{eval:q+2}}','p',False)])

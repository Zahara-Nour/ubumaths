from lib import *
# Étudier une fonction (O16, O17, O18)
opp=lambda r:('{{eval:-%s}}'%r,'Signe',"Résous l'équation $f'(x)=0$ : attention au signe.")
def der(fp,t,bl,vs,j,st,cond=(),extra=()):
    return V("Une fonction $f$ est dérivable sur $\\mathbb{R}$, et sa dérivée est $f'(x)="+fp+"$.\n\nComplète le tableau de signes de $f'(x)$.\n\n"+t,vs,bl,st+[sol(t)],"Une exponentielle est toujours strictement positive : cherche le signe de l'autre facteur.",{},cond,j,extra)
def sg1(r,c): return tab('-inf, ?{{%s}}, +inf'%r,[("f'(x)",['-inf,{{%s}}: ?'%r+s_('-(%s)'%c),'{{%s}}: z'%r,'{{%s}},+inf: ?'%r+s_(c)])])
POS="Une exponentielle est toujours strictement positive"
AV=lambda c:"{{if:%s>0|négatif avant ${{r}}$, positif après|positif avant ${{r}}$, négatif après}}"%c
KX=ex('{{k}}x')
M('etudier','O16d-signe-derivee-avec-exponentielle',"Étudier le signe d'une dérivée : cas 4","Dérivée donnée, avec une exponentielle.",VE,'TCOMP-231',2,75,[
 der('\\left({{a}}x{{eval:-a*r;+}}\\right)'+KX,sg1('r','a'),[E(opp('r')),E0,E0],{'a':'2..6;±','r':'1..6;±','k':'2..4;±'},['{{r}}',s_('-a'),s_('a')],
  [POS+" : $f'(x)$ est du signe de ${{a}}x{{eval:-a*r;+}}$.","Ce facteur s'annule en ${{r}}$ ; il est "+AV('a')+"."],extra=[('signes inversés',['{{r}}',s_('a'),s_('-a')])]),
 der('\\left({{eval:s*x^2-s*(p+q)*x+s*p*q}}\\right)'+KX,tab('-inf, ?{{p}}, ?{{q}}, +inf',[("f'(x)",['-inf,{{p}}: ?'+s_('s'),'{{p}}: z','{{p}},{{q}}: ?'+s_('-s'),'{{q}}: z','{{q}},+inf: ?'+s_('s')])]),
  [E(('{{q}}','Ordre',"Les valeurs de $x$ se rangent dans l'ordre croissant.")),E(('{{p}}','Ordre',"Les valeurs de $x$ se rangent dans l'ordre croissant.")),E0,E0,E0],{'x':'x|x','s':'1|-1','p':'-4..3','h':'1..5','q':'eval:p+h','k':'2..4;±'},['{{p}}','{{q}}',s_('s'),s_('-s'),s_('s')],
  [POS+" : $f'(x)$ est du signe du trinôme.","Ses racines sont ${{p}}$ et ${{q}}$ ; il est {{if:s>0|négatif|positif}} entre les racines, {{if:s>0|positif|négatif}} ailleurs."],['p != 0','q != 0','p+q != 0'],[('signes inversés',['{{p}}','{{q}}',s_('-s'),s_('s'),s_('-s')])]),
 der('{{a}}\\left('+ex('x{{eval:-r;+}}')+'-1\\right)',sg1('r','a'),[E(opp('r'),('0','Exposant nul',"L'exponentielle vaut $1$ quand son exposant est nul : résous $x{{eval:-r;+}}=0$.")),E0,E0],{'a':'2..6;±','r':'1..6;±'},['{{r}}',s_('-a'),s_('a')],
  ["$"+ex('x{{eval:-r;+}}')+"=1$ quand $x{{eval:-r;+}}=0$, donc $f'(x)$ s'annule en ${{r}}$.","Avant ${{r}}$, l'exponentielle est plus petite que $1$ ; après, elle est plus grande. On multiplie par ${{a}}$ : $f'(x)$ est "+AV('a')+"."],extra=[('signes inversés',['{{r}}',s_('a'),s_('-a')])])])
def ar(c): return w(UP,DN,c)
def fon(f,cons,t,bl,vs,j,st,h,cond=(),extra=(),dom='sur $\\mathbb{R}$'):
    return V(soit(f,dom)+"\n\n"+cons+"\n\n"+t,vs,bl,st+[sol(t)],h,{},cond,j,extra)
C17="Étudie le signe de $f'(x)$, puis complète le tableau de variations de $f$."
U='{{eval:w*x^2-2*w*r*x+w*r^2+t}}'
YE=lambda t,m:(t,'Exponentielle oubliée',m)
def une(r,c,v): return tab('-inf, ?{{%s}}, +inf'%r,[("f'(x)",['-inf,{{%s}}: ?'%r+s_('-(%s)'%c),'{{%s}}: z'%r,'{{%s}},+inf: ?'%r+s_(c)])],['{{%s}}: ?'%r+v+', '+bt(c),'-inf,{{%s}}: ?flèche'%r,'{{%s}},+inf: ?flèche'%r])
XR=ex('x{{eval:-r;+}}')
H17="Dérive avec la formule de la composée, puis cherche quels facteurs sont toujours positifs."
VZ=('{{eval:p^4}}','Valeur en 0',"C'est $f(0)$ : ici, $u(x)$ est nul.")
M('etudier','O17d-tableau-d-une-composee',"Dresser un tableau de variations : cas 4","Exponentielle ou carré d'une fonction.",VE,'TCOMP-231',3,180,[
 fon(ex(U),C17,une('r','w',ex('{{t}}')),[E(opp('r')),E0,E0,E0,E(YE('{{t}}',"C'est la valeur de l'exposant en ${{r}}$ : prends son exponentielle.")),E0],{'x':'x|x','w':'1|-1','r':'1..4;±','t':'-3|-2|2|3|4'},['{{r}}',s_('-w'),s_('w'),ar('-w'),e+'^{ {{t}} }',ar('w')],
  ["$f'(x)=\\left({{eval:2*w*x-2*w*r}}\\right)"+ex(U)+"$.","Une exponentielle est toujours strictement positive : $f'(x)$ est du signe de ${{eval:2*w*x-2*w*r}}$, qui s'annule en ${{r}}$. L'exposant vaut alors ${{t}}$."],H17,['w*r^2+t != 0'],[('variations inversées',['{{r}}',s_('w'),s_('-w'),ar('w'),e+'^{ {{t}} }',ar('-w')])]),
 fon('\\left(x^2-{{eval:p^2}}\\right)^2',C17,tab('-inf, ?-{{p}}, ?0, ?{{p}}, +inf',[("f'(x)",['-inf,-{{p}}: ?-','-{{p}}: z','-{{p}},0: ?+','0: z','0,{{p}}: ?-','{{p}}: z','{{p}},+inf: ?+'])],['-{{p}}: ?0, bottom','0: ?{{eval:p^4}}, top','{{p}}: ?0, bottom','-inf,-{{p}}: ?flèche','-{{p}},0: ?flèche','0,{{p}}: ?flèche','{{p}},+inf: ?flèche']),
  [E(('-{{eval:p^2}}','Racine carrée oubliée',"Résous $x^2={{eval:p^2}}$."),('{{p}}','Ordre',"Les valeurs de $x$ se rangent dans l'ordre croissant.")),E(('{{p}}','Ordre',"Les valeurs de $x$ se rangent dans l'ordre croissant.")),E(('{{eval:p^2}}','Racine carrée oubliée',"Résous $x^2={{eval:p^2}}$."))]+[E0]*4+[E0,E(VZ),E0,E(('{{eval:p^2}}','Carré oublié',"C'est la valeur sans son signe de $u(0)$ : il reste à élever au carré."),('{{eval:-p^2}}','Carré oublié',"C'est $u(0)$ : il reste à élever au carré.")),E0,E(VZ),E0],{'p':'1..4'},['-{{p}}','0','{{p}}','-','+','-','+',DN,'0',UP,'{{eval:p^4}}',DN,'0',UP],
  ["$f=u^2$ avec $u(x)=x^2-{{eval:p^2}}$, donc $f'(x)=4x\\left(x^2-{{eval:p^2}}\\right)$.","$x$ s'annule en $0$ ; $x^2-{{eval:p^2}}$ s'annule en $-{{p}}$ et en ${{p}}$, et il est négatif entre les deux. On termine par la règle des signes."],"Dans $2\\,u'(x)\\,u(x)$, aucun des deux facteurs n'est de signe constant : étudie-les tous les deux.",['p > 1']),
 fon('\\left('+XR+'-1\\right)^2',C17,une('r','1','0'),[E(opp('r')),E0,E0,E0,E(('1','Carré ou soustraction oubliés',"En ${{r}}$, l'exponentielle vaut $1$ : il reste à soustraire $1$.")),E0],{'r':'1..6;±'},['{{r}}','-','+',DN,'0',UP],
  ["$f=u^2$ avec $u(x)="+XR+"-1$, donc $f'(x)=2"+XR+"\\left("+XR+"-1\\right)$.","$2"+XR+"$ est strictement positif : $f'(x)$ est du signe de $"+XR+"-1$, qui s'annule en ${{r}}$, négatif avant, positif après."],H17,extra=[('variations inversées',['{{r}}','+','-',UP,'0',DN])])])
# O18 : tableaux complets, limites sans forme indéterminée
C18="Complète son tableau de variations, limites comprises."
ii=lambda c:w('+inf','-inf',c); il=lambda c:w(PI,MI,c)
def inter(f,t,bl,vs,j,st,cond=()): return fon(f,C18,t,bl,vs,j,st,"Que devient le quotient quand $x$ est très grand ? et quand $x$ est très proche de ${{a}}$, à gauche puis à droite ?",cond,dom=Rs('a'))
LB=lambda:E(('0','Constante oubliée',"C'est le quotient qui tend vers $0$ : il reste ${{b}}$."))
LI=lambda c:E((il('-(%s)'%c),'Signe',"Vérifie le signe du dénominateur de ce côté de ${{a}}$, puis celui de ${{k}}$."),('{{b}}','Quotient oublié',"Près de ${{a}}$, on divise par un nombre très proche de $0$ : le quotient devient très grand."))
VS={'a':'1..5;±','b':'1..6;±','k':'2..9;±'}
def tdb(s1,s2,g,d):  # signes de f' à gauche et à droite, limites à gauche et à droite de a
    return tab('-inf, {{a}}, +inf',[("f'(x)",['-inf,{{a}}: ?'+s_(s1),'{{a}}: ||','{{a}},+inf: ?'+s_(s2)])],['-inf: ?{{b}}, '+bt(s1),'{{a}}: ||, ?'+ii(g)+', '+tb(s1)+', ?'+ii(d)+', '+bt(s2),'+inf: ?{{b}}, '+tb(s2),'-inf,{{a}}: ?flèche','{{a}},+inf: ?flèche'])
XA='x{{eval:-a;+}}'
M('etudier','O18b-tableau-complet-valeur-interdite',"Dresser un tableau de variations complet : cas 2","Fonction avec une valeur interdite, limites comprises.",'Limites de fonctions','TCOMP-230',3,210,[
 inter('{{b}}+'+fr('{{k}}',XA),tdb('-k','-k','-k','k'),[E0,E0,LB(),E0,LI('-k'),LI('k'),E0,LB()],VS,[s_('-k'),s_('-k'),'{{b}}',ar('-k'),il('-k'),il('k'),ar('-k'),'{{b}}'],
  ["$f'(x)="+fr('{{eval:-k}}','\\left('+XA+'\\right)^2')+"$ est toujours {{if:k>0|négatif|positif}}.","En $-\\infty$ et en $+\\infty$, le quotient tend vers $0$, donc $f(x)$ tend vers ${{b}}$.","$"+XA+"$ est négatif à gauche de ${{a}}$ et positif à droite : $f(x)$ tend vers $"+il('-k')+"$ à gauche et vers $"+il('k')+"$ à droite."]),
 inter('{{b}}+'+fr('{{k}}','\\left('+XA+'\\right)^2'),tdb('k','-k','k','k'),[E0,E0,LB(),E0,LI('k'),LI('k'),E0,LB()],VS,[s_('k'),s_('-k'),'{{b}}',ar('k'),il('k'),il('k'),ar('-k'),'{{b}}'],
  ["$f'(x)="+fr('{{eval:-2*k}}','\\left('+XA+'\\right)^3')+"$. Un cube a le signe du nombre élevé au cube : $f'(x)$ est {{if:k>0|positif avant ${{a}}$, négatif après|négatif avant ${{a}}$, positif après}}.","En $-\\infty$ et en $+\\infty$, le quotient tend vers $0$, donc $f(x)$ tend vers ${{b}}$.","Un carré est positif : des deux côtés de ${{a}}$, $f(x)$ tend vers $"+il('k')+"$."])])
XC='\\left('+XA+'\\right)^2'
def expo(sg,ln,lt,c,errs,phr):
    F_='{{b}}{{k;+}}'+ex(sg+XC); t=tab('-inf, ?{{a}}, +inf',[("f'(x)",['-inf,{{a}}: ?'+s_('-(%s)'%c),'{{a}}: z','{{a}},+inf: ?'+s_(c)])],['-inf: ?'+lt+', '+tb(c),'{{a}}: ?{{eval:b+k}}, '+bt(c),'+inf: ?'+lt+', '+tb(c),'-inf,{{a}}: ?flèche','{{a}},+inf: ?flèche'])
    m=('{{b}}',"Exponentielle nulle","En ${{a}}$, l'exposant est nul : l'exponentielle vaut $1$, pas $0$.")
    return fon(F_,C18,t,[E(opp('a')),E0,E0,E(*errs),E0,E(m),E0,E(*errs)],{**VS},['{{a}}',s_('-(%s)'%c),s_(c),ln,ar('-(%s)'%c),'{{eval:b+k}}',ar(c),ln],phr,"Cherche d'abord ce que devient l'exposant.",['b+k != 0'])
M('etudier','O18c-tableau-complet-exponentielle-d-un-carre',"Dresser un tableau de variations complet : cas 3","Exponentielle d'une fonction, limites comprises.",'Limites de fonctions','TCOMP-230',3,210,[
 expo('-','{{b}}','{{b}}','-k',[('{{eval:b+k}}','Exponentielle égale à 1',"L'exposant tend vers $-\\infty$ : l'exponentielle tend vers $0$, pas vers $1$."),(il('-k'),"Limite de l'exposant","C'est l'exposant qui tend vers l'infini : que devient son exponentielle ?")],
  ["$f'(x)={{eval:-2*k}}\\left("+XA+"\\right)"+ex('-'+XC)+"$ : il s'annule en ${{a}}$, où $f({{a}})={{b}}{{k;+}}={{eval:b+k}}$.","En $-\\infty$ et en $+\\infty$, l'exposant tend vers $-\\infty$, l'exponentielle vers $0$, et $f(x)$ vers ${{b}}$."]),
 expo('',il('k'),ii('k'),'k',[(il('-k'),'Signe',"L'exponentielle tend vers $+\\infty$ : elle est multipliée par ${{k}}$."),('{{b}}','Exponentielle nulle',"L'exposant tend vers $+\\infty$ : l'exponentielle aussi.")],
  ["$f'(x)={{eval:2*k}}\\left("+XA+"\\right)"+ex(XC)+"$ : il s'annule en ${{a}}$, où $f({{a}})={{b}}{{k;+}}={{eval:b+k}}$.","En $-\\infty$ et en $+\\infty$, l'exposant et l'exponentielle tendent vers $+\\infty$, donc $f(x)$ tend vers $"+il('k')+"$."])])

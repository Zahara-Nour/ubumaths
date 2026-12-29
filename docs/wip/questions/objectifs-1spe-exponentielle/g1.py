"""Calculer avec l'exponentielle : 13 modèles (objectifs 1 à 4). Usage : python3 g1.py, puis specs.sh calculer."""
from lib import *
D='1spe-objectifs-exponentielle-calculer'
P94='1SPE-294'
def cx(a,b): return '{{eval:%s}}x{{eval:%s;+}}'%(a,b)
def EXP(l,vs,bl,st,h,dr,cond=()): return V('$$'+l+'='+e+'^{?}$$',vs,[bl],st,h,dr,cond)
AJ="Dans un produit d'exponentielles, les exposants s'ajoutent."
SO="Dans un quotient d'exponentielles, les exposants se soustraient."
MU="Pour une puissance d'exponentielle, les exposants se multiplient."
# O1
T1='Écrire une seule exponentielle : cas %d'
H1="$"+e+"^{a}\\times "+e+"^{b}="+e+"^{a+b}$, $\\dfrac{"+e+"^{a}}{"+e+"^{b}}="+e+"^{a-b}$ et $\\left("+e+"^{a}\\right)^{n}="+e+"^{na}$."
M(D,'O1a-une-exponentielle-produit',T1%1,"Produit d'exponentielles.",EP,P94,1,45,[
 EXP(ex('{{a}}x{{b;+}}')+'\\times '+ex('{{c}}x{{d;+}}'),{'a':'2..7','b':'1..9;±','c':'2..7;±','d':'1..9;±'},
  B(cx('a+c','b+d'),(cx('a*c','b*d'),'Exposants multipliés',AJ),(cx('a-c','b-d'),'Exposants soustraits',AJ),(cx('a+c','b-d'),'Signe',"Vérifie les signes quand tu ajoutes ${{b}}$ et ${{d}}$.")),
  ["On ajoute les exposants : ${{a}}x{{b;+}}{{c;+}}x{{d;+}}$.","L'exposant est $"+cx('a+c','b+d')+"$."],H1,{'a':5,'b':-1,'c':2,'d':4},['abs(a+c) > 1','b+d != 0','b != d','a != c','abs(a-c) != 1']),
 EXP(e+'\\times '+ex('{{a}}x{{b;+}}'),{'a':'2..7;±','b':'1..9;±'},
  B(cx('a','b+1'),('{{a}}x{{b;+}}','e oublié',"$"+e+"="+e+"^{1}$ : il faut ajouter $1$ à l'exposant."),(cx('a+1','b'),'1 ajouté au mauvais terme',"$"+e+"="+e+"^{1}$ : on ajoute $1$, pas $x$."),(cx('a','b-1'),'Soustraction',AJ)),
  ["$"+e+"="+e+"^{1}$, et on ajoute les exposants : $1{{if:a>0|+|}}{{a}}x{{b;+}}$.","L'exposant est $"+cx('a','b+1')+"$."],H1,{'a':4,'b':2},['b != -1','b != 1','a != -2','a != -1']),
 EXP(ex('{{a}}x')+'\\times '+ex('{{b}}-{{c}}x'),{'a':'2..9','b':'2..9','c':'2..9'},
  B(cx('a-c','b'),(cx('a+c','b'),'Signe',"Le second exposant contient $-{{c}}x$ : garde son signe moins."),('{{eval:a*b}}x{{eval:-a*c}}x^2','Exposants multipliés',AJ)),
  ["On ajoute les exposants : ${{a}}x+{{b}}-{{c}}x$.","L'exposant est $"+cx('a-c','b')+"$."],H1,{'a':7,'b':3,'c':2},['abs(a-c) > 1'])])
PAR="On soustrait tout l'exposant du dénominateur : le signe de ${{d}}$ change aussi."
M(D,'O1b-une-exponentielle-quotient',T1%2,"Quotient, avec un exposant ax + b au dénominateur.",EP,P94,2,60,[
 EXP(fr(ex('{{a}}x{{c;+}}'),ex('{{b}}x{{d;+}}')),{'a':'4..9','b':'2..7','c':'1..9;±','d':'1..9;±'},
  B(cx('a-b','c-d'),(cx('a-b','c+d'),'Parenthèses oubliées',PAR),(cx('a+b','c+d'),'Exposants ajoutés',SO),(cx('b-a','d-c'),'Soustraction inversée',"On soustrait l'exposant du dénominateur à celui du numérateur.")),
  ["On soustrait les exposants : ${{a}}x{{c;+}}-\\left({{b}}x{{d;+}}\\right)$.","L'exposant est $"+cx('a-b','c-d')+"$."],H1,{'a':5,'b':2,'c':1,'d':-3},['c != d','c+d != 0','abs(a-b) > 1']),
 EXP(fr(ex('{{a}}x'),ex('{{b}}x{{d;+}}')),{'a':'4..9;±','b':'2..7','d':'1..9;±'},
  B(cx('a-b','-d'),(cx('a-b','d'),'Parenthèses oubliées',PAR),(cx('a+b','d'),'Exposants ajoutés',SO),(cx('b-a','d'),'Soustraction inversée',"On soustrait l'exposant du dénominateur à celui du numérateur.")),
  ["On soustrait les exposants : ${{a}}x-\\left({{b}}x{{d;+}}\\right)$.","L'exposant est $"+cx('a-b','-d')+"$."],H1,{'a':7,'b':3,'d':4},['abs(a-b) > 1','abs(a+b) > 1']),
 EXP(fr(e,ex('{{b}}x{{d;+}}')),{'b':'2..9','d':'2..9;±'},
  B(cx('-b','1-d'),(cx('-b','1+d'),'Parenthèses oubliées',PAR),(cx('b','d+1'),'Exposants ajoutés',SO),(cx('-b','-d'),'e oublié',"$"+e+"="+e+"^{1}$ : l'exposant du numérateur est $1$, pas $0$.")),
  ["$"+e+"="+e+"^{1}$, et on soustrait les exposants : $1-\\left({{b}}x{{d;+}}\\right)$.","L'exposant est $"+cx('-b','1-d')+"$."],H1,{'b':2,'d':5},['d != -1'])])
M(D,'O1c-une-exponentielle-puissance-inverse',T1%3,"Puissance ou inverse d'une exponentielle.",EP,P94,1,45,[
 EXP('\\left('+ex('{{a}}x{{b;+}}')+'\\right)^{ {{n}} }',{'a':'2..5;±','b':'1..6;±','n':'2..4'},
  B(cx('n*a','n*b'),(cx('n*a','b'),'Un seul terme multiplié',"La puissance ${{n}}$ multiplie tout l'exposant, ${{b}}$ compris."),(cx('a','b+n'),'Exposants ajoutés',MU),(cx('a','b'),'Puissance oubliée',MU)),
  ["On multiplie l'exposant par ${{n}}$ : ${{n}}\\left({{a}}x{{b;+}}\\right)$.","L'exposant est $"+cx('n*a','n*b')+"$."],H1,{'a':2,'b':-5,'n':3},['b+n != 0','b+n != n*b']),
 EXP(fr('1',ex('{{a}}x{{b;+}}')),{'a':'2..9;±','b':'1..9;±'},
  B(cx('-a','-b'),(cx('-a','b'),'Un seul signe changé',"L'opposé de l'exposant change les deux signes, celui de ${{b}}$ compris."),(cx('a','b'),'Signe oublié',"Un inverse donne l'exposant opposé."),(fr('1','{{a}}x{{b;+}}'),"Inverse de l'exposant","On prend l'opposé de l'exposant, pas son inverse.")),
  ["L'inverse de $"+e+"^{A}$ est $"+e+"^{-A}$ : l'exposant est $-\\left({{a}}x{{b;+}}\\right)$.","L'exposant est $"+cx('-a','-b')+"$."],"$\\dfrac{1}{"+e+"^{A}}="+e+"^{-A}$.",{'a':4,'b':-1}),
 EXP(fr('1','\\left('+ex('{{a}}x')+'\\right)^{ {{n}} }'),{'a':'2..6;±','n':'2..5'},
  B('{{eval:-n*a}}x',('{{eval:n*a}}x','Signe oublié',"Un inverse donne l'exposant opposé."),('{{eval:-a-n}}x','Exposants ajoutés',MU),('{{eval:-a}}x','Puissance oubliée',MU)),
  ["$\\left("+ex('{{a}}x')+"\\right)^{ {{n}} }="+ex('{{eval:n*a}}x')+"$.","L'inverse a pour exposant l'opposé : ${{eval:-n*a}}x$."],H1,{'a':3,'n':2},['n*a != a+n','a+n != 0','abs(a+n) != 1'])])
# O2
T2='Développer avec des exponentielles : cas %d'; DR='Développe et réduis.'
SOM={}
def DEV(l,vs,ans,errs,st,h,dr,cond=(),rec=None): return V('$$'+l+'=?$$',vs,[B(ans,*errs,**SOM)],st,h,dr,cond,extra=[('énoncé recopié',[rec],'bad_form')] if rec else ())
def k_(c): return '{{if:%s==1||{{if:%s==-1|-|{{eval:%s}}}}}}'%(c,c,c)
H2a="Multiplie l'exponentielle par chaque terme de la parenthèse : les exposants s'ajoutent."
M(D,'O2a-developper-exponentielle-en-facteur',T2%1,"Une exponentielle devant une parenthèse.",EP,P94,1,60,[
 DEV(ex('{{k}}x')+'\\left('+ex('{{m}}x')+'{{a;+}}\\right)',{'k':'2..4','m':'2..5','a':'2..9;±'},ex('{{eval:k+m}}x')+'{{a;+}}'+ex('{{k}}x'),
  [(ex('{{eval:k*m}}x')+'{{a;+}}'+ex('{{k}}x'),'Exposants multipliés',AJ),(ex('{{eval:k+m}}x')+'{{a;+}}','Second terme non multiplié',"Multiplie aussi ${{a}}$ par $"+ex('{{k}}x')+"$."),(ex('{{eval:k+m}}x')+'{{eval:a*k;+}}x','Exponentielle perdue',"${{a}}\\times"+ex('{{k}}x')+"$ reste un produit : l'exposant ne descend pas.")],
  ["$"+ex('{{k}}x')+"\\times "+ex('{{m}}x')+"="+ex('{{eval:k+m}}x')+"$.","On obtient $"+ex('{{eval:k+m}}x')+"{{a;+}}"+ex('{{k}}x')+"$."],H2a,{'k':2,'m':3,'a':-4},['k*m != k+m'],ex('2x')+'('+ex('3x')+'-4)'),
 DEV(ex('{{k}}x')+'\\left({{a}}-'+ex('-{{k}}x')+'\\right)',{'k':'2..6','a':'2..9'},'{{a}}'+ex('{{k}}x')+'-1',
  [('{{a}}'+ex('{{k}}x'),'Produit pris pour 0',"$"+ex('{{k}}x')+"\\times "+ex('-{{k}}x')+"="+e+"^{0}=1$, pas $0$."),('{{a}}'+ex('{{k}}x')+'+1','Signe',"Il y a un signe moins devant $"+ex('-{{k}}x')+"$."),('{{a}}'+ex('{{k}}x')+'-'+ex('-{{k}}x'),'Second terme non multiplié',"Multiplie aussi $"+ex('-{{k}}x')+"$ par $"+ex('{{k}}x')+"$.")],
  ["$"+ex('{{k}}x')+"\\times "+ex('-{{k}}x')+"="+e+"^{0}=1$.","On obtient ${{a}}"+ex('{{k}}x')+"-1$."],H2a,{'k':2,'a':5},(),ex('2x')+'(5-'+ex('-2x')+')'),
 DEV(ex('-x')+'\\left('+ex('{{m}}x')+'{{a;+}}\\right)',{'m':'3..7','a':'2..9;±'},ex('{{eval:m-1}}x')+'{{a;+}}'+ex('-x'),
  [(ex('-{{m}}x')+'{{a;+}}'+ex('-x'),'Exposants multipliés',AJ),(ex('{{eval:m+1}}x')+'{{a;+}}'+ex('-x'),"Signe de l'exposant","On ajoute $-x$ et ${{m}}x$ : l'exposant diminue."),(ex('{{eval:m-1}}x')+'{{a;+}}','Second terme non multiplié',"Multiplie aussi ${{a}}$ par $"+ex('-x')+"$.")],
  ["$"+ex('-x')+"\\times "+ex('{{m}}x')+"="+ex('{{eval:m-1}}x')+"$.","On obtient $"+ex('{{eval:m-1}}x')+"{{a;+}}"+ex('-x')+"$."],H2a,{'m':3,'a':4},(),ex('-x')+'('+ex('3x')+'+4)')],consigne=DR)
H2b="Utilise $(A+B)^2=A^2+2AB+B^2$ ou $(A-B)^2=A^2-2AB+B^2$. Le carré de $"+e+"^{u}$ est $"+e+"^{2u}$."
def CAR(sg,k,dr):
    u={'1':'x','-1':'-x','k':'{{k}}x'}[k]; u2={'1':'2x','-1':'-2x','k':'{{eval:2*k}}x'}[k]
    X1=ex(u); X2=ex(u2); q='{{eval:a^2}}'; o={'+':'-','-':'+'}[sg]
    vs={'a':'2..9'}
    if k=='k': vs['k']='2..5'
    errs=[(X2+'+'+q if sg=='+' else X2+'-'+q,'Double produit oublié',"$(A%sB)^2$ contient aussi le double produit $%s2AB$."%(sg,'' if sg=='+' else '-')),
          (X2+sg+'{{a}}'+X1+'+'+q,'Double oublié',"Le terme du milieu est le double du produit."),
          (X2+'+{{eval:2*a}}'+X1+'+{{eval:2*a}}' if sg=='+' else X2+'-{{eval:2*a}}'+X1+'-'+q,'Dernier terme',"Le dernier terme est le carré de ${{a}}$ : ${{a}}^2="+q+"$.")]
    return DEV('\\left('+X1+sg+'{{a}}\\right)^2',vs,X2+sg+'{{eval:2*a}}'+X1+'+'+q,errs,
      ["$\\left("+X1+"\\right)^2="+X2+"$ et $2\\times {{a}}"+X1+"={{eval:2*a}}"+X1+"$.","On obtient $"+X2+sg+"{{eval:2*a}}"+X1+"+"+q+"$."],H2b,dr,['a != 2'],'('+X1.replace('{{k}}',str(dr.get('k','')))+sg+str(dr['a'])+')^2')
M(D,'O2b-developper-carre',T2%2,"Carré d'une somme ou d'une différence.",EP,P94,2,75,[CAR('+','1',{'a':3}),CAR('-','1',{'a':5}),CAR('-','k',{'a':3,'k':2}),CAR('+','-1',{'a':4})],consigne=DR)
H2c="Fais les quatre produits. $"+e+"^{x}\\times "+ex('-x')+"="+e+"^{0}$ : combien cela vaut-il ?"
def PP(u,mu,vs,dr,cond):
    X1=ex(u); X2=ex(mu)
    return DEV('\\left('+X1+'{{a;+}}\\right)\\left('+X2+'{{b;+}}\\right)',vs,'{{b}}'+X1+'{{a;+}}'+X2+'{{eval:1+a*b;+}}',
     [('{{b}}'+X1+'{{a;+}}'+X2+'{{eval:a*b;+}}','Un produit oublié',"$"+X1+"\\times "+X2+"="+e+"^{0}=1$ : ce produit n'est pas nul."),
      ('{{b}}'+X1+'{{a;+}}'+X2+'{{eval:1-a*b;+}}','Signe',"Vérifie le signe de ${{a}}\\times{{b;()}}$."),
      ('{{eval:1+a*b}}','Deux produits oubliés',"Il y a quatre produits à faire : chaque terme de la première parenthèse par chaque terme de la seconde.")],
     ["$"+X1+"\\times "+X2+"="+e+"^{0}=1$ et ${{a}}\\times{{b;()}}={{eval:a*b}}$.","On obtient ${{b}}"+X1+"{{a;+}}"+X2+"{{eval:1+a*b;+}}$."],H2c,dr,cond)
M(D,'O2c-developper-deux-parentheses',T2%3,"Deux parenthèses, avec deux exponentielles inverses.",EP,P94,2,90,[
 PP('x','-x',{'a':'2..7;±','b':'2..7;±'},{'a':-3,'b':2},['a+b != 0']),
 PP('{{k}}x','-{{k}}x',{'a':'2..7;±','b':'2..7;±','k':'2..5'},{'a':4,'b':3,'k':2},['a+b != 0'])],consigne=DR)
# O3
H3a="Par quoi faut-il multiplier le facteur écrit pour retrouver chaque terme ?"
def FA(l,f,vs,ans,errs,st,h,dr,cond=()): return V('$$'+l+'='+f+'(?)$$',vs,[B(ans,*errs)],st,h,dr,cond)
M(D,'O3a-completer-une-factorisation',"Compléter une factorisation avec des exponentielles","Le facteur commun est donné, la parenthèse est à compléter.",EP,P94,1,60,[
 FA('{{a}}x'+ex('{{k}}x')+'{{b;+}}'+ex('{{k}}x'),ex('{{k}}x'),{'a':'2..9','b':'2..9;±','k':'2..5;±'},'{{a}}x{{b;+}}',
  [('{{a}}{{b;+}}','x oublié',"Le premier terme laisse ${{a}}x$ dans la parenthèse."),('{{a}}x','Terme oublié',"Le deuxième terme laisse ${{b}}$ dans la parenthèse."),('{{a}}x{{b;+}}'+ex('{{k}}x'),'Facteur gardé',"Le facteur $"+ex('{{k}}x')+"$ est déjà devant la parenthèse.")],
  ["$"+ex('{{k}}x')+"$ est un facteur commun aux deux termes.","La parenthèse contient ${{a}}x{{b;+}}$."],H3a,{'a':3,'b':-5,'k':2},['a+b != 0']),
 FA(ex('{{p}}x')+'{{a;+}}'+ex('{{q}}x'),ex('{{q}}x'),{'p':'4..8','q':'2..5','a':'2..9;±'},ex('{{eval:p-q}}x')+'{{a;+}}',
  [(ex('{{p}}x')+'{{a;+}}','Terme recopié',"$"+ex('{{p}}x')+"="+ex('{{q}}x')+"\\times "+ex('{{eval:p-q}}x')+"$ : les exposants s'ajoutent."),(ex('{{eval:p-q}}x')+'{{a;+}}'+ex('{{q}}x'),'Facteur gardé',"Le facteur $"+ex('{{q}}x')+"$ est déjà devant la parenthèse."),(ex('{{eval:p-q}}x'),'Terme oublié',"Le deuxième terme laisse ${{a}}$ dans la parenthèse.")],
  ["$"+ex('{{p}}x')+"="+ex('{{q}}x')+"\\times "+ex('{{eval:p-q}}x')+"$.","La parenthèse contient $"+ex('{{eval:p-q}}x')+"{{a;+}}$."],H3a,{'p':5,'q':2,'a':-2},['p-q > 1']),
 FA(ex('{{k}}x')+'{{a;+}}'+ex('-{{m}}x'),ex('-{{m}}x'),{'k':'2..5','m':'2..5','a':'2..9;±'},ex('{{eval:k+m}}x')+'{{a;+}}',
  [(ex('{{k}}x')+'{{a;+}}','Terme recopié',"$"+ex('{{k}}x')+"="+ex('-{{m}}x')+"\\times "+ex('{{eval:k+m}}x')+"$ : les exposants s'ajoutent."),(ex('{{eval:k+m}}x'),'Terme oublié',"Le deuxième terme laisse ${{a}}$ dans la parenthèse."),(ex('{{eval:k+m}}x')+'{{a;+}}'+ex('-{{m}}x'),'Facteur gardé',"Le facteur $"+ex('-{{m}}x')+"$ est déjà devant la parenthèse.")],
  ["$"+ex('{{k}}x')+"="+ex('-{{m}}x')+"\\times "+ex('{{eval:k+m}}x')+"$.","La parenthèse contient $"+ex('{{eval:k+m}}x')+"{{a;+}}$."],H3a,{'k':2,'m':3,'a':4})])
T3='Factoriser avec des exponentielles : cas %d'
PRO=dict(requiredForm='product'); FAC='Factorise.'
def FF(l,vs,ans,errs,st,h,dr,cond=()): return V('$$'+l+'=?$$',vs,[B(ans,*errs,**PRO)],st,h,dr,cond,extra=[('énoncé recopié',[res(l,{k:str(v) for k,v in dr.items()})],'bad_form')])
H3b="Quel facteur apparaît dans les deux termes ?"
M(D,'O3b-factoriser-exponentielle-commune',T3%1,"Une exponentielle en facteur commun.",EP,P94,1,60,[
 FF('x'+ex('x')+'{{b;+}}'+ex('x'),{'b':'2..9;±'},'(x{{b;+}})'+ex('x'),[('x'+ex('x')+'({{b;+}})'.replace(';+',''),'Somme changée en produit',"Il y a une somme dans la parenthèse : $x{{b;+}}$."),('(x{{eval:-b;+}})'+ex('x'),'Signe',"Garde le signe de ${{b}}$ dans la parenthèse."),('(x{{b;+}})'+ex('2x'),'Facteur compté deux fois',"Le facteur commun ne s'écrit qu'une fois : $"+ex('x')+"$.")],
  ["$"+ex('x')+"$ est un facteur commun aux deux termes.","On obtient $(x{{b;+}})"+ex('x')+"$."],H3b,{'b':-3}),
 FF('{{a}}x'+ex('{{k}}x')+'{{b;+}}'+ex('{{k}}x'),{'a':'2..9','b':'1..9;±','k':'2..5;±'},'({{a}}x{{b;+}})'+ex('{{k}}x'),[('({{a}}x{{eval:-b;+}})'+ex('{{k}}x'),'Signe',"Garde le signe de ${{b}}$ dans la parenthèse."),('({{a}}x{{b;+}})'+ex('{{eval:2*k}}x'),'Facteur compté deux fois',"Le facteur commun ne s'écrit qu'une fois : $"+ex('{{k}}x')+"$."),('({{eval:a+b}})x'+ex('{{k}}x'),'Termes mal regroupés',"${{a}}x$ et ${{b}}$ ne s'ajoutent pas : la parenthèse contient ${{a}}x{{b;+}}$.")],
  ["$"+ex('{{k}}x')+"$ est un facteur commun aux deux termes.","On obtient $({{a}}x{{b;+}})"+ex('{{k}}x')+"$."],H3b,{'a':2,'b':5,'k':-3},['b != 1','b != -1','abs(a+b) > 1','gcd(a,b) == 1']),
 FF('{{b}}'+ex('{{k}}x')+'-x'+ex('{{k}}x'),{'b':'2..9','k':'2..5;±'},'({{b}}-x)'+ex('{{k}}x'),[('({{b}}+x)'+ex('{{k}}x'),'Signe',"Le second terme est soustrait : garde le signe moins dans la parenthèse."),('({{b}}-x)'+ex('{{eval:2*k}}x'),'Facteur compté deux fois',"Le facteur commun ne s'écrit qu'une fois : $"+ex('{{k}}x')+"$."),('-{{b}}x'+ex('{{k}}x'),'Différence changée en produit',"Il y a une différence dans la parenthèse : ${{b}}-x$.")],
  ["$"+ex('{{k}}x')+"$ est un facteur commun aux deux termes.","On obtient $({{b}}-x)"+ex('{{k}}x')+"$."],H3b,{'b':4,'k':2})],consigne=FAC)
H3c="Écris l'exponentielle qui a le plus grand exposant comme un produit de deux exponentielles."
M(D,'O3c-factoriser-deux-exposants',T3%2,"Deux exponentielles d'exposants différents.",EP,P94,2,75,[
 FF(ex('{{p}}x')+'{{a;+}}'+ex('x'),{'p':'3..7','a':'2..9;±'},ex('x')+'('+ex('{{eval:p-1}}x')+'{{a;+}})',[(ex('x')+'('+ex('{{p}}x')+'{{a;+}})','Exposants',"$"+ex('{{p}}x')+"="+ex('x')+"\\times "+ex('{{eval:p-1}}x')+"$ : les exposants s'ajoutent."),(ex('x')+'('+ex('{{eval:p-1}}x')+'{{eval:-a;+}})','Signe',"Garde le signe de ${{a}}$ dans la parenthèse."),(ex('x')+'({{p}}{{a;+}})','Exponentielle perdue',"$"+ex('{{p}}x')+"$ n'est pas ${{p}}"+ex('x')+"$.")],
  ["$"+ex('{{p}}x')+"="+ex('x')+"\\times "+ex('{{eval:p-1}}x')+"$ : $"+ex('x')+"$ est un facteur commun.","On obtient $"+ex('x')+"\\left("+ex('{{eval:p-1}}x')+"{{a;+}}\\right)$."],H3c,{'p':3,'a':-2},['p+a != 0']),
 FF('{{a}}'+ex('{{p}}x')+'{{b;+}}'+ex('{{q}}x'),{'a':'2..7','b':'2..9;±','p':'4..8','q':'2..5'},ex('{{q}}x')+'({{a}}'+ex('{{eval:p-q}}x')+'{{b;+}})',[(ex('{{q}}x')+'({{a}}'+ex('{{p}}x')+'{{b;+}})','Exposants',"$"+ex('{{p}}x')+"="+ex('{{q}}x')+"\\times "+ex('{{eval:p-q}}x')+"$ : les exposants s'ajoutent."),(ex('{{q}}x')+'({{a}}'+ex('{{eval:p-q}}x')+'{{eval:-b;+}})','Signe',"Garde le signe de ${{b}}$ dans la parenthèse."),('{{eval:a+b}}'+ex('{{eval:p+q}}x'),'Termes ajoutés',"Une somme d'exponentielles ne se réduit pas : cherche un facteur commun.")],
  ["$"+ex('{{p}}x')+"="+ex('{{q}}x')+"\\times "+ex('{{eval:p-q}}x')+"$ : $"+ex('{{q}}x')+"$ est un facteur commun.","On obtient $"+ex('{{q}}x')+"\\left({{a}}"+ex('{{eval:p-q}}x')+"{{b;+}}\\right)$."],H3c,{'a':3,'b':-5,'p':5,'q':2},['p-q > 1','abs(a+b) > 1','gcd(a,b) == 1'])],consigne=FAC)
H3d="$"+ex('2x')+"$ est le carré de $"+ex('x')+"$ : pense à une identité remarquable."
IDR="$A^2-B^2=(A-B)(A+B)$ : les deux facteurs n'ont pas le même signe."
q='{{eval:a^2}}'
def DC(u2,u,vs,dr,cond=()):
    X1=ex(u); X2=ex(u2)
    return FF(X2+'-'+q,vs,'('+X1+'-{{a}})('+X1+'+{{a}})',[('('+X1+'-{{a}})^2','Carré',IDR),('('+X1+'-'+q+')('+X1+'+'+q+')','Racine oubliée',"$"+q+"={{a}}^2$ : c'est ${{a}}$ qui va dans les parenthèses."),('('+X2+'-{{a}})('+X2+'+{{a}})','Exposant non divisé',"$"+X2+"$ est le carré de $"+X1+"$.")],
     ["$"+X2+"=\\left("+X1+"\\right)^2$ et $"+q+"={{a}}^2$.","Avec $A^2-B^2=(A-B)(A+B)$ : $\\left("+X1+"-{{a}}\\right)\\left("+X1+"+{{a}}\\right)$."],H3d,dr,cond)
M(D,'O3d-factoriser-identite-remarquable',T3%3,"Une identité remarquable.",EP,P94,2,75,[
 DC('2x','x',{'a':'2..9'},{'a':3}),
 DC('{{eval:2*k}}x','{{k}}x',{'a':'2..9','k':'2..5'},{'a':5,'k':2}),
 FF(q+'-'+ex('2x'),{'a':'2..9'},'({{a}}-'+ex('x')+')({{a}}+'+ex('x')+')',[('({{a}}-'+ex('x')+')^2','Carré',IDR),('('+q+'-'+ex('x')+')('+q+'+'+ex('x')+')','Racine oubliée',"$"+q+"={{a}}^2$ : c'est ${{a}}$ qui va dans les parenthèses."),('('+ex('x')+'-{{a}})('+ex('x')+'+{{a}})','Ordre inversé',"C'est ${{a}}^2$ moins le carré de $"+ex('x')+"$ : ${{a}}$ vient en premier.")],
  ["$"+q+"={{a}}^2$ et $"+ex('2x')+"=\\left("+ex('x')+"\\right)^2$.","Avec $A^2-B^2=(A-B)(A+B)$ : $\\left({{a}}-"+ex('x')+"\\right)\\left({{a}}+"+ex('x')+"\\right)$."],H3d,{'a':4})],consigne=FAC)
# O4
VF=choix(['vraie','fausse'],fixe=True)
def EG(l,r,ok,msg,vs,st,h,dr,cond=()): return V("Pour tout réel $x$, l'égalité $"+l+"="+r+"$ est :\n\n"+VF,vs,[B('0' if ok else '1',('1' if ok else '0','Égalité vraie' if ok else 'Égalité fausse',msg))],st,h,dr,cond)
EX=ex('x')
M(D,'O4a-egalite-vraie-ou-fausse',"Juger une égalité avec des exponentielles","Une seule égalité, vraie ou fausse.",EP,P94,1,30,[
 EG('\\left('+EX+'\\right)^{ {{k}} }',ex('{{k}}x'),1,MU,{'k':'2..9'},["Pour une puissance, les exposants se multiplient : $\\left("+EX+"\\right)^{ {{k}} }="+ex('{{k}}x')+"$.","L'égalité est vraie."],"Que deviennent les exposants dans une puissance d'exponentielle ?",{'k':3}),
 EG(EX+'+'+ex('{{k}}x'),ex('{{eval:k+1}}x'),0,"Les exposants s'ajoutent dans un produit, pas dans une somme.",{'k':'2..9'},["Pour $x=0$, le membre de gauche vaut $1+1=2$ et celui de droite vaut $1$.","L'égalité est fausse."],"Essaie avec $x=0$.",{'k':2}),
 EG(EX+'\\times '+EX,ex('x^2'),0,"Dans un produit, les exposants s'ajoutent : $x+x=2x$, pas $x^2$.",{'z':'1'},["$"+EX+"\\times "+EX+"="+ex('x+x')+"="+ex('2x')+"$.","L'égalité est fausse."],"Que deviennent les exposants dans un produit d'exponentielles ?",{'z':1}),
 EG(fr('1',ex('{{k}}x')),ex('-{{k}}x'),1,"L'inverse d'une exponentielle a l'exposant opposé.",{'k':'2..9'},["L'inverse de $"+e+"^{A}$ est $"+e+"^{-A}$.","L'égalité est vraie."],"Calcule $"+ex('{{k}}x')+"\\times "+ex('-{{k}}x')+"$.",{'k':4}),
 EG(ex('-{{k}}x'),'-'+ex('{{k}}x'),0,"Une exponentielle est toujours positive : le membre de droite est négatif.",{'k':'2..9'},["$"+ex('-{{k}}x')+">0$ et $-"+ex('{{k}}x')+"<0$.","L'égalité est fausse."],"Quel est le signe de chaque membre ?",{'k':3}),
 EG(ex('x+{{a}}'),EX+'+'+ex('{{a}}'),0,"L'exponentielle d'une somme est un produit, pas une somme.",{'a':'2..9'},["$"+ex('x+{{a}}')+"="+EX+"\\times "+ex('{{a}}')+"$.","L'égalité est fausse."],"L'exponentielle d'une somme est-elle une somme ou un produit ?",{'a':2}),
 EG(ex('{{k}}x')+'+'+ex('{{k}}x'),'2'+ex('{{k}}x'),1,"On ajoute deux fois le même nombre, donc on le multiplie par $2$.",{'k':'2..9'},["$A+A=2A$, avec $A="+ex('{{k}}x')+"$.","L'égalité est vraie."],"Pose $A="+ex('{{k}}x')+"$ : à quoi est égal $A+A$ ?",{'k':3})])
T4="Cocher les expressions égales : cas %d"
H4="Écris chaque expression sous la forme d'une seule exponentielle, quand c'est possible."
def CO(A,ok,ko,vs,st,dr,cond=()):
    return V("Coche toutes les expressions égales à $"+A+"$ pour tout réel $x$.\n\n"+choix(['$'+t+'$' for t in ok]+['$'+t+'$' for t,_,_ in ko],plus=True),vs,[B(';'.join(str(i) for i in range(len(ok))),*[(str(len(ok)+i),l,m) for i,(_,l,m) in enumerate(ko)])],st,H4,dr,cond)
CAR2="L'exposant de $\\left("+EX+"\\right)^{ {{k}} }$ est ${{k}}x$ : c'est un produit, pas une puissance de $x$."
SOMM="Les exposants s'ajoutent dans un produit, pas dans une somme."
KDEV="L'exposant ne descend pas devant l'exponentielle."
M(D,'O4b-expressions-egales-exposant-positif',T4%1,"Plusieurs bonnes réponses.",EP,P94,2,60,[
 CO(ex('2x'),['\\left('+EX+'\\right)^2',EX+'\\times '+EX,fr(ex('{{m}}x'),ex('{{eval:m-2}}x'))],[(ex('x^2'),"Carré de l'exposant","$"+ex('2x')+"$ a pour exposant $2x$, pas $x^2$."),(EX+'+'+EX,'Somme',SOMM),('2'+EX,'Coefficient',KDEV)],{'m':'4..9'},
  ["$\\left("+EX+"\\right)^2="+EX+"\\times "+EX+"="+ex('2x')+"$ et $"+fr(ex('{{m}}x'),ex('{{eval:m-2}}x'))+"="+ex('2x')+"$.","$"+EX+"+"+EX+"=2"+EX+"$, qui n'est pas $"+ex('2x')+"$."],{'m':5}),
 CO(ex('{{k}}x'),['\\left('+EX+'\\right)^{ {{k}} }',ex('{{eval:k-1}}x')+'\\times '+EX],[(ex('x^{{k}}'),"Puissance de l'exposant",CAR2),(ex('{{eval:k-1}}x')+'+'+EX,'Somme',SOMM),('{{k}}'+EX,'Coefficient',KDEV)],{'k':'3..6'},
  ["$\\left("+EX+"\\right)^{ {{k}} }="+ex('{{k}}x')+"$ et $"+ex('{{eval:k-1}}x')+"\\times "+EX+"="+ex('{{k}}x')+"$.","Les trois autres ne donnent pas $"+ex('{{k}}x')+"$ pour tout $x$."],{'k':3}),
 CO(ex('{{k}}x+{{a}}'),[ex('{{k}}x')+'\\times '+ex('{{a}}'),ex('{{a}}')+'\\left('+EX+'\\right)^{ {{k}} }'],[(ex('{{k}}x')+'+'+ex('{{a}}'),'Somme',"L'exponentielle d'une somme est un produit."),(ex('{{eval:k*a}}x'),'Exposants multipliés',AJ),('\\left('+ex('x+{{a}}')+'\\right)^{ {{k}} }','Puissance sur tout',"La puissance multiplierait aussi ${{a}}$ par ${{k}}$.")],{'k':'2..5','a':'2..7'},
  ["$"+ex('{{k}}x+{{a}}')+"="+ex('{{k}}x')+"\\times "+ex('{{a}}')+"$ et $\\left("+EX+"\\right)^{ {{k}} }="+ex('{{k}}x')+"$.","$\\left("+ex('x+{{a}}')+"\\right)^{ {{k}} }="+ex('{{k}}x+{{eval:k*a}}')+"$."],{'k':3,'a':2})])
OPP="Une exponentielle est toujours positive : le signe moins de l'exposant ne passe pas devant."
M(D,'O4c-expressions-egales-exposant-negatif',T4%2,"Plusieurs bonnes réponses.",EP,P94,2,60,[
 CO(ex('-x'),[fr('1',EX),fr(EX,ex('2x')),ex('{{m}}x')+'\\times '+ex('-{{eval:m+1}}x')],[('-'+EX,'Opposé',OPP),(ex('1/x'),"Inverse de l'exposant","L'exposant de $\\dfrac{1}{"+EX+"}$ est $-x$, l'opposé de $x$, pas son inverse."),(fr('1',ex('-x')),'Inverse de trop',"L'inverse de $"+ex('-x')+"$ est $"+EX+"$.")],{'m':'2..6'},
  ["$\\dfrac{1}{"+EX+"}="+ex('-x')+"$, $"+fr(EX,ex('2x'))+"="+ex('x-2x')+"="+ex('-x')+"$ et ${{m}}x-{{eval:m+1}}x=-x$.","Les trois autres ne donnent pas $"+ex('-x')+"$ pour tout $x$."],{'m':3}),
 CO(ex('-{{k}}x'),[fr('1',ex('{{k}}x')),'\\left('+ex('-x')+'\\right)^{ {{k}} }'],[('-'+ex('{{k}}x'),'Opposé',OPP),(ex('1/({{k}}x)'),"Inverse de l'exposant","On prend l'opposé de l'exposant, pas son inverse."),(fr('1',ex('-{{k}}x')),'Inverse de trop',"L'inverse de $"+ex('-{{k}}x')+"$ est $"+ex('{{k}}x')+"$.")],{'k':'2..6'},
  ["$\\dfrac{1}{"+ex('{{k}}x')+"}="+ex('-{{k}}x')+"$ et $\\left("+ex('-x')+"\\right)^{ {{k}} }="+ex('-{{k}}x')+"$.","Les trois autres ne donnent pas $"+ex('-{{k}}x')+"$ pour tout $x$."],{'k':2}),
 CO(ex('{{a}}-{{k}}x'),[fr(ex('{{a}}'),ex('{{k}}x')),ex('{{a}}')+'\\times '+ex('-{{k}}x')],[(ex('{{a}}')+'-'+ex('{{k}}x'),'Différence',"L'exponentielle d'une différence est un quotient."),(fr(ex('{{k}}x'),ex('{{a}}')),'Quotient inversé',"L'exposant soustrait va au dénominateur."),(fr(ex('{{a}}'),ex('-{{k}}x')),'Signe',"Diviser par $"+ex('-{{k}}x')+"$ ajoute ${{k}}x$ à l'exposant.")],{'k':'2..6','a':'2..7'},
  ["$"+ex('{{a}}-{{k}}x')+"="+fr(ex('{{a}}'),ex('{{k}}x'))+"="+ex('{{a}}')+"\\times "+ex('-{{k}}x')+"$.","Les trois autres ne donnent pas $"+ex('{{a}}-{{k}}x')+"$ pour tout $x$."],{'k':2,'a':3})])

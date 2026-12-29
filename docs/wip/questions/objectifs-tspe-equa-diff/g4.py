# Groupe 4 « Résoudre une équation y′ = ay + f » : O19 à O22
from lib import *; from lib import _draw
D='tspe-objectifs-equa-diff-ay-plus-f'
axe=ex('{{a}}x'); axm=ex('{{eval:-a}}x'); ek=ex('{{k}}x')
EQ="On considère l'équation différentielle (E) :\n\n$$%s$$\n\n"
CE="$x\\mapsto C"+e+"^{ax}$"
# O19 : choisir la démarche ; mêmes quatre choix, dans le même ordre
DE=["Chercher les primitives d'une fonction","Écrire directement les fonctions "+CE,"Chercher la solution constante, puis lui ajouter les fonctions "+CE,"Partir d'une solution particulière non constante, puis lui ajouter les fonctions "+CE]
WD=["On cherche des primitives quand l'équation s'écrit $y'=f$, sans $y$.","On écrit directement ces fonctions quand l'équation s'écrit $y'=ay$, sans autre terme.","Il y a une solution constante non nulle quand l'équation s'écrit $y'=ay+b$, avec $b$ un nombre non nul.","On part d'une solution non constante quand l'équation s'écrit $y'=ay+f$, avec une fonction $f$ non constante."]
FO=["y'=f","y'=ay","y'=ay+b","y'=ay+f"]
H19="Isole d'abord $y'$. Regarde ensuite s'il reste $y$ dans le second membre, et ce qui s'y ajoute."
def dm(eq,i,iso,vs,dr,dt=SR,cond=()):
    return V(EQ%eq+"Quelle est la démarche la plus directe pour trouver toutes les solutions de (E) "+dt+" ?\n\n"+choix(DE,fixe=True),vs,[B(str(i),*[(str(j),'Démarche %d'%(j+1),WD[j]) for j in range(4) if j!=i])],[("On isole $y'$ : $"+iso+"$. " if iso else "")+"L'équation s'écrit $"+FO[i]+"$.",DE[i]+"."],H19,dr,cond)
T19="Choisir la démarche pour résoudre une équation différentielle : cas %d"
M(D,'O19a-equation-y-prime-egal-f',T19%1,"Équation y′ = f.",NF,'TSPE-470',2,45,[
 dm("y'={{a}}x"+ex('x^2'),0,'',{'a':'2..9'},{'a':3}),
 dm("y'-{{a}}\\cos x={{b}}",0,"y'={{a}}\\cos x+{{b}}",{'a':'2..9','b':'2..9'},{'a':3,'b':2}),
 dm("{{p}}y'+{{eval:p*a}}x={{eval:p*b}}",0,"y'={{eval:-a}}x+{{b}}",{'p':'2..5','a':'2..5','b':'2..5'},{'p':2,'a':3,'b':4})])
M(D,'O19b-equation-y-prime-egal-ay',T19%2,"Équation y′ = ay.",NA,'TSPE-470',2,45,[
 dm("y'={{a}}y",1,'',{'a':'2..9;±'},{'a':-3}),
 dm("y'+{{a}}y=0",1,"y'={{eval:-a}}y",{'a':'2..9'},{'a':4}),
 dm("{{p}}y'={{eval:p*a}}y",1,"y'={{a}}y",{'p':'2..5','a':'2..5;±'},{'p':2,'a':3})])
M(D,'O19c-equation-y-prime-egal-ay-plus-b',T19%3,"Équation y′ = ay + b.",NB,'TSPE-470',2,45,[
 dm("y'={{a}}y{{b;+}}",2,'',{'a':'2..9;±','b':'2..9;±'},{'a':-3,'b':5}),
 dm("y'+{{a}}y={{b}}",2,"y'={{eval:-a}}y{{b;+}}",{'a':'2..9','b':'2..9;±'},{'a':4,'b':3}),
 dm("{{p}}y'-{{eval:p*b}}={{eval:p*a}}y",2,"y'={{a}}y+{{b}}",{'p':'2..5','a':'2..5;±','b':'2..5'},{'p':2,'a':3,'b':4})])
M(D,'O19d-equation-y-prime-egal-ay-plus-f',T19%4,"Équation y′ = ay + f, avec f non constante.",NY,'TSPE-470',2,45,[
 dm("y'={{a}}y{{b;+}}x",3,'',{'a':'2..9;±','b':'2..9;±'},{'a':-3,'b':5}),
 dm("y'+{{a}}y={{b}}"+ex('x'),3,"y'={{eval:-a}}y+{{b}}"+ex('x'),{'a':'2..9','b':'2..9'},{'a':4,'b':3}),
 dm("y'-{{b}}\\sin x={{a}}y",3,"y'={{a}}y+{{b}}\\sin x",{'a':'2..9;±','b':'2..9'},{'a':2,'b':3})])
# O20 : solution particulière de forme donnée
T20="Trouver une solution particulière de forme donnée : cas %d"
def gp(eq,forme,avec,ans,errs,vs,st,h,dr,cond=()):
    return V(EQ%eq+"Une fonction $g$ de la forme $g(x)="+forme+"$, avec "+avec+", est solution de (E) sur $\\mathbb{R}$. Elle est définie par :\n\n$g(x)=?$",vs,[B(ans,*errs)],st,h,dr,cond)
DO=("Dérivée oubliée","Tu as remplacé $y'$ par $0$ : la dérivée de $x\\mapsto px+q$ est $p$.")
SG="Écris l'égalité obtenue en remplaçant $y$ et $y'$, puis vérifie les signes."
H20="Calcule $g'(x)$, puis remplace $y$ par $g(x)$ et $y'$ par $g'(x)$ dans l'équation. L'égalité doit être vraie pour tout $x$."
pq='$p$ et $q$ réels'
M(D,'O20a-fonction-affine',T20%1,"Solution affine.",NY,'TSPE-470',3,120,[
 gp("y'={{a}}y{{eval:-a*p;+}}x{{eval:p-a*q;+}}",'px+q',pq,'{{p}}x{{q;+}}',[('{{p}}x{{eval:q-p/a;+}}',*DO),('{{eval:-p}}x{{eval:-q;+}}','Signe',SG),('{{p}}x{{eval:q-2*p/a;+}}','Signe de la dérivée',"Le signe de $p$ est faux dans l'équation qui donne $q$ : $p=aq+\\ldots$, à résoudre pas à pas.")],{'a':'2..4;±','p':'2..5;±','q':'2..5;±'},
  ["$g'(x)=p$. On remplace : $p={{a}}(px+q){{eval:-a*p;+}}x{{eval:p-a*q;+}}$ pour tout $x$.","Les termes en $x$ : ${{a}}p{{eval:-a*p;+}}=0$, donc $p={{p}}$.","Les constantes : ${{p}}={{a}}q{{eval:p-a*q;+}}$, donc $q={{q}}$. Ainsi $g(x)={{p}}x{{q;+}}$."],H20,{'a':2,'p':4,'q':3},['p != a*q','a*q != p','q*a != 2*p']),
 gp("y'+{{a}}y={{eval:a*p}}x{{eval:p+a*q;+}}",'px+q',pq,'{{p}}x{{q;+}}',[('{{p}}x{{eval:q+p/a;+}}',*DO),('{{eval:-p}}x{{eval:-q;+}}','Signe',SG)],{'a':'2..4','p':'2..5;±','q':'2..5;±'},
  ["$g'(x)=p$. On remplace : $p+{{a}}(px+q)={{eval:a*p}}x{{eval:p+a*q;+}}$ pour tout $x$.","Les termes en $x$ : ${{a}}p={{eval:a*p}}$, donc $p={{p}}$.","Les constantes : ${{p}}+{{a}}q={{eval:p+a*q}}$, donc $q={{q}}$. Ainsi $g(x)={{p}}x{{q;+}}$."],H20,{'a':2,'p':4,'q':3},['p+a*q != 0'])],LIBRE)
cA='$A$ réel'
M(D,'O20b-exponentielle-autre-exposant',T20%2,"Solution de la forme Aeᵏˣ.",NY,'TSPE-470',3,90,[
 gp("y'={{a}}y{{eval:A*(k-a);+}}"+ek,'A'+ek,cA,'{{A}}'+ek,[('{{eval:-A}}'+ek,'Signe',SG),('{{eval:A*(k-a)}}'+ek,'Coefficient recopié',"Le coefficient de l'équation n'est pas $A$ : remplace $y$ et $y'$, puis résous l'équation en $A$."),('{{eval:A*(k-a)/(1-a)}}'+ek,'Facteur k oublié',"La dérivée de $x\\mapsto A"+ek+"$ est $x\\mapsto{{k}}A"+ek+"$.")],{'a':'2..5;±','k':'2..5;±','A':'2..5;±'},
  ["$g'(x)={{k}}A"+ek+"$. On remplace : ${{k}}A"+ek+"={{a}}A"+ek+"{{eval:A*(k-a);+}}"+ek+"$.","On divise par $"+ek+"$, qui n'est jamais nul : ${{k}}A={{a}}A{{eval:A*(k-a);+}}$, donc $A={{A}}$.","$g(x)={{A}}"+ek+"$."],H20,{'a':2,'k':5,'A':4},['k != a','abs(k-a) != 1','k != 2*a-1']),
 gp("y'+{{a}}y={{eval:A*(k+a)}}"+ek,'A'+ek,cA,'{{A}}'+ek,[('{{eval:-A}}'+ek,'Signe',SG),('{{eval:A*(k+a)}}'+ek,'Coefficient recopié',"Le coefficient de l'équation n'est pas $A$ : remplace $y$ et $y'$, puis résous l'équation en $A$."),('{{eval:A*(k+a)/(1+a)}}'+ek,'Facteur k oublié',"La dérivée de $x\\mapsto A"+ek+"$ est $x\\mapsto{{k}}A"+ek+"$.")],{'a':'2..5','k':'2..5','A':'2..5;±'},
  ["$g'(x)={{k}}A"+ek+"$. On remplace : ${{k}}A"+ek+"+{{a}}A"+ek+"={{eval:A*(k+a)}}"+ek+"$.","On divise par $"+ek+"$, qui n'est jamais nul : ${{eval:k+a}}A={{eval:A*(k+a)}}$, donc $A={{A}}$.","$g(x)={{A}}"+ek+"$."],H20,{'a':3,'k':2,'A':4})],LIBRE)
cL='$\\alpha$ réel'
XO="Cette fonction est solution de $y'=ay$ : garde le facteur $x$ de la forme donnée."
M(D,'O20c-exponentielle-meme-exposant',T20%3,"Solution de la forme αxeᵃˣ.",NY,'TSPE-470',3,120,[
 gp("y'={{a}}y{{c;+}}"+axe,'\\alpha x'+axe,cL,'{{c}}x'+axe,[('{{c}}'+axe,'Facteur x oublié',XO),('{{eval:c/a}}x'+axe,'Division par a',"La dérivée de $x\\mapsto\\alpha x"+axe+"$ est une dérivée de produit : elle a deux termes."),('{{eval:-c}}x'+axe,'Signe',SG)],{'a':'2..5;±','c':'2..9;±'},
  ["On dérive un produit : $g'(x)=\\alpha"+axe+"{{a;+}}\\alpha x"+axe+"$.","On remplace, et les termes en $x"+axe+"$ s'en vont : $\\alpha"+axe+"={{c}}"+axe+"$, donc $\\alpha={{c}}$.","$g(x)={{c}}x"+axe+"$."],H20,{'a':2,'c':3}),
 gp("{{p}}y'+{{eval:p*a}}y={{eval:p*c}}"+axm,'\\alpha x'+axm,cL,'{{c}}x'+axm,[('{{c}}'+axm,'Facteur x oublié',XO),('{{eval:p*c}}x'+axm,'Division oubliée',"Le coefficient de $y'$ est ${{p}}$ : il multiplie aussi $\\alpha$."),('{{eval:-c}}x'+axm,'Signe',SG)],{'p':'2..4','a':'2..5','c':'2..5;±'},
  ["On dérive un produit : $g'(x)=\\alpha"+axm+"-{{a}}\\alpha x"+axm+"$.","On remplace, et les termes en $x"+axm+"$ s'en vont : ${{p}}\\alpha"+axm+"={{eval:p*c}}"+axm+"$, donc $\\alpha={{c}}$.","$g(x)={{c}}x"+axm+"$."],H20,{'p':2,'a':3,'c':5})],LIBRE)
# O21 : toutes les solutions, g donnée
T21="Trouver toutes les solutions à partir d'une solution particulière : cas %d"
H21="Ajoute à $g$ toutes les solutions de l'équation $y'=ay$ associée. Isole d'abord $y'$ pour lire $a$."
gd=lambda g:"La fonction $g$ définie sur $\\mathbb{R}$ par $g(x)="+g+"$ est solution de (E).\n\n"
def gg(eq,g,a_,vs,dr,faux,cond=(),iso=''):
    dd=_draw(vs,dr); gs=g if g[:3]=='-' else '+'+g
    ans='C'+ex(a_+'x')+gs
    return V(EQ%eq+gd(g)+"En notant $C$ une constante réelle, les solutions de (E) sur $\\mathbb{R}$ sont les fonctions $f$ définies par :\n\n$f(x)=?$",vs,[G(ans,eq)],[(("On isole $y'$ : $y'="+iso+"$. ") if iso else '')+"L'équation $y'="+a_+"y$ a pour solutions les fonctions $x\\mapsto C"+ex(a_+'x')+"$.","On leur ajoute $g$ : $f(x)="+ans+"$."],H21,dr,cond,None,[(l,[res(x,dd)]) for l,x in faux])
af="{{a}}y{{eval:-a*p;+}}x{{eval:p-a*q;+}}"
M(D,'O21a-equation-directe',T21%1,"y′ = ay + f, une solution g donnée.",NY,'TSPE-470',2,75,[
 gg("y'="+af,'{{p}}x{{q;+}}','{{a}}',{'a':'2..4;±','p':'2..5','q':'1..6;±'},{'a':2,'p':3,'q':5},[('g oubliée','C'+ex('2x')),('g multipliée par C','C('+ex('2x')+'+3x+5)'),('C oublié',ex('2x')+'+3x+5'),("signe de l'exposant",'C'+ex('-2x')+'+3x+5')],['p != a*q']),
 gg("y'={{a}}y{{eval:A*(k-a);+}}"+ek,'{{A}}'+ek,'{{a}}',{'a':'2..5;±','k':'2..5;±','A':'2..5'},{'a':2,'k':5,'A':4},[('g oubliée','C'+ex('2x')),('C sur g','C'+ex('5x')+'+4'+ex('2x')),('C oublié',ex('2x')+'+4'+ex('5x'))],['k != a','abs(k-a) != 1']),
 gg("y'={{a}}y+{{c}}"+axe,'{{c}}x'+axe,'{{a}}',{'a':'2..5;±','c':'2..9'},{'a':2,'c':3},[('g oubliée','C'+ex('2x')),('g multipliée par C','3Cx'+ex('2x')),('constante ajoutée','3x'+ex('2x')+'+C')])],LIBRE)
M(D,'O21b-y-prime-a-isoler',T21%2,"y′ à isoler d'abord.",NY,'TSPE-470',2,90,[
 gg("y'+{{a}}y={{eval:a*p}}x{{eval:p+a*q;+}}",'{{p}}x{{q;+}}','{{eval:-a}}',{'a':'2..4','p':'2..5','q':'1..6;±'},{'a':2,'p':3,'q':5},[("signe de l'exposant",'C'+ex('2x')+'+3x+5'),('g oubliée','C'+ex('-2x')),('g multipliée par C','C('+ex('-2x')+'+3x+5)')],['p+a*q != 0'],"{{eval:-a}}y{{eval:a*p;+}}x{{eval:p+a*q;+}}"),
 gg("{{p}}y'={{eval:p*a}}y+{{eval:p*c}}"+axe,'{{c}}x'+axe,'{{a}}',{'p':'2..4','a':'2..4;±','c':'2..5'},{'p':2,'a':3,'c':5},[('division oubliée','C'+ex('6x')+'+5x'+ex('3x')),('g oubliée','C'+ex('3x'))],(),"{{a}}y+{{c}}"+axe),
 gg("y'+{{a}}y={{eval:A*(k+a)}}"+ek,'{{A}}'+ek,'{{eval:-a}}',{'a':'2..5','k':'2..5','A':'2..5'},{'a':3,'k':2,'A':4},[("signe de l'exposant",'C'+ex('3x')+'+4'+ex('2x')),('C oublié',ex('-3x')+'+4'+ex('2x'))],(),"{{eval:-a}}y+{{eval:A*(k+a)}}"+ek)],LIBRE)
# O22 : condition initiale, g donnée
T22="Trouver la solution de y′ = ay + f avec une condition : cas %d"
H22="Écris d'abord toutes les solutions, $g$ comprise. Trouve ensuite $C$ avec la condition."
CG="La constante $C$ n'est pas la valeur imposée : remplace $x$ dans **toute** l'expression, $g$ comprise."
def cg(eq,g,a_,x0,g0,vs,dr,cond=(),iso=''):
    # a_ : coefficient ; g0 : valeur de g en x0 ; e^{a(x-x0)}
    A=a_[2:-2].replace('eval:',''); q='' if x0=='0' else '{{eval:-(%s)*t;+}}'%A
    gs='+'+g; E_=ex(a_+'x'+q); ans='{{eval:y-(%s)}}'%g0+E_+gs
    er=[('{{y}}'+E_+gs,'C = valeur imposée',CG),('{{eval:y-(%s)}}'%g0+E_,'g oubliée',"Il manque la solution particulière $g$.")]
    if x0!='0': er.append(('{{eval:y-(%s)}}'%g0+ex(a_+'x')+gs,'Condition prise en 0',"La condition est donnée en ${{t}}$, pas en $0$ : l'exponentielle n'y vaut pas $1$."))
    st="$h(0)=C{{eval:%s;+}}={{y}}$, donc $C={{eval:y-(%s)}}$."%(g0,g0) if x0=='0' else "$h({{t}})=C"%()+ex('{{eval:(%s)*t}}'%A)+"{{eval:%s;+}}={{y}}$, donc $C={{eval:y-(%s)}}"%(g0,g0)+ex('{{eval:-(%s)*t}}'%A)+"$."
    return V(EQ%eq+gd(g)+"La solution $h$ de (E) sur $\\mathbb{R}$ telle que $h("+x0+")={{y}}$ est définie par :\n\n$h(x)=?$",vs,[B(ans,*er)],[(("On isole $y'$ : $y'="+iso+"$. ") if iso else '')+"Les solutions sont les fonctions $x\\mapsto C"+ex(a_+'x')+gs+"$.",st,"$h(x)="+ans+"$."],H22,dr,list(cond)+['abs(y-(%s)) > 1'%g0])
M(D,'O22a-condition-en-0',T22%1,"Condition en 0, g(0) non nul.",NY,'TSPE-470',3,120,[
 cg("y'="+af,'{{p}}x{{q;+}}','{{a}}','0','q',{'a':'2..4;±','p':'2..5','q':'1..6;±','y':'2..9;±'},{'a':2,'p':3,'q':5,'y':9},['p != a*q']),
 cg("y'+{{a}}y={{eval:A*(k+a)}}"+ek,'{{A}}'+ek,'{{eval:-a}}','0','A',{'a':'2..5','k':'2..5','A':'2..5','y':'2..9;±'},{'a':3,'k':2,'A':4,'y':7},(),"{{eval:-a}}y+{{eval:A*(k+a)}}"+ek)],LIBRE)
M(D,'O22b-condition-ailleurs',T22%2,"Condition ailleurs qu'en 0.",NY,'TSPE-470',3,150,[
 cg("y'="+af,'{{p}}x{{q;+}}','{{a}}','{{t}}','p*t+q',{'a':'2..4;±','p':'2..5','q':'1..6;±','t':'1|2|-1','y':'2..9;±'},{'a':2,'p':3,'q':1,'t':1,'y':9},['p != a*q','p*t+q != 0']),
 cg("y'+{{a}}y={{eval:a*p}}x{{eval:p+a*q;+}}",'{{p}}x{{q;+}}','{{eval:-a}}','{{t}}','p*t+q',{'a':'2..4','p':'2..5','q':'1..6;±','t':'1|2|-1','y':'2..9;±'},{'a':2,'p':3,'q':1,'t':1,'y':9},['p+a*q != 0','p*t+q != 0'],"{{eval:-a}}y{{eval:a*p;+}}x{{eval:p+a*q;+}}")],LIBRE)

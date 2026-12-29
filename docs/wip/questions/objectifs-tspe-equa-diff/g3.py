# Groupe 3 « Résoudre une équation différentielle » : O13 à O18. m = solution constante, donc b = -am
from lib import *
D='tspe-objectifs-equa-diff-resoudre'
ay="{{a}}y"; axe=ex('{{a}}x'); axm=ex('{{eval:-a}}x'); A={'a':'2..6;±'}
def QE(eq,ch,vs,er,st,h,dr,cond=(),dt=SR):
    return V("On considère l'équation différentielle $(E)$ :\n\n$$"+eq+"$$\n\nLaquelle de ces fonctions est solution de $(E)$ "+dt+" ?\n\n"+choix(['$x\\mapsto '+c+'$' for c in ch]),vs,[B('0',*[(str(i+1),l,m) for i,(l,m) in enumerate(er)])],st,h,dr,cond)
T13="Reconnaître une solution d'une équation différentielle : cas %d"
H13="Pour chaque fonction, calcule sa dérivée, puis remplace $y$ et $y'$ dans l'équation : l'égalité doit être vraie pour tout $x$."
M(D,'O13a-solution-y-prime-ay-plus-b',T13%1,"Équation y′ = ay + b, quatre fonctions au choix.",NB,'TSPE-466',2,75,[
 QE("y'={{a}}y{{eval:-a*m;+}}",['{{k}}'+axe+'{{m;+}}','{{k}}'+axe+'{{eval:-m;+}}','{{k}}'+axm+'{{m;+}}','{{k}}'+axe+'{{eval:-a*m;+}}'],{'a':'2..5;±','m':'2..6;±','k':'2..5'},
  [('Signe de la constante',"$y'={{eval:k*a}}"+axe+"$, mais ${{a}}y{{eval:-a*m;+}}={{eval:k*a}}"+axe+"{{eval:-2*a*m;+}}$."),("Signe de l'exposant","$y'={{eval:-k*a}}"+axm+"$, mais ${{a}}y{{eval:-a*m;+}}={{eval:k*a}}"+axm+"$."),("Nombre de l'équation recopié","$y'={{eval:k*a}}"+axe+"$, mais ${{a}}y{{eval:-a*m;+}}={{eval:k*a}}"+axe+"{{eval:-a*a*m-a*m;+}}$.")],
  ["Si $y={{k}}"+axe+"{{m;+}}$, alors $y'={{eval:k*a}}"+axe+"$.","${{a}}y{{eval:-a*m;+}}={{eval:k*a}}"+axe+"{{eval:a*m;+}}{{eval:-a*m;+}}={{eval:k*a}}"+axe+"=y'$ : l'égalité est vraie pour tout $x$."],H13,{'a':2,'m':3,'k':4}),
 QE("y'+{{a}}y={{eval:a*m}}",['{{k}}'+axm+'{{m;+}}','{{k}}'+axe+'{{m;+}}','{{k}}'+axm+'{{eval:-m;+}}','{{k}}'+axm+'{{eval:a*m;+}}'],{'a':'2..5','m':'2..6;±','k':'2..5'},
  [("Signe de l'exposant","$y'={{eval:k*a}}"+axe+"$ et $y'+{{a}}y={{eval:2*k*a}}"+axe+"{{eval:a*m;+}}$ : l'exponentielle ne disparaît pas."),('Signe de la constante',"$y'+{{a}}y={{eval:-a*m}}$, et non ${{eval:a*m}}$."),("Nombre de l'équation recopié","$y'+{{a}}y={{eval:a*a*m}}$, et non ${{eval:a*m}}$.")],
  ["Si $y={{k}}"+axm+"{{m;+}}$, alors $y'={{eval:-k*a}}"+axm+"$.","$y'+{{a}}y={{eval:-k*a}}"+axm+"+{{eval:k*a}}"+axm+"{{eval:a*m;+}}={{eval:a*m}}$ : l'égalité est vraie pour tout $x$."],H13,{'a':3,'m':2,'k':4})])
M(D,'O13b-solution-second-membre-avec-x',T13%2,"Second membre qui contient x, quatre fonctions au choix.",NY,'TSPE-470',3,90,[
 QE("y'=y+{{c}}"+ex('x'),['({{c}}x{{q;+}})'+ex('x'),'{{c}}x'+ex('x')+'{{q;+}}','(x{{q;+}})'+ex('x'),'{{c}}'+ex('x')],{'c':'2..6','q':'1..6;±'},
  [('Constante hors du produit',"$y'={{c}}"+ex('x')+"+{{c}}x"+ex('x')+"$, mais $y+{{c}}"+ex('x')+"$ contient en plus ${{q}}$."),('Coefficient oublié',"$y'=y+"+ex('x')+"$ : il manque le facteur ${{c}}$."),('Terme en x oublié',"$y'=y$ : le terme ${{c}}"+ex('x')+"$ manque.")],
  ["Si $y=({{c}}x{{q;+}})"+ex('x')+"$, alors $y'={{c}}"+ex('x')+"+({{c}}x{{q;+}})"+ex('x')+"$.","C'est bien ${{c}}"+ex('x')+"+y$ : l'égalité est vraie pour tout $x$."],H13,{'c':2,'q':3}),
 QE("y'={{a}}y{{eval:-a*p;+}}x{{eval:p-a*q;+}}",['{{p}}x{{q;+}}','{{p}}x{{eval:-q;+}}','{{eval:-p}}x{{q;+}}','{{p}}'+axe],{'a':'2..4;±','p':'2..5','q':'1..6;±'},
  [('Signe du nombre',"$y'={{p}}$, mais en remplaçant $y$ dans le second membre, on trouve ${{eval:p-2*a*q}}$."),('Signe du coefficient',"$y'={{eval:-p}}$, mais en remplaçant $y$, il reste des $x$ dans le second membre."),('Terme en x oublié',"$y'={{a}}y$ : les termes en $x$ de l'équation manquent.")],
  ["Si $y={{p}}x{{q;+}}$, alors $y'={{p}}$.","${{a}}({{p}}x{{q;+}}){{eval:-a*p;+}}x{{eval:p-a*q;+}}={{eval:a*p}}x{{eval:a*q;+}}{{eval:-a*p;+}}x{{eval:p-a*q;+}}={{p}}$ : l'égalité est vraie pour tout $x$."],H13,{'a':2,'p':3,'q':1},['p-a*q != 0','abs(p-a*q) > 0']),
 QE("xy'=y+{{c}}x",['{{c}}x\\ln x','{{c}}x\\ln x+{{c}}','{{c}}\\ln x','{{c}}x+\\ln x'],{'c':'2..9'},
  [('Constante ajoutée',"$xy'={{c}}x\\ln x+{{c}}x$, mais $y+{{c}}x$ contient en plus ${{c}}$."),('Facteur x oublié',"$xy'={{c}}$, mais $y+{{c}}x={{c}}\\ln x+{{c}}x$."),('Somme au lieu de produit',"$xy'={{c}}x+1$, mais $y+{{c}}x={{eval:2*c}}x+\\ln x$.")],
  ["Si $y={{c}}x\\ln x$, alors $y'={{c}}\\ln x+{{c}}x\\times\\dfrac{1}{x}={{c}}\\ln x+{{c}}$.","$xy'={{c}}x\\ln x+{{c}}x=y+{{c}}x$ : l'égalité est vraie pour tout $x>0$."],H13,{'c':2},dt=R0),
 QE("y'=2xy",['{{k}}'+ex('x^2'),ex('x^2')+'+{{k}}','{{k}}'+ex('2x'),'{{k}}x^2'],{'k':'2..9'},
  [('Constante ajoutée',"$y'=2x"+ex('x^2')+"$, mais $2xy=2x"+ex('x^2')+"+{{eval:2*k}}x$."),('Exposant dérivé',"$y'={{eval:2*k}}"+ex('2x')+"=2y$, et non $2xy$."),('Exponentielle oubliée',"$y'={{eval:2*k}}x$, mais $2xy={{eval:2*k}}x^3$.")],
  ["Si $y={{k}}"+ex('x^2')+"$, alors $y'={{k}}\\times2x"+ex('x^2')+"$.","C'est bien $2xy$ : l'égalité est vraie pour tout $x$."],H13,{'k':3})])
# O14 : y' = f
T14="Résoudre une équation différentielle y′ = f : cas %d"
H14="Résoudre $y'=f$, c'est trouver **toutes** les primitives de $f$ : n'oublie pas la constante."
S14="Les solutions sont les primitives de la fonction $x\\mapsto %s$."
M(D,'O14a-y-prime-egal-f',T14%1,"y′ = f, toutes les solutions.",NF,'TSPE-461',1,60,[
 gen("y'={{eval:3*a}}x^2{{eval:2*b;+}}x{{c;+}}",'{{a}}x^3{{b;+}}x^2{{c;+}}x+C',{'a':'2..4','b':'2..5;±','c':'2..9;±'},[S14%'{{eval:3*a}}x^2{{eval:2*b;+}}x{{c;+}}',"$f(x)={{a}}x^3{{b;+}}x^2{{c;+}}x+C$."],H14,{'a':2,'b':-3,'c':4},[('constante oubliée','2x^3-3x^2+4x'),('dérivée','12x-6+C'),('sans diviser','6x^3-6x^2+4x+C')],vrai=[('autre lettre','2x^3-3x^2+4x+k')]),
 gen("y'=\\dfrac{ {{a}} }{x}{{b;+}}",'{{a}}\\ln x{{b;+}}x+C',{'a':'2..9','b':'2..9;±'},[S14%'\\dfrac{ {{a}} }{x}{{b;+}}',"Sur $\\left]0\\,;+\\infty\\right[$, une primitive de $\\dfrac{1}{x}$ est $\\ln x$ : $f(x)={{a}}\\ln x{{b;+}}x+C$."],H14,{'a':3,'b':-2},[('constante oubliée','3\\ln x-2x'),('constante en facteur','C(3\\ln x-2x)')],dt=R0),
 gen("y'={{a}}\\sin x{{b;+}}",'-{{a}}\\cos x{{b;+}}x+C',{'a':'2..9','b':'2..9;±'},[S14%'{{a}}\\sin x{{b;+}}',"Une primitive de $\\sin$ est $-\\cos$ : $f(x)=-{{a}}\\cos x{{b;+}}x+C$."],H14,{'a':3,'b':2},[('signe','3\\cos x+2x+C'),('constante oubliée','-3\\cos x+2x')]),
 gen("y'="+ex('{{a}}x')+"{{b;+}}",'\\dfrac{1}{ {{a}} }'+axe+'{{b;+}}x+C',{'a':'2..5','b':'2..9;±'},[S14%(axe+'{{b;+}}'),"Une primitive de $x\\mapsto"+axe+"$ est $x\\mapsto\\dfrac{1}{ {{a}} }"+axe+"$ : $f(x)=\\dfrac{1}{ {{a}} }"+axe+"{{b;+}}x+C$."],H14,{'a':2,'b':3},[("comme y′ = ay",'C'+ex('2x')+'+3x'),('u′ oublié',ex('2x')+'+3x+C')])])
H14b="Isole d'abord $y'$. Ensuite, trouve toutes les primitives du second membre."
M(D,'O14b-y-prime-a-isoler',T14%2,"y′ à isoler d'abord.",NF,'TSPE-461',2,75,[
 gen("{{p}}y'{{eval:-2*p*a;+}}x={{eval:p*b}}",'{{a}}x^2{{b;+}}x+C',{'p':'2..5','a':'2..5;±','b':'2..6;±'},["On isole $y'$ : ${{p}}y'={{eval:2*p*a}}x{{eval:p*b;+}}$, donc $y'={{eval:2*a}}x{{b;+}}$.","On prend toutes les primitives : $f(x)={{a}}x^2{{b;+}}x+C$."],H14b,{'p':2,'a':3,'b':-4},[('division oubliée','6x^2-8x+C'),('signe','-3x^2-4x+C'),('constante oubliée','3x^2-4x')]),
 gen("y'+{{a}}"+ex('x')+"={{b}}",'{{b}}x-{{a}}'+ex('x')+'+C',{'a':'2..9','b':'2..9'},["On isole $y'$ : $y'={{b}}-{{a}}"+ex('x')+"$.","On prend toutes les primitives : $f(x)={{b}}x-{{a}}"+ex('x')+"+C$."],H14b,{'a':3,'b':2},[('signe','2x+3'+ex('x')+'+C'),('constante oubliée','2x-3'+ex('x'))]),
 gen("xy'={{a}}+{{eval:2*b}}x^2",'{{a}}\\ln x+{{b}}x^2+C',{'a':'2..9','b':'2..5'},["On divise par $x$, qui n'est pas nul : $y'=\\dfrac{ {{a}} }{x}+{{eval:2*b}}x$.","On prend toutes les primitives : $f(x)={{a}}\\ln x+{{b}}x^2+C$."],H14b,{'a':3,'b':2},[('x non divisé','3x+\\frac{4}{3}x^3+C'),('constante oubliée','3\\ln x+2x^2')],dt=R0)])
# O15 : y' = ay
T15="Résoudre une équation différentielle y′ = ay : cas %d"
H15="Les solutions de $y'=ay$ sont les fonctions $x\\mapsto C"+e+"^{ax}$. Repère $a$, avec son signe."
L15="C'est une équation $y'=ay$ avec $a=%s$ : les solutions sont les fonctions $x\\mapsto C"+e+"^{ax}$."
M(D,'O15a-toutes-les-solutions',T15%1,"y′ = ay, toutes les solutions.",NA,'TSPE-464',1,45,[
 gen("y'={{a}}y",'C'+axe,{'a':'2..9;±'},[L15%'{{a}}',"$f(x)=C"+axe+"$."],H15,{'a':-3},[('signe','C'+ex('3x')),('constante ajoutée',ex('-3x')+'+C'),('constante oubliée',ex('-3x'))],vrai=[('autre lettre','k'+ex('-3x'))]),
 gen("y'=\\dfrac{y}{ {{k}} }",'C'+ex('x/{{k}}'),{'k':'2..9'},[L15%'\\dfrac{1}{ {{k}} }',"$f(x)=C"+ex('x/{{k}}')+"$."],H15,{'k':2},[('inverse','C'+ex('2x')),('constante ajoutée',ex('x/2')+'+C')]),
 gen("y'=-y",'C'+ex('-x'),{'z':'1'},[L15%'-1',"$f(x)=C"+ex('-x')+"$."],H15,{'z':1},[('signe','C'+ex('x')),('signe devant','-C'+ex('x'))])])
H15b="Isole d'abord $y'$ pour écrire l'équation sous la forme $y'=ay$."
M(D,'O15b-y-prime-a-isoler',T15%2,"y′ à isoler d'abord.",NA,'TSPE-464',2,60,[
 gen("y'+{{a}}y=0",'C'+axm,{'a':'2..9'},["On isole $y'$ : $y'={{eval:-a}}y$.","$f(x)=C"+axm+"$."],H15b,{'a':4},[('signe','C'+ex('4x')),('constante ajoutée',ex('-4x')+'+C')]),
 gen("{{p}}y'+{{q}}y=0",'C'+ex('-{{q}}x/{{p}}'),{'p':'2|3|5|7','q':'2|3|5|7'},["On isole $y'$ : $y'=-\\dfrac{ {{q}} }{ {{p}} }y$.","$f(x)=C"+ex('-{{q}}x/{{p}}')+"$."],H15b,{'p':2,'q':3},[('signe','C'+ex('3x/2')),('division oubliée','C'+ex('-3x')),('inverse','C'+ex('-2x/3'))],['p != q']),
 gen("{{p}}y'={{eval:p*a}}y",'C'+axe,{'p':'2..5','a':'2..5;±'},["On divise par ${{p}}$ : $y'={{a}}y$.","$f(x)=C"+axe+"$."],H15b,{'p':3,'a':-2},[('division oubliée','C'+ex('-6x')),('constante oubliée',ex('-2x'))]),
 gen("{{a}}y-y'=0",'C'+axe,{'a':'2..9'},["On isole $y'$ : $y'={{a}}y$.","$f(x)=C"+axe+"$."],H15b,{'a':3},[('signe','C'+ex('-3x')),('constante ajoutée',ex('3x')+'+C')])])
H15c="Écris les solutions $x\\mapsto C"+e+"^{ax}$, puis remplace $x$ par $0$ pour trouver $C$."
def c0(eq,a_,iso,vs,dr): return une(eq,'0','{{k}}','{{k}}'+ex(a_+'x'),[(ex(a_+'x')+'{{eval:k-1;+}}','Constante ajoutée',"Les solutions s'écrivent $C"+e+"^{ax}$ : la constante multiplie, elle ne s'ajoute pas."),('{{k}}'+ex('{{eval:-(%s)}}x'%a_[2:-2].replace('eval:','')),"Signe de l'exposant","Vérifie le signe de $a$ dans $y'=ay$."),(ex(a_+'x'),'Condition oubliée',"Cette fonction vaut $1$ en $0$, pas ${{k}}$.")],vs,[iso+"Les solutions sont les fonctions $x\\mapsto C"+ex(a_+'x')+"$.","$f(0)=C"+e+"^{0}=C={{k}}$.","$f(x)={{k}}"+ex(a_+'x')+"$."],H15c,dr)
K={'k':'2..9;±'}
M(D,'O15c-avec-une-condition',T15%3,"La solution qui prend une valeur donnée en 0.",NA,'TSPE-464',2,60,[
 c0("y'={{a}}y",'{{a}}','',{'a':'2..9;±',**K},{'a':2,'k':-5}),
 c0("y'+{{a}}y=0",'{{eval:-a}}',"On isole $y'$ : $y'={{eval:-a}}y$. ",{'a':'2..9',**K},{'a':3,'k':4})])
# O16 : solution constante
T16="Trouver la solution constante de y′ = ay + b : cas %d"
H16="Une fonction constante $x\\mapsto c$ a une dérivée nulle : remplace $y$ par $c$ et $y'$ par $0$."
def sc(eq,rep,errs,vs,st,dr,cond=()): return V("On considère l'équation différentielle $(E)$ :\n\n$$"+eq+"$$\n\nLa fonction constante solution de $(E)$ est $x\\mapsto c$, avec $c=?$.",vs,[B(rep,*errs)],["On remplace $y$ par $c$ et $y'$ par $0$ : "+st[0],st[1]],H16,dr,cond)
SI="Vérifie le signe : on résout l'équation obtenue avec $y'=0$."
M(D,'O16a-solution-constante',T16%1,"Équation y′ = ay + b.",NB,'TSPE-469',1,45,[
 sc("y'={{a}}y{{eval:-a*m;+}}",'{{m}}',[('{{eval:-m}}','Signe',SI),('{{eval:-a*m}}','Division oubliée',"Il reste à diviser par ${{a}}$.")],{'a':'2..9;±','m':'2..9;±'},["$0={{a}}c{{eval:-a*m;+}}$.","${{a}}c={{eval:a*m}}$, donc $c={{m}}$."],{'a':2,'m':3}),
 sc("y'={{a}}y{{b;+}}",'{{eval:-b/a}}',[('{{eval:b/a}}','Signe',SI),('{{eval:-a/b}}','Quotient inversé',"On divise par le coefficient de $y$ : c'est ${{a}}$."),('{{eval:-b}}','Division oubliée',"Il reste à diviser par ${{a}}$.")],{'a':'2..7;±','b':'1..9;±'},["$0={{a}}c{{b;+}}$.","${{a}}c={{eval:-b}}$, donc $c={{eval:-b/a}}$."],{'a':3,'b':-5},['mod(b,a) != 0'])])
M(D,'O16b-y-prime-a-isoler',T16%2,"Équation écrite autrement.",NB,'TSPE-469',2,45,[
 sc("y'+{{a}}y={{eval:a*m}}",'{{m}}',[('{{eval:-m}}','Signe',SI),('{{eval:a*m}}','Division oubliée',"Il reste à diviser par ${{a}}$.")],{'a':'2..9','m':'2..9;±'},["${{a}}c={{eval:a*m}}$.","Donc $c={{m}}$."],{'a':3,'m':-2}),
 sc("{{p}}y'={{a}}y{{eval:-a*m;+}}",'{{m}}',[('{{eval:-m}}','Signe',SI),('{{eval:p*m}}','Coefficient de y′ gardé',"$y'$ vaut $0$ : son coefficient ${{p}}$ ne joue aucun rôle."),('{{eval:-a*m}}','Division oubliée',"Il reste à diviser par ${{a}}$.")],{'p':'2..5','a':'2..7','m':'2..9;±'},["$0={{a}}c{{eval:-a*m;+}}$.","${{a}}c={{eval:a*m}}$, donc $c={{m}}$."],{'p':3,'a':2,'m':4},['p != a']),
 sc("y'{{b;+}}={{a}}y",'{{eval:b/a}}',[('{{eval:-b/a}}','Signe',SI),('{{b}}','Division oubliée',"Il reste à diviser par ${{a}}$."),('{{eval:a/b}}','Quotient inversé',"On divise par le coefficient de $y$ : c'est ${{a}}$.")],{'a':'2..7','b':'1..9;±'},["${{b}}={{a}}c$.","Donc $c={{eval:b/a}}$."],{'a':2,'b':5},['mod(b,a) != 0'])])
# O17 : y' = ay + b, toutes les solutions
T17="Résoudre une équation différentielle y′ = ay + b : cas %d"
H17="Trouve d'abord la solution constante, puis ajoute-lui les solutions de $y'=ay$."
def l17(a_,c_): return ["La solution constante est $x\\mapsto "+c_+"$.","Les solutions de $y'="+a_+"y$ sont les fonctions $x\\mapsto C"+ex(a_+'x')+"$."]
M(D,'O17a-toutes-les-solutions',T17%1,"y′ = ay + b, toutes les solutions.",NB,'TSPE-607',2,75,[
 gen("y'={{a}}y{{eval:-a*m;+}}",'C'+axe+'{{m;+}}',{'a':'2..9;±','m':'2..9;±'},l17('{{a}}','{{m}}')+["$f(x)=C"+axe+"{{m;+}}$."],H17,{'a':-2,'m':3},[('signe de la constante','C'+ex('-2x')+'-3'),('solution constante oubliée','C'+ex('-2x')),("signe de l'exposant",'C'+ex('2x')+'+3'),('division oubliée','C'+ex('-2x')+'+6'),('C oublié',ex('-2x')+'+3')]),
 gen("y'={{a}}y{{b;+}}",'C'+axe+'{{eval:-b/a;+}}',{'a':'2..7;±','b':'1..9;±'},l17('{{a}}','{{eval:-b/a}}')+["$f(x)=C"+axe+"{{eval:-b/a;+}}$."],H17,{'a':3,'b':2},[('signe de la constante','C'+ex('3x')+'+\\frac{2}{3}'),('nombre recopié','C'+ex('3x')+'+2')],['mod(b,a) != 0'])])
H17b="Isole d'abord $y'$ pour lire $a$ et $b$ dans $y'=ay+b$."
M(D,'O17b-y-prime-a-isoler',T17%2,"y′ à isoler d'abord.",NB,'TSPE-607',2,75,[
 gen("y'+{{a}}y={{eval:a*m}}",'C'+axm+'{{m;+}}',{'a':'2..9','m':'2..9;±'},["On isole $y'$ : $y'={{eval:-a}}y{{eval:a*m;+}}$. "+l17('{{eval:-a}}','{{m}}')[0],l17('{{eval:-a}}','{{m}}')[1],"$f(x)=C"+axm+"{{m;+}}$."],H17b,{'a':3,'m':2},[("signe de l'exposant",'C'+ex('3x')+'+2'),('signe de la constante','C'+ex('-3x')+'-2')]),
 gen("{{p}}y'={{eval:p*a}}y{{eval:-p*a*m;+}}",'C'+axe+'{{m;+}}',{'p':'2..4','a':'2..5;±','m':'2..5;±'},["On divise par ${{p}}$ : $y'={{a}}y{{eval:-a*m;+}}$. "+l17('{{a}}','{{m}}')[0],l17('{{a}}','{{m}}')[1],"$f(x)=C"+axe+"{{m;+}}$."],H17b,{'p':2,'a':3,'m':-4},[('division oubliée','C'+ex('6x')+'-4'),('signe de la constante','C'+ex('3x')+'+4')]),
 gen("y'{{eval:a*m;+}}={{a}}y",'C'+axe+'{{m;+}}',{'a':'2..9','m':'2..9;±'},["On isole $y'$ : $y'={{a}}y{{eval:-a*m;+}}$. "+l17('{{a}}','{{m}}')[0],l17('{{a}}','{{m}}')[1],"$f(x)=C"+axe+"{{m;+}}$."],H17b,{'a':2,'m':5},[('signe de la constante','C'+ex('2x')+'-5'),("signe de l'exposant",'C'+ex('-2x')+'+5')])])
# O18 : condition initiale
T18="Trouver la solution de y′ = ay + b avec une condition : cas %d"
H18="Écris d'abord toutes les solutions, solution constante comprise. Trouve ensuite $C$ avec la condition."
CY="La constante $C$ n'est pas la valeur imposée : remplace $x$ dans **toute** l'expression, solution constante comprise."
SCO="La solution constante de cette équation est ${{m}}$ : vérifie son signe."
def c18(eq,a_,iso,vs,dr,x0='0',vrai=()):
    na='{{eval:-(%s)}}'%a_[2:-2].replace('eval:','')
    if x0=='0':
        er=[('{{y}}'+ex(a_+'x')+'{{m;+}}','C = f(0)',CY),('{{eval:y+m}}'+ex(a_+'x')+'{{eval:-m;+}}','Signe de la solution constante',SCO),('{{y}}'+ex(a_+'x'),'Solution constante oubliée',"Ce sont les solutions de $y'=ay$ : il manque la solution constante.")]
        ans='{{eval:y-m}}'+ex(a_+'x')+'{{m;+}}'; st="$f(0)=C{{m;+}}={{y}}$, donc $C={{eval:y-m}}$."
    else:
        q='{{eval:-(%s)*t;+}}'%a_[2:-2].replace('eval:','')
        er=[('{{eval:y-m}}'+ex(a_+'x')+'{{m;+}}','Condition prise en 0',"La condition est donnée en ${{t}}$, pas en $0$ : l'exponentielle n'y vaut pas $1$."),('{{y}}'+ex(a_+'x'+q)+'{{m;+}}','C mal calculé',CY)]
        ans='{{eval:y-m}}'+ex(a_+'x'+q)+'{{m;+}}'; st="$f({{t}})=C"+ex('{{eval:(%s)*t}}'%a_[2:-2].replace('eval:',''))+"{{m;+}}={{y}}$, donc $C={{eval:y-m}}"+ex('{{eval:-(%s)*t}}'%a_[2:-2].replace('eval:',''))+"$."
    return une(eq,x0,'{{y}}',ans,er,vs,[iso+"Les solutions sont les fonctions $x\\mapsto C"+ex(a_+'x')+"{{m;+}}$.",st,"$f(x)="+ans+"$."],H18,dr,['y != m','y != -m','abs(y-m) != 1','abs(y+m) != 1'],vrai=vrai)
Y={'m':'2..6;±','y':'2..9;±'}
M(D,'O18a-condition-en-0',T18%1,"Condition en 0.",NB,'TSPE-466',2,90,[
 c18("y'={{a}}y{{eval:-a*m;+}}",'{{a}}','',{'a':'2..6;±',**Y},{'a':-2,'m':3,'y':7}),
 c18("y'+{{a}}y={{eval:a*m}}",'{{eval:-a}}',"On isole $y'$ : $y'={{eval:-a}}y{{eval:a*m;+}}$. ",{'a':'2..6',**Y},{'a':3,'m':2,'y':-5})])
M(D,'O18b-condition-ailleurs',T18%2,"Condition ailleurs qu'en 0.",NB,'TSPE-466',3,120,[
 c18("y'={{a}}y{{eval:-a*m;+}}",'{{a}}','',{'a':'2..5;±','t':'1|2|-1',**Y},{'a':2,'m':3,'y':7,'t':1},'{{t}}',vrai=[('deux exponentielles','4'+ex('-2')+ex('2x')+'+3')]),
 c18("y'+{{a}}y={{eval:a*m}}",'{{eval:-a}}',"On isole $y'$ : $y'={{eval:-a}}y{{eval:a*m;+}}$. ",{'a':'2..5','t':'1|2|-1',**Y},{'a':3,'m':2,'y':-5,'t':1},'{{t}}')],LIBRE)

from lib import *
# Groupe 2 : compter les solutions d'une équation f(x) = k (objectifs 5 à 9, 15 modèles)
D='tspe-objectifs-continuite-compter'
N=' > valeurs intermédiaires'
def I(a,b): return '\\left[%s\\,;%s\\right]'%(a,b)
IN='$'+I('{{a}}','{{b}}')+'$'
# O5 : mêmes quatre choix partout
def C4(ou): return choix(["a exactement une solution dans "+ou,"a au moins une solution dans "+ou+", mais on ne peut pas dire combien","n'a aucune solution dans "+ou,"peut avoir ou non une solution dans "+ou+" : on ne peut pas savoir"],fixe=True)
H5="Trois questions : $f$ est-elle continue ? $k$ est-il entre les valeurs aux bornes ? $f$ est-elle strictement monotone ?".replace("$k$","le nombre cherché")
CONT="Sans la continuité, la courbe peut sauter par-dessus la valeur ${{k}}$."
MONO="On ne sait pas si $f$ est strictement monotone : la courbe peut passer plusieurs fois par ${{k}}$."
def o5(txt,j,errs,steps,vs,draw,conds=(),ou=IN):
    return V(txt+"\n\nL'équation $f(x)={{k}}$ :\n\n"+C4(ou),vs,[B(str(j),*errs)],steps,H5,draw,conds)
AB={'a':'-3..0','l':'2..5','b':'eval:a+l'}
VAL="$f({{a}})={{y}}$ et $f({{b}})={{z}}$"
E3=('3','On ne peut pas savoir',"$f$ est continue et ${{k}}$ est entre $f({{a}})$ et $f({{b}})$ : la courbe passe forcément par cette valeur.")
E2=('2','Aucune solution',"${{k}}$ est compris entre ${{y}}$ et ${{z}}$ : regarde les valeurs aux bornes.")
Q5="Dire si une équation a forcément une solution : cas "
entre={'y':'-6..-1','p':'1..4','q':'1..4','w':'1|-1'}
M(D,'O5a-continue-k-entre',Q5+'1',"Fonction continue, k entre les valeurs aux bornes.",N,'TSPE-428',2,45,[
 o5("Une fonction $f$ est continue sur "+IN+", avec "+VAL+".",1,[('0','Exactement une',MONO),E2,E3],
  ["$f$ est continue et ${{k}}$ est compris entre ${{y}}$ et ${{z}}$ : d'après le théorème des valeurs intermédiaires, il y a au moins une solution.",MONO],
  {**AB,'k':'-3..3','p':'1..4','q':'1..4','w':'1|-1','y':'eval:k-w*p','z':'eval:k+w*q'},{}),
 o5("Une fonction $f$ est continue sur "+IN+". Les nombres $f({{a}})={{y}}$ et $f({{b}})={{z}}$ sont de signes contraires.",1,[('0','Exactement une',MONO),E2,E3],
  ["$f$ est continue et $0$ est compris entre ${{y}}$ et ${{z}}$ : d'après le théorème des valeurs intermédiaires, il y a au moins une solution.",MONO],
  {**AB,'k':'0','p':'1..7','q':'1..7','w':'1|-1','y':'eval:-w*p','z':'eval:w*q'},{},)])
M(D,'O5b-continue-k-en-dehors',Q5+'2',"k en dehors des valeurs aux bornes.",N,'TSPE-428',2,45,[
 o5("Une fonction $f$ est continue sur "+IN+", avec "+VAL+".",3,[('0','Exactement une',"${{k}}$ n'est pas compris entre ${{y}}$ et ${{z}}$ : le théorème ne s'applique pas."),('1','Au moins une',"${{k}}$ n'est pas compris entre ${{y}}$ et ${{z}}$ : le théorème ne s'applique pas."),('2','Aucune solution',"Entre les deux bornes, $f$ peut {{if:w>0|monter plus haut que ${{y}}$ et ${{z}}$|descendre plus bas que ${{y}}$ et ${{z}}$}}, car on ne connaît pas ses variations.")],
  ["${{k}}$ n'est pas compris entre ${{y}}$ et ${{z}}$ : le théorème des valeurs intermédiaires ne s'applique pas.","Mais on ne connaît pas les variations de $f$ : elle peut atteindre ${{k}}$ entre les bornes, ou non."],
  {**AB,'k':'-3..3','p':'1..3','q':'1..4','w':'1|-1','y':'eval:k-w*p','z':'eval:k-w*(p+q)'},{}),
 o5("Une fonction $f$ est continue et strictement {{if:w>0|croissante|décroissante}} sur "+IN+", avec "+VAL+".",2,[('0','Exactement une',"${{k}}$ n'est pas compris entre ${{y}}$ et ${{z}}$."),('1','Au moins une',"${{k}}$ n'est pas compris entre ${{y}}$ et ${{z}}$."),('3','On ne peut pas savoir',"$f$ est strictement monotone : elle ne prend que des valeurs comprises entre ${{y}}$ et ${{z}}$.")],
  ["$f$ est strictement monotone : sur "+IN+", elle ne prend que des valeurs comprises entre ${{y}}$ et ${{z}}$.","${{k}}$ n'est pas entre ces deux nombres : il n'y a aucune solution."],
  {**AB,'k':'-3..3','p':'1..3','q':'1..5','w':'1|-1','s':'0|1','y':'eval:k+w*(p-s*(2*p+q))','z':'eval:y+w*q'},{})])
NC=[('0','Exactement une',CONT),('1','Au moins une',CONT),('2','Aucune solution',"${{k}}$ est compris entre $f({{a}})$ et $f({{b}})$ : rien n'empêche $f$ de prendre cette valeur.")]
M(D,'O5c-non-continue',Q5+'3',"Fonction qui n'est pas continue.",N,'TSPE-428',2,45,[
 o5("Une fonction $f$ est définie sur "+IN+", mais elle n'est pas continue. On sait que "+VAL+".",3,NC,
  ["$f$ n'est pas continue : le théorème des valeurs intermédiaires ne s'applique pas.",CONT+" Elle peut aussi y passer."],
  {**AB,'k':'-3..3','p':'1..4','q':'1..4','w':'1|-1','y':'eval:k-w*p','z':'eval:k+w*q'},{}),
 o5("Une fonction $f$ est strictement {{if:w>0|croissante|décroissante}} sur "+IN+", mais elle n'est pas continue. On sait que "+VAL+".",3,NC,
  ["$f$ n'est pas continue : le théorème des valeurs intermédiaires ne s'applique pas.",CONT+" Comme $f$ est strictement monotone, il y a une solution ou aucune : on ne peut pas savoir."],
  {**AB,'k':'-3..3','p':'1..4','q':'1..4','w':'1|-1','y':'eval:k-w*p','z':'eval:k+w*q'},{})])
INF='$\\left[{{a}}\\,;+\\infty\\right[$'
M(D,'O5d-continue-et-monotone',Q5+'4',"Fonction continue et strictement monotone.",N,'TSPE-430',2,45,[
 o5("Une fonction $f$ est continue et strictement {{if:w>0|croissante|décroissante}} sur "+IN+", avec "+VAL+".",0,[('1','Unicité oubliée',"$f$ est strictement monotone : elle ne peut pas prendre deux fois la valeur ${{k}}$."),E2,E3],
  ["$f$ est continue et ${{k}}$ est compris entre ${{y}}$ et ${{z}}$ : il y a au moins une solution.","$f$ est strictement monotone : cette solution est unique."],
  {**AB,'k':'-3..3','p':'1..4','q':'1..4','w':'1|-1','y':'eval:k-w*p','z':'eval:k+w*q'},{}),
 o5("Une fonction $f$ est continue et strictement {{if:w>0|croissante|décroissante}} sur "+INF+", avec $f({{a}})={{y}}$ et $\\displaystyle\\lim_{x\\to+\\infty}f(x)={{z}}$.",0,[('1','Unicité oubliée',"$f$ est strictement monotone : elle ne peut pas prendre deux fois la valeur ${{k}}$."),('2','Aucune solution',"${{k}}$ est compris entre $f({{a}})={{y}}$ et la limite ${{z}}$."),('3','On ne peut pas savoir',"$f$ est continue et ${{k}}$ est entre $f({{a}})$ et la limite : la courbe passe forcément par cette valeur.")],
  ["$f$ est continue et ${{k}}$ est compris entre $f({{a}})={{y}}$ et la limite ${{z}}$ : il y a au moins une solution.","$f$ est strictement monotone : cette solution est unique."],
  {'a':'-3..3','k':'-3..3','p':'1..4','q':'1..4','w':'1|-1','y':'eval:k-w*p','z':'eval:k+w*q'},{},ou=INF)])
# O6
def tab(xs,vals): # vals : (valeur, position)
    return "```variation\nvariable: x\ndomain: "+', '.join(xs)+"\n\nvariation: f(x)\n"+'\n'.join('  %s: %s, %s'%(x,v,p) for x,(v,p) in zip(xs,vals))+"\n```"
hi='{{if:w>0|top|bottom}}'; lo='{{if:w>0|bottom|top}}'; pinf='{{if:w>0|+inf|-inf}}'; minf='{{if:w>0|-inf|+inf}}'
VT="Voici le tableau de variations d'une fonction $f$ continue sur %s.\n\n"
def nb(ou=''): return "\n\nL'équation $f(x)={{k}}$ admet exactement $?$ solution(s)"+ou+"."
def sol(s): return '{{if:%s<0|une solution|aucune solution}}'%s
H6="Traite chaque flèche séparément : ${{k}}$ est-il entre les deux valeurs de la flèche ? Puis additionne."
FL=lambda n:(str(n),'Nombre de flèches',"C'est le nombre de flèches : pour chacune, vérifie que ${{k}}$ est entre ses deux valeurs.")
UN=('1','Une seule flèche',"Traite toutes les flèches, puis additionne les solutions.")
R_='$\\mathbb{R}$'
Q6="Trouver le nombre de solutions dans un tableau de variations : cas "
X={'x1':'-6..-4','x2':'-3..-1','x3':'0..2','x4':'3..6'}
M(D,'O6a-tableau-valeurs',Q6+'1',"Tableau avec des valeurs seulement.",N,'TSPE-429',2,60,[
 V(VT%'$\\left[{{x1}}\\,;{{x4}}\\right]$'+tab(['{{x1}}','{{x2}}','{{x3}}','{{x4}}'],[('{{y1}}',lo),('{{y2}}',hi),('{{y3}}',lo),('{{y4}}',hi)])+nb(),
  {**X,'w':'1|-1','y1':'-4..2','p':'2..6','q':'2..8','r':'2..6','k':'-5..6','y2':'eval:y1+w*p','y3':'eval:y2-w*q','y4':'eval:y3+w*r','s1':'eval:sign((k-y1)*(k-y2))','s2':'eval:sign((k-y2)*(k-y3))','s3':'eval:sign((k-y3)*(k-y4))','n':'eval:(3-s1-s2-s3)/2'},
  [B('{{n}}',FL(3),UN,('0','Bornes seules',"Regarde aussi les valeurs écrites au milieu du tableau."))],
  ["Sur $\\left[{{x1}}\\,;{{x2}}\\right]$, $f$ va de ${{y1}}$ à ${{y2}}$ : "+sol('s1')+".","Sur $\\left[{{x2}}\\,;{{x3}}\\right]$, $f$ va de ${{y2}}$ à ${{y3}}$ : "+sol('s2')+".","Sur $\\left[{{x3}}\\,;{{x4}}\\right]$, $f$ va de ${{y3}}$ à ${{y4}}$ : "+sol('s3')+".","En tout : ${{n}}$."],H6,{},["s1 != 0","s2 != 0","s3 != 0"]),
 V(VT%'$\\left[{{x1}}\\,;{{x3}}\\right]$'+tab(['{{x1}}','{{x2}}','{{x3}}'],[('{{y1}}',lo),('{{y2}}',hi),('{{y3}}',lo)])+nb(),
  {'x1':'-6..-4','x2':'-3..-1','x3':'0..4','w':'1|-1','y1':'-4..3','p':'2..7','q':'2..9','k':'-6..6','y2':'eval:y1+w*p','y3':'eval:y2-w*q','s1':'eval:sign((k-y1)*(k-y2))','s2':'eval:sign((k-y2)*(k-y3))','n':'eval:(2-s1-s2)/2'},
  [B('{{n}}',FL(2),UN,('0','Bornes seules',"Regarde aussi la valeur écrite au milieu du tableau."))],
  ["Sur $\\left[{{x1}}\\,;{{x2}}\\right]$, $f$ va de ${{y1}}$ à ${{y2}}$ : "+sol('s1')+".","Sur $\\left[{{x2}}\\,;{{x3}}\\right]$, $f$ va de ${{y2}}$ à ${{y3}}$ : "+sol('s2')+".","En tout : ${{n}}$."],H6,{},["s1 != 0","s2 != 0"])])
def o6b(gauche):
    xs=['-inf','{{c}}','+inf']; L=('{{L}}',lo); Z=(minf,lo)
    G,Dr='$\\left]-\\infty\\,;{{c}}\\right]$','$\\left[{{c}}\\,;+\\infty\\right[$'
    if not gauche: G,Dr=Dr,G
    return V(VT%R_+tab(xs,[L,('{{m}}',hi),Z] if gauche else [Z,('{{m}}',hi),L])+nb(),
     {'c':'-4..4','w':'1|-1','L':'-4..4','h':'4..7','t':'-2|-1|0|0|1|2|3','m':'eval:L+w*h','k':'eval:L+w*t','n':'eval:1+min(max(t,0),1)'},
     [B('{{n}}',('2','Limite comptée',"Entre ${{L}}$ et ${{m}}$, la valeur ${{L}}$ est une limite : $f$ ne l'atteint pas. Compare bien ${{k}}$ et ${{L}}$."),('1','Une seule flèche',"Traite les deux flèches, puis additionne les solutions."),('0','Aucune solution',"Sur l'une des flèches, $f$ prend toutes les valeurs {{if:w>0|inférieures|supérieures}} à ${{m}}$."))],
     ["Sur "+G+", $f$ prend toutes les valeurs entre ${{L}}$ et ${{m}}$, sauf ${{L}}$, qui est seulement une limite : {{if:t>0|une solution|aucune solution}}.","Sur "+Dr+", $f$ prend toutes les valeurs {{if:w>0|inférieures|supérieures}} ou égales à ${{m}}$ : une solution.","En tout : ${{n}}$."],
     H6+" Une limite finie n'est pas une valeur atteinte.",{'c':1,'w':1,'L':1,'h':4,'t':0})
M(D,'O6b-tableau-limites',Q6+'2',"Avec une limite finie qui n'est pas atteinte.",N,'TSPE-429',2,60,[o6b(True),o6b(False)])
EX=lambda v:"$f$ vaut ${{k}}$ exactement au changement de sens, en $x=%s$ : cette solution ne compte qu'une fois."%v
M(D,'O6c-tableau-extremum',Q6+'3',"k égal à un extremum.",N,'TSPE-429',2,60,[
 V(VT%R_+tab(['-inf','{{c}}','{{d}}','+inf'],[(minf,lo),('{{y}}',hi),('{{z}}',lo),(pinf,hi)])+nb(),
  {'c':'-5..-1','d':'0..5','w':'1|-1','g':'0|1','y':'-4..5','h':'2..7','z':'eval:y-w*h','k':'eval:y+g*(z-y)','q':'eval:c+g*(d-c)'},
  [B('2',('3','Extremum compté deux fois',EX('{{q}}')),('1','Autre flèche oubliée',"Une autre flèche passe aussi par la valeur ${{k}}$."))],
  ["$f({{q}})={{k}}$ : ${{q}}$ est une solution, commune à deux flèches.","{{if:g==0|Sur $\\left[{{d}}\\,;+\\infty\\right[$, $f$ part de ${{z}}$ et passe une fois par ${{k}}$|Sur $\\left]-\\infty\\,;{{c}}\\right]$, $f$ arrive à ${{y}}$ et passe une fois par ${{k}}$}} : une autre solution.","En tout : $2$."],H6,{'c':-2,'d':1,'w':1,'g':0,'y':3,'h':4}),
 V(VT%R_+tab(['-inf','{{c}}','+inf'],[('{{L}}',lo),('{{k}}',hi),(minf,lo)])+nb(),
  {'c':'-4..4','w':'1|-1','k':'-4..5','h':'2..7','L':'eval:k-w*h'},
  [B('1',('2','Extremum compté deux fois',EX('{{c}}')),('0','Valeur extrême',"La valeur ${{k}}$ est atteinte, en $x={{c}}$."))],
  ["${{k}}$ est le {{if:w>0|maximum|minimum}} de $f$, atteint seulement en $x={{c}}$.","L'équation a donc exactement $1$ solution."],H6,{}),
 V(VT%'$\\left[{{x1}}\\,;{{x4}}\\right]$'+tab(['{{x1}}','{{x2}}','{{x3}}','{{x4}}'],[('{{y1}}',lo),('{{k}}',hi),('{{y3}}',lo),('{{y4}}',hi)])+nb(),
  {**X,'w':'1|-1','k':'-4..5','p':'1..5','q':'3..7','r':'1..2','y1':'eval:k-w*p','y3':'eval:k-w*q','y4':'eval:y3+w*r'},
  [B('1',('2','Extremum compté deux fois',EX('{{x2}}')),FL(3))],
  ["$f({{x2}})={{k}}$ : ${{x2}}$ est une solution, commune aux deux premières flèches.","Sur $\\left[{{x3}}\\,;{{x4}}\\right]$, $f$ va de ${{y3}}$ à ${{y4}}$ : elle n'atteint pas ${{k}}$.","En tout : $1$."],H6,{})])
# O7 : dérivée jamais donnée
Q7="Trouver le nombre de solutions en étudiant une fonction : cas "
H7="Étudie $f$ : dérivée, signe, tableau de variations. Puis compare ${{k}}$ aux valeurs du tableau."
def fon(e,dom): return "Soit $f$ la fonction définie sur %s par $f(x)=%s$."%(dom,e)
MZ=[('{{eval:1-n}}','Comparaison des valeurs',"$f$ est strictement monotone : compare ${{k}}$ aux valeurs de $f$ aux deux bornes, ${{y}}$ et ${{z}}$.")]
FIN="{{if:n==1|${{k}}$ est compris entre ces deux valeurs et $f$ est continue : une seule solution|${{k}}$ n'est pas compris entre ces deux valeurs : aucune solution}}."
M(D,'O7a-monotone-sur-un-intervalle',Q7+'1',"Fonction strictement monotone sur un intervalle.",N,'TSPE-430',2,150,[
 V(fon('x^3+{{p}}x{{q;+}}',IN)+nb(' dans '+IN),
  {'a':'-1..1','b':'eval:a+2','p':'2..5','q':'1..6;±','n':'0|1|1','t':'1..4','y':'eval:a^3+p*a+q','z':'eval:b^3+p*b+q','k':'eval:y+n*t+(1-n)*(z-y+t)'},
  [B('{{n}}',*MZ,('3','Degré',"Une équation de degré $3$ n'a pas toujours trois solutions : étudie les variations de $f$."))],
  ["$f'(x)=3x^2+{{p}}>0$ : $f$ est strictement croissante sur "+IN+".","$f({{a}})={{y}}$ et $f({{b}})={{z}}$.",FIN],H7,{'a':-1,'p':2,'q':3,'n':1,'t':2}),
 V(fon('\\dfrac{ {{c}} }{x}-{{d}}x','$\\left[1\\,;4\\right]$')+nb(' dans $\\left[1\\,;4\\right]$'),
  {'m':'1..4','d':'2..4','c':'eval:4*m','n':'0|1|1','t':'1..5','u':'1|-1','y':'eval:c-d','z':'eval:m-4*d','k':'eval:n*(z+t)+(1-n)*((1+u)/2*(y+t)+(1-u)/2*(z-t))'},
  [B('{{n}}',*MZ,('2','Deux solutions',"Une fonction strictement monotone ne prend pas deux fois la même valeur : étudie le signe de $f'(x)$."))],
  ["$f'(x)=-\\dfrac{ {{c}} }{x^2}-{{d}}<0$ : $f$ est strictement décroissante sur $\\left[1\\,;4\\right]$.","$f(1)={{y}}$ et $f(4)={{z}}$.",FIN],H7,{'m':2,'d':2,'n':1,'t':3,'u':1}),
 V(fon('\\mathrm{e}^x+{{p}}x{{q;+}}','$\\left[0\\,;1\\right]$')+nb(' dans $\\left[0\\,;1\\right]$'),
  {'p':'2..5','q':'1..6;±','n':'0|1|1','t':'1..3','u':'1|-1','y':'eval:1+q','k':'eval:n*(y+t)+(1-n)*((1+u)/2*(y+p+1+t)+(1-u)/2*(y-t))'},
  [B('{{n}}',('{{eval:1-n}}','Comparaison des valeurs',"$f$ est strictement croissante : compare ${{k}}$ à $f(0)$ et à $f(1)$. Rappel : $\\mathrm{e}\\approx 2{,}7$."),('2','Deux solutions',"Une fonction strictement monotone ne prend pas deux fois la même valeur : étudie le signe de $f'(x)$."))],
  ["$f'(x)=\\mathrm{e}^x+{{p}}>0$ : $f$ est strictement croissante sur $\\left[0\\,;1\\right]$.","$f(0)={{y}}$ et $f(1)=\\mathrm{e}{{eval:p+q;+}}$, avec $\\mathrm{e}\\approx 2{,}7$.",FIN],H7,{'p':3,'q':-1,'n':1,'t':2,'u':1},["p+q != 0"])])
D3=[('3','Degré',"Une équation de degré $3$ n'a pas toujours trois solutions : compare ${{k}}$ aux valeurs du tableau."),('1','Une seule flèche',"$f$ change deux fois de sens de variation : traite les trois intervalles."),('0','Aucune solution',"Les limites de $f$ en $-\\infty$ et en $+\\infty$ sont infinies, de signes contraires : $f$ prend toutes les valeurs réelles.")]
C3="{{if:n==3|${{k}}$ est strictement compris entre ${{y}}$ et ${{z}}$ : une solution sur chacun des trois intervalles.|{{if:n==2|${{k}}$ est l'une de ces deux valeurs : une solution au changement de sens, et une autre sur un autre intervalle.|${{k}}$ n'est pas compris entre ${{y}}$ et ${{z}}$ : une seule solution.}}}}"
M(D,'O7b-degre-trois',Q7+'2',"Fonction de degré 3 sur ℝ.",N,'TSPE-430',3,180,[
 V(fon('x^3-{{p}}x{{c;+}}',R_)+nb(),{'a':'1..2','p':'eval:3*a^2','c':'1..6;±','r':'-3..3','y':'eval:c+2*a^3','z':'eval:c-2*a^3','k':'eval:c+a^3*r','n':'eval:2-sign(abs(r)-2)'},
  [B('{{n}}',*D3)],["$f'(x)=3x^2-{{p}}$ s'annule en $-{{a}}$ et en ${{a}}$ : $f$ est croissante, puis décroissante sur $\\left[-{{a}}\\,;{{a}}\\right]$, puis croissante.","$f(-{{a}})={{y}}$ et $f({{a}})={{z}}$ ; les limites sont $-\\infty$ en $-\\infty$ et $+\\infty$ en $+\\infty$.",C3],H7,{'a':1,'c':3,'r':2}),
 V(fon('-x^3+{{p}}x^2{{c;+}}',R_)+nb(),{'a':'1..2','p':'eval:3*a','c':'1..6;±','r':'-1..5','y':'eval:c','z':'eval:c+4*a^3','k':'eval:c+a^3*r','n':'eval:2-sign(abs(r-2)-2)'},
  [B('{{n}}',*D3)],["$f'(x)=-3x^2+{{eval:2*p}}x=3x({{eval:2*a}}-x)$ s'annule en $0$ et en ${{eval:2*a}}$ : $f$ est décroissante, puis croissante sur $\\left[0\\,;{{eval:2*a}}\\right]$, puis décroissante.","$f(0)={{y}}$ et $f({{eval:2*a}})={{z}}$ ; les limites sont $+\\infty$ en $-\\infty$ et $-\\infty$ en $+\\infty$.",C3],H7,{'a':1,'c':3,'r':4}),
 V(fon('x^3+{{p}}x{{c;+}}',R_)+nb(),{'p':'2..9','c':'1..9;±','k':'-9..9'},
  [B('1',('3','Degré',"Une équation de degré $3$ n'a pas toujours trois solutions : étudie le signe de $f'(x)$."),D3[2])],
  ["$f'(x)=3x^2+{{p}}>0$ : $f$ est strictement croissante sur $\\mathbb{R}$.","Ses limites sont $-\\infty$ en $-\\infty$ et $+\\infty$ en $+\\infty$ : elle prend une seule fois chaque valeur, donc ${{k}}$ aussi."],H7,{})])
M(D,'O7c-exponentielle',Q7+'3',"Avec une exponentielle, sur ℝ.",N,'TSPE-430',3,180,[
 V(fon('{{a}}\\mathrm{e}^x-{{a}}x{{c;+}}',R_)+nb(),{'a':'2..5','c':'1..6;±','r':'-3..4','m':'eval:a+c','k':'eval:m+r','n':'eval:1+sign(r)'},
  [B('{{n}}',('1','Une seule flèche',"$f$ change de sens de variation en $0$ : compare ${{k}}$ à $f(0)={{m}}$."),('2','Minimum mal comparé',"Compare ${{k}}$ au minimum de $f$ : $f(0)={{m}}$."),('0','Aucune solution',"Compare ${{k}}$ au minimum de $f$ : $f(0)={{m}}$."))],
  ["$f'(x)={{a}}\\mathrm{e}^x-{{a}}={{a}}(\\mathrm{e}^x-1)$ est négatif avant $0$ et positif après : $f$ est décroissante, puis croissante.","Son minimum est $f(0)={{m}}$, et ses limites sont $+\\infty$ des deux côtés.","{{if:n==2|${{k}}$ est plus grand que ${{m}}$ : une solution de chaque côté de $0$, donc $2$.|{{if:n==1|${{k}}$ est égal au minimum : la seule solution est $0$.|${{k}}$ est plus petit que le minimum ${{m}}$ : aucune solution.}}}}"],H7,{'a':2,'c':1,'r':1}),
 V(fon('(x-{{a}})\\,\\mathrm{e}^x',R_)+nb(),{'a':'2..4','d':'eval:a-1','k':'-12..-1','n':'eval:1+sign(k+exp(a-1))'},
  [B('{{n}}',('1','Une seule flèche',"$f$ change de sens de variation en ${{d}}$ : traite les deux intervalles."),('{{eval:2-n}}','Minimum mal comparé',"Compare ${{k}}$ au minimum de $f$ : $f({{d}})=-\\mathrm{e}^{ {{d}} }$."))],
  ["$f'(x)=\\mathrm{e}^x+(x-{{a}})\\mathrm{e}^x=(x-{{d}})\\mathrm{e}^x$ : $f$ est décroissante jusqu'à ${{d}}$, puis croissante.","Son minimum est $f({{d}})=-\\mathrm{e}^{ {{d}} }\\approx {{if:a==2|-2{,}7|{{if:a==3|-7{,}4|-20{,}1}}}}$. Ses limites sont $0$ en $-\\infty$ et $+\\infty$ en $+\\infty$.","{{if:n==2|${{k}}$ est compris entre le minimum et $0$ : une solution sur chaque intervalle, donc $2$.|${{k}}$ est plus petit que le minimum : aucune solution.}}"],H7,{'a':3,'k':-2}),
 V(fon('(x-{{a}})\\,\\mathrm{e}^x',R_)+nb(),{'a':'2..5','d':'eval:a-1','k':'0..6'},
  [B('1',('2','Limite comptée',"Quand $x$ tend vers $-\\infty$, $f(x)$ tend vers $0$ en restant négatif : $f$ ne prend pas la valeur ${{k}}$ de ce côté."),('0','Aucune solution',"$f$ tend vers $+\\infty$ en $+\\infty$ : elle passe par la valeur ${{k}}$."))],
  ["$f'(x)=\\mathrm{e}^x+(x-{{a}})\\mathrm{e}^x=(x-{{d}})\\mathrm{e}^x$ : $f$ est décroissante jusqu'à ${{d}}$, puis croissante.","Avant ${{d}}$, $f$ descend de la limite $0$, jamais atteinte, vers un minimum négatif : aucune solution.","Après ${{d}}$, $f$ monte de ce minimum négatif vers $+\\infty$ : une seule solution."],H7,{})])
# O8
Q8="Trouver pour quelles valeurs de k une équation a un nombre donné de solutions : cas "
def q8(n): return "\n\nL'équation $f(x)=k$ a exactement %s pour $k\\in ?$."%n
H8="Imagine une droite horizontale à la hauteur $k$ : combien de fois coupe-t-elle la courbe quand tu la fais monter ?"
S=lambda a,*e:B(a,*e,answerKind='intervalles')
def w(a,b): return '{{if:w>0|%s|%s}}'%(a,b)
exact=lambda k,n:"Pour $k=%s$, l'équation a %s : regarde les bornes de ton intervalle."%(k,n)
CMM={'c':'-5..-1','d':'0..5','w':'1|-1','m':'-6..1','h':'3..8','M':'eval:m+h'}
TMM=tab(['-inf','{{c}}','{{d}}','+inf'],[(minf,lo),(w('{{M}}','{{m}}'),hi),(w('{{m}}','{{M}}'),lo),(pinf,hi)])
M(D,'O8a-trois-solutions',Q8+'1',"Trois solutions.",N,'TSPE-429',3,75,[
 V(VT%R_+TMM+q8('trois solutions'),CMM,
  [S(']{{m}};{{M}}[',('[{{m}};{{M}}]','Extremums compris',exact('{{M}}','seulement deux solutions')),(']-\\infty;{{m}}[\\cup]{{M}};+\\infty[','Une seule solution',"Pour ces valeurs de $k$, une seule flèche est coupée."))],
  ["Les trois flèches passent par $k$ quand $k$ est strictement compris entre ${{m}}$ et ${{M}}$.","Pour $k={{m}}$ ou $k={{M}}$, il n'y a que deux solutions.","Donc $k\\in\\left]{{m}}\\,;{{M}}\\right[$."],H8,{}),
 V(VT%'$\\left[{{x1}}\\,;{{x4}}\\right]$'+tab(['{{x1}}','{{x2}}','{{x3}}','{{x4}}'],[('{{y}}',lo),(w('{{M}}','{{m}}'),hi),(w('{{m}}','{{M}}'),lo),('{{z}}',hi)])+q8('trois solutions'),
  {**X,'w':'1|-1','m':'-6..0','p':'2..4','q':'2..4','r':'1..3','y':'eval:m+p','M':'eval:m+p+q','z':'eval:(1+w)/2*(M+r)+(1-w)/2*(m-r)'},
  [S(w('[{{y}};{{M}}[',']{{m}};{{y}}]'),(']{{m}};{{M}}[','Première flèche oubliée',"La première flèche part de ${{y}}$ : elle ne prend pas toutes les valeurs entre ${{m}}$ et ${{M}}$."),(w(']{{y}};{{M}}[',']{{m}};{{y}}['),'Borne exclue à tort',"Pour $k={{y}}$, la première flèche donne la solution $x={{x1}}$ : compte bien."),(w('[{{y}};{{M}}]','[{{m}};{{y}}]'),'Extremum compris',exact(w('{{M}}','{{m}}'),'seulement deux solutions')))],
  ["La première flèche va de ${{y}}$ à "+w('${{M}}$','${{m}}$')+", valeurs comprises ; les deux autres passent aussi par toutes ces valeurs.","Pour $k={{y}}$ : trois solutions, dont $x={{x1}}$. Pour $k="+w('{{M}}','{{m}}')+"$ : deux seulement.","Donc $k\\in "+w('\\left[{{y}}\\,;{{M}}\\right[','\\left]{{m}}\\,;{{y}}\\right]')+"$."],H8,{})])
LM={'c':'-4..4','w':'1|-1','L':'-5..5','h':'2..7','m':'eval:L+w*h'}
def o8b(g):
    v=[('{{L}}',lo),('{{m}}',hi),(minf,lo)]
    return V(VT%R_+tab(['-inf','{{c}}','+inf'],v if g else v[::-1])+q8('deux solutions'),LM,
     [S(w(']{{L}};{{m}}[',']{{m}};{{L}}['),(w('[{{L}};{{m}}[',']{{m}};{{L}}]'),'Limite comprise',"${{L}}$ est une limite : $f$ ne l'atteint pas de ce côté."),(w(']{{L}};{{m}}]','[{{m}};{{L}}['),'Extremum compris',exact('{{m}}','une seule solution')),(w(']-\\infty;{{m}}[',']{{m}};+\\infty['),'Une flèche oubliée',"L'une des flèches part de la limite ${{L}}$ : elle ne passe pas par toutes ces valeurs."))],
     ["Une flèche prend les valeurs entre ${{L}}$ et ${{m}}$, sans atteindre la limite ${{L}}$ ; l'autre prend toutes les valeurs {{if:w>0|inférieures|supérieures}} ou égales à ${{m}}$.","Pour $k={{m}}$, la seule solution est $x={{c}}$.","Donc $k\\in "+w('\\left]{{L}}\\,;{{m}}\\right[','\\left]{{m}}\\,;{{L}}\\right[')+"$."],H8,{})
M(D,'O8b-deux-solutions',Q8+'2',"Deux solutions, avec une limite finie.",N,'TSPE-429',3,75,[
 o8b(True),o8b(False),
 V(VT%'$\\left[{{x0}}\\,;+\\infty\\right[$'+tab(['{{x0}}','{{c}}','+inf'],[('{{y}}',lo),('{{m}}',hi),('{{L}}',lo)])+q8('deux solutions'),
  {'x0':'-4..0','l':'1..5','c':'eval:x0+l','w':'1|-1','L':'-4..4','s':'1..3','h':'2..5','y':'eval:L+w*s','m':'eval:L+w*(s+h)'},
  [S(w('[{{y}};{{m}}[',']{{m}};{{y}}]'),(w(']{{L}};{{m}}[',']{{m}};{{L}}['),'Première flèche oubliée',"La première flèche part de ${{y}}$ : elle ne passe pas par toutes ces valeurs."),(w(']{{y}};{{m}}[',']{{m}};{{y}}['),'Borne exclue à tort',"Pour $k={{y}}$, la première flèche donne la solution $x={{x0}}$ : compte bien."),(w('[{{y}};{{m}}]','[{{m}};{{y}}]'),'Extremum compris',exact('{{m}}','une seule solution')))],
  ["La première flèche va de ${{y}}$ à ${{m}}$, valeurs comprises ; la deuxième va de ${{m}}$ vers la limite ${{L}}$ et passe aussi par ces valeurs.","Pour $k={{y}}$ : deux solutions, dont $x={{x0}}$. Pour $k={{m}}$ : une seule.","Donc $k\\in "+w('\\left[{{y}}\\,;{{m}}\\right[','\\left]{{m}}\\,;{{y}}\\right]')+"$."],H8,{})])
RE1="Écris une réunion d'ensembles, avec $\\cup$."
def o8c(g):
    v=[('{{L}}',lo),('{{m}}',hi),(minf,lo)]
    return V(VT%R_+tab(['-inf','{{c}}','+inf'],v if g else v[::-1])+q8('une solution')+" "+RE1,LM,
     [S(w(']-\\infty;{{L}}]\\cup\\{ {{m}} \\}','\\{ {{m}} \\}\\cup[{{L}};+\\infty['),(w(']-\\infty;{{L}}]','[{{L}};+\\infty['),'Extremum oublié',"Que se passe-t-il pour $k={{m}}$, la valeur extrême de $f$ ?"),(w(']-\\infty;{{L}}[\\cup\\{ {{m}} \\}','\\{ {{m}} \\}\\cup]{{L}};+\\infty['),'Limite exclue à tort',"Pour $k={{L}}$, l'une des flèches n'atteint pas ${{L}}$, mais l'autre passe par cette valeur."),(w(']{{L}};{{m}}[',']{{m}};{{L}}['),'Deux solutions',"Pour ces valeurs de $k$, les deux flèches sont coupées."))],
     ["Pour $k={{m}}$, la seule solution est $x={{c}}$.","Une flèche prend toutes les valeurs {{if:w>0|inférieures|supérieures}} ou égales à ${{m}}$ ; l'autre reste entre ${{L}}$ et ${{m}}$ sans atteindre ${{L}}$. Une seule flèche donne donc une solution quand $k"+w('\\leqslant','\\geqslant')+" {{L}}$.","Donc $k\\in "+w('\\left]-\\infty\\,;{{L}}\\right]\\cup\\left\\{ {{m}} \\right\\}','\\left\\{ {{m}} \\right\\}\\cup\\left[{{L}}\\,;+\\infty\\right[')+"$."],H8,{})
M(D,'O8c-une-solution',Q8+'3',"Une seule solution : une réunion d'ensembles.",N,'TSPE-429',3,90,[
 V(VT%R_+TMM+q8('une solution')+" "+RE1,CMM,
  [S(']-\\infty;{{m}}[\\cup]{{M}};+\\infty[',(']-\\infty;{{m}}]\\cup[{{M}};+\\infty[','Extremums compris',exact('{{M}}','deux solutions')),(']{{m}};{{M}}[','Trois solutions',"Pour ces valeurs de $k$, les trois flèches sont coupées."))],
  ["Entre ${{m}}$ et ${{M}}$, les trois flèches sont coupées ; pour $k={{m}}$ ou $k={{M}}$, il y a deux solutions.","En dehors, une seule flèche est coupée.","Donc $k\\in\\left]-\\infty\\,;{{m}}\\right[\\cup\\left]{{M}}\\,;+\\infty\\right[$."],H8,{}),
 o8c(True),o8c(False)])
# O9 : étiquettes à ranger
Q9="Remettre une démonstration dans l'ordre : cas "
H9="Pour lire les valeurs prises par la fonction, il faut connaître ses variations ; pour connaître ses variations, il faut dériver."
def o9(eq,ou,fonc,etapes,juste,faux,corr):
    return V("On veut démontrer que l'équation $%s$ a une unique solution dans $%s$. On note $%s$. Remets les étapes dans l'ordre.\n\n```ranger\nsigne: aucun\n"%(eq,ou,fonc)+'\n'.join('- '+e for e in etapes)+"\n```",{},[],corr,H9,{},justes=juste,extra=[("Deux étapes échangées",faux)])
J4=['3','0','1','2']; F4=['3','1','0','2']
import json as _j,os as _o
_f=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'ordre5.json')
J5=_j.load(open(_f)) if _o.path.exists(_f) else ['0','1','2','3','4']
F5=[J5[0],J5[2],J5[1]]+J5[3:]
CO=["Dériver demande d'abord que la fonction soit dérivable ; elle est alors continue.","Le signe de la dérivée donne la stricte monotonie.","On situe ensuite la valeur cherchée, puis on conclut avec les trois hypothèses."]
TV="D'après le corollaire du théorème des valeurs intermédiaires, "
def quatre(eq,a,b,fx,der,sens,ya,yb,k):
    J=I(a,b); return o9(eq,J,'f(x)='+fx,["$f$ est dérivable, donc continue, sur $%s$."%J,"On peut donc dériver : pour tout $x$ de $%s$, $f'(x)=%s$, donc $f$ est strictement %s sur $%s$."%(J,der,sens,J),"Comme $f$ est strictement %s, elle va de $f(%s)=%s$ à $f(%s)=%s$ : le nombre $%s$ est compris entre ces deux valeurs."%(sens,a,ya,b,yb,k),TV+"l'équation $f(x)=%s$ a une unique solution dans $%s$."%(k,J)],J4,F4,CO)
M(D,'O9a-demonstration-sur-un-intervalle',Q9+'1',"Sur un intervalle [a ; b].",N,'TSPE-430',2,120,[
 quatre('x^3+2x=5','1','2','x^3+2x','3x^2+2>0','croissante','3','12','5'),
 quatre('\\dfrac{4}{x}-x=1','1','4','\\dfrac{4}{x}-x','-\\dfrac{4}{x^2}-1<0','décroissante','3','-3','1'),
 quatre('\\mathrm{e}^x+3x=2','0','1','\\mathrm{e}^x+3x','\\mathrm{e}^x+3>0','croissante','1','\\mathrm{e}+3','2')])
def cinq(eq,fx,der,sens,g,d,k):
    L=lambda s:"\\displaystyle\\lim_{x\\to %s\\infty}f(x)"%s
    return o9(eq,'\\mathbb{R}','f(x)='+fx,["$f$ est dérivable, donc continue, sur $\\mathbb{R}$.","On peut donc dériver : pour tout réel $x$, $f'(x)=%s$."%der,"La dérivée est strictement %s, donc $f$ est strictement %s sur $\\mathbb{R}$."%({"croissante":"positive"}.get(sens,"négative"),sens),"Comme $f$ est strictement %s, elle va de $%s=%s$ à $%s=%s$ : le nombre $%s$ est compris entre ces deux limites."%(sens,L('-'),g,L('+'),d,k),TV+"l'équation $f(x)=%s$ a une unique solution dans $\\mathbb{R}$."%k],J5,F5,CO)
M(D,'O9b-demonstration-sur-r',Q9+'2',"Sur ℝ, avec les limites.",N,'TSPE-430',2,120,[
 cinq('x^3+x=7','x^3+x','3x^2+1>0','croissante','-\\infty','+\\infty','7'),
 cinq('-x^3-4x=3','-x^3-4x','-3x^2-4<0','décroissante','+\\infty','-\\infty','3'),
 cinq('\\mathrm{e}^x+2x=-1','\\mathrm{e}^x+2x','\\mathrm{e}^x+2>0','croissante','-\\infty','+\\infty','-1')])

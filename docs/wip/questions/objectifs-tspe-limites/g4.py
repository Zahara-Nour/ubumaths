from lib import *
from g2 import two,U,sg,u1
D='tspe-objectifs-limites-comparer'; CE=' > comparaison et encadrement'
def ineg(cond,ine,ou,rep,errs,st,vs,dr,h,conds=()): return V("Pour tout réel "+cond+", une fonction $f$ vérifie :\n\n$$"+ine+"$$\n\n$\\displaystyle\\lim_{x\\to"+ou+"}f(x)=?$",vs,[B(rep,*errs)],st,h,dr,conds)
H15="Cherche la limite de l'autre membre de l'inégalité, puis compare."
nc=('0','Limite nulle',"L'autre membre de l'inégalité tend vers l'infini, pas vers $0$.")
M(D,'O15a-comparaison-trouver-la-limite',"Trouver une limite infinie par comparaison : cas 1","Inégalité donnée, limite à trouver.",CE,'TSPE-582',2,45,[
 ineg('$x>0$','f(x)\\geqslant {{a}}x^2{{b;+}}',PI,PI,[(MI,'Signe',"$f(x)$ est plus grand qu'une expression qui tend vers $+\\infty$."),('{{b}}','Terme constant',"${{a}}x^2$ devient très grand.")],["${{a}}x^2{{b;+}}$ tend vers $+\\infty$, et $f(x)$ est plus grand.","Par comparaison, $f(x)$ tend vers $+\\infty$."],{'a':'2..9','b':'1..9;±'},{'a':3,'b':-5},H15),
 ineg('$x$','f(x)\\leqslant {{k}}x{{c;+}}','{{if:k>0|-|+}}\\infty',MI,[(PI,'Signe',"$f(x)$ est plus petit qu'une expression qui tend vers $-\\infty$."),('{{c}}','Terme constant',"${{k}}x$ ne tend pas vers $0$.")],["En ${{if:k>0|-|+}}\\infty$, ${{k}}x{{c;+}}$ tend vers $-\\infty$, et $f(x)$ est plus petit.","Par comparaison, $f(x)$ tend vers $-\\infty$."],{'k':'2..9;±','c':'1..9;±'},{'k':-3,'c':5},H15),
 ineg('$x>0$','f(x)\\geqslant \\mathrm{e}^{x}-{{a}}',PI,PI,[(MI,'Signe',"$f(x)$ est plus grand qu'une expression qui tend vers $+\\infty$."),nc],["$\\mathrm{e}^x-{{a}}$ tend vers $+\\infty$, et $f(x)$ est plus grand.","Par comparaison, $f(x)$ tend vers $+\\infty$."],{'a':'1..9'},{'a':3},H15),
 ineg('$x>0$','f(x)\\leqslant {{b}}-{{a}}\\sqrt{x}',PI,MI,[(PI,'Signe',"$f(x)$ est plus petit qu'une expression qui tend vers $-\\infty$."),('{{b}}','Terme constant',"$\\sqrt{x}$ ne tend pas vers $0$.")],["${{b}}-{{a}}\\sqrt{x}$ tend vers $-\\infty$, et $f(x)$ est plus petit.","Par comparaison, $f(x)$ tend vers $-\\infty$."],{'a':'2..9','b':'1..9'},{'a':3,'b':5},H15)])
C15=choix(["$f(x)$ tend vers $+\\infty$","$f(x)$ tend vers $-\\infty$","on ne peut pas conclure"],fixe=True)
def o15b(ine,j,vs,dr,ph,er):
    lab=['Vers +∞','Vers −∞','Pas de conclusion']
    return V("Pour tout réel $x>0$, une fonction $f$ vérifie :\n\n$$"+ine+"$$\n\nQuand $x$ tend vers $+\\infty$ :\n\n"+C15,vs,[B(str(j),*[(str(k),lab[k],er[k]) for k in range(3) if k!=j])],[ph],"Cherche la limite de l'autre membre. $f(x)$ est-il au-dessus ou au-dessous ?",dr)
des="$f(x)$ est au-dessous d'une expression qui tend vers $+\\infty$ : rien ne l'oblige à la suivre."; aus="$f(x)$ est au-dessus d'une expression qui tend vers $-\\infty$ : rien ne l'oblige à la suivre."
M(D,'O15b-comparaison-peut-on-conclure',"Trouver une limite infinie par comparaison : cas 2","L'inégalité permet-elle de conclure ?",CE,'TSPE-582',2,45,[
 o15b('f(x)\\geqslant {{a}}x^{ {{n}} }+{{b}}',0,{'a':'2..9','n':'2|3','b':'1..9'},{'a':3,'n':2,'b':1},"$f(x)$ est au-dessus d'une expression qui tend vers $+\\infty$ : $f(x)$ tend aussi vers $+\\infty$.",{1:"$f(x)$ est au-dessus d'une expression qui tend vers $+\\infty$.",2:"$f(x)$ est au-dessus d'une expression qui tend vers $+\\infty$ : elle est poussée vers le haut."}),
 o15b('f(x)\\leqslant {{b}}-{{a}}x^{ {{n}} }',1,{'a':'2..9','n':'2|3','b':'1..9'},{'a':3,'n':2,'b':1},"$f(x)$ est au-dessous d'une expression qui tend vers $-\\infty$ : $f(x)$ tend aussi vers $-\\infty$.",{0:"$f(x)$ est au-dessous d'une expression qui tend vers $-\\infty$.",2:"$f(x)$ est au-dessous d'une expression qui tend vers $-\\infty$ : elle est poussée vers le bas."}),
 o15b('f(x)\\leqslant {{a}}x^{ {{n}} }+{{b}}',2,{'a':'2..9','n':'2|3','b':'1..9'},{'a':3,'n':2,'b':1},des+" On ne peut pas conclure.",{0:des,1:"L'autre membre tend vers $+\\infty$, pas vers $-\\infty$."}),
 o15b('f(x)\\geqslant {{b}}-{{a}}x^{ {{n}} }',2,{'a':'2..9','n':'2|3','b':'1..9'},{'a':3,'n':2,'b':1},aus+" On ne peut pas conclure.",{0:"L'autre membre tend vers $-\\infty$, pas vers $+\\infty$.",1:aus})])
H16="Cherche la limite de chaque borne."
el=[('0','Constante oubliée',"Seuls les termes ajoutés à ${{L}}$ tendent vers $0$."),(PI,'Terme en inverse',"Les termes ajoutés à ${{L}}$ tendent vers $0$, pas vers l'infini.")]
fin="Par encadrement, $f(x)$ tend vers ${{L}}$."
M(D,'O16a-encadrement-meme-limite',"Trouver la limite d'une fonction encadrée : cas 1","Les deux bornes ont la même limite.",CE,'TSPE-582',2,45,[
 ineg('$x>0$','{{L}}-\\dfrac{ {{a}} }{x}\\leqslant f(x)\\leqslant {{L}}+\\dfrac{ {{b}} }{x^2}',PI,'{{L}}',el,["Les deux bornes tendent vers ${{L}}$.",fin],{'L':'1..9;±','a':'1..9','b':'1..9'},{'L':-3,'a':2,'b':5},H16),
 ineg('$x>0$','\\lvert f(x){{eval:-L;+}}\\rvert\\leqslant \\dfrac{ {{a}} }{x}',PI,'{{L}}',[('0','Écart et limite',"C'est l'écart entre $f(x)$ et ${{L}}$ qui tend vers $0$, pas $f(x)$."),('{{eval:-L}}','Signe',"L'écart entre $f(x)$ et un nombre $\\ell$ s'écrit $\\lvert f(x)-\\ell\\rvert$ : cherche $\\ell$.")],["L'écart entre $f(x)$ et ${{L}}$ est plus petit que $\\dfrac{ {{a}} }{x}$, qui tend vers $0$.","Donc $f(x)$ tend vers ${{L}}$."],{'L':'1..9;±','a':'1..9'},{'L':-3,'a':2},"Que devient l'écart entre $f(x)$ et ${{L}}$ quand $x$ devient très grand ?".replace("${{L}}$","ce nombre")),
 ineg('$x$','{{L}}-{{a}}\\mathrm{e}^{-x}\\leqslant f(x)\\leqslant {{L}}+{{b}}\\mathrm{e}^{-x}',PI,'{{L}}',el,["$\\mathrm{e}^{-x}$ tend vers $0$ : les deux bornes tendent vers ${{L}}$.",fin],{'L':'1..9;±','a':'2..9','b':'2..9'},{'L':-3,'a':2,'b':5},H16)])
Q16="Coche les encadrements, vrais pour tout réel $x>0$, qui permettent de trouver la limite de $f$ en $+\\infty$.\n\n"
dif="Les deux bornes ont des limites différentes : $f(x)$ peut rester n'importe où entre les deux."
infb="Une des bornes tend vers l'infini : l'encadrement ne resserre pas $f(x)$."
M(D,'O16b-encadrement-peut-on-conclure',"Trouver la limite d'une fonction encadrée : cas 2","L'encadrement permet-il de conclure ?",CE,'TSPE-582',2,75,[
 V(Q16+choix(["${{L}}-\\dfrac{1}{x}\\leqslant f(x)\\leqslant {{L}}+\\dfrac{ {{a}} }{x}$","${{b}}\\leqslant f(x)\\leqslant {{b}}+\\mathrm{e}^{-x}$","${{L}}-\\dfrac{1}{x}\\leqslant f(x)\\leqslant {{eval:L+1}}$","${{b}}\\leqslant f(x)\\leqslant {{b}}+x$","$-{{a}}-\\dfrac{1}{x}\\leqslant f(x)\\leqslant {{a}}+\\dfrac{1}{x}$"],plus=True),{'L':'1..9','a':'2..9','b':'1..9'},[B('0;1',('2','Bornes différentes',dif),('3','Borne infinie',infb),('4','Bornes opposées',"Les bornes tendent vers $-{{a}}$ et vers ${{a}}$ : ce sont deux limites différentes."))],["On peut conclure quand les deux bornes ont la même limite finie : c'est le cas quand elles tendent toutes les deux vers ${{L}}$, ou toutes les deux vers ${{b}}$."],H16,{'L':3,'a':2,'b':5},['L != b']),
 V(Q16+choix(["$\\dfrac{ {{a}}x-1 }{x}\\leqslant f(x)\\leqslant \\dfrac{ {{a}}x+1 }{x}$","$-\\dfrac{ {{b}} }{x^2}\\leqslant f(x)\\leqslant \\dfrac{ {{b}} }{x}$","$-{{b}}\\leqslant f(x)\\leqslant {{b}}$","$\\dfrac{1}{x}\\leqslant f(x)\\leqslant 1+\\dfrac{1}{x}$","$\\dfrac{1}{x}\\leqslant f(x)\\leqslant {{a}}x$"],plus=True),{'a':'2..9','b':'2..9'},[B('0;1',('2','Fonction bornée',"$f$ est bornée, mais elle peut osciller sans avoir de limite."),('3','Bornes différentes',dif),('4','Borne infinie',infb))],["On peut conclure quand les deux bornes ont la même limite finie : ${{a}}$ dans un cas, $0$ dans l'autre."],H16,{'a':3,'b':5})])
H17="Un cosinus ou un sinus reste compris entre $-1$ et $1$ : encadre $f(x)$."
trig=lambda x:"{{if:t>0|\\cos x|\\sin x}}"
bo=lambda c:"Le terme en {{if:t>0|cosinus|sinus}} reste compris entre $-{{%s}}$ et ${{%s}}$."%(c,c)
def o17(ex,ou,rep,errs,st,vs,dr,dom='sur $\\mathbb{R}$'): return V(soit(ex,dom)+"\n\n$\\displaystyle\\lim_{x\\to"+ou+"}f(x)=?$",{**vs,'t':'1|-1'},[B(rep,*errs)],st,H17,{**dr,'t':1})
os_=('0','Terme borné seul',"Le terme en {{if:t>0|cosinus|sinus}} reste borné, mais l'autre terme tend vers l'infini.")
M(D,'O17a-trigonometrie-limite-infinie',"Trouver une limite avec un cosinus ou un sinus : cas 1","Limite infinie.",CE,'TSPE-582',2,60,[
 o17('{{a}}x^2+{{c}}'+trig(0),U(),inf('a'),[sg('a',"Regarde le signe de ${{a}}x^2$ : il l'emporte sur le terme borné."),os_],[bo('c'),"${{a}}x^2$ tend vers ${{if:a>0|+\\infty|-\\infty}}$ : par comparaison, $f(x)$ aussi."],{'a':'2..9;±','c':'2..9','u':'1|-1'},{'a':-3,'c':2,'u':-1}),
 o17('{{a}}x+{{c}}'+trig(0),U(),inf('a*u'),[sg('a*u',"Regarde le signe de ${{a}}x$ : il l'emporte sur le terme borné."),os_],[bo('c'),"${{a}}x$ tend vers ${{if:a*u>0|+\\infty|-\\infty}}$ : par comparaison, $f(x)$ aussi."],{'a':'2..9;±','c':'2..9','u':'1|-1'},{'a':-3,'c':2,'u':-1}),
 o17('{{a}}\\mathrm{e}^{x}+{{c}}'+trig(0),PI,inf('a'),[sg('a',"Regarde le signe de ${{a}}$ : l'exponentielle l'emporte sur le terme borné."),os_],[bo('c'),"${{a}}\\mathrm{e}^x$ tend vers ${{if:a>0|+\\infty|-\\infty}}$ : par comparaison, $f(x)$ aussi."],{'a':'2..9;±','c':'2..9'},{'a':-3,'c':2})])
pdl="Un cosinus ou un sinus n'a pas de limite, mais il reste borné : ici, il est écrasé."
M(D,'O17b-trigonometrie-limite-finie',"Trouver une limite avec un cosinus ou un sinus : cas 2","Limite finie.",CE,'TSPE-582',2,60,[
 o17('\\dfrac{ {{c}}'+trig(0)+' }{x^2+{{b}}}',U(),'0',[(PI,'Limite du dénominateur',"C'est le dénominateur qui a une limite infinie, pas le quotient."),('{{c}}','Terme borné',pdl)],["Le numérateur reste compris entre $-{{c}}$ et ${{c}}$, et le dénominateur tend vers $+\\infty$.","Par encadrement, $f(x)$ tend vers $0$."],{'c':'2..9','b':'1..9','u':'1|-1'},{'c':3,'b':5,'u':1}),
 o17('{{c}}\\mathrm{e}^{-x}'+trig(0),PI,'0',[(PI,"Signe de l'exposant","$\\mathrm{e}^{-x}$ tend vers $0$ en $+\\infty$."),('{{c}}','Terme borné',pdl)],["$f(x)$ reste compris entre $-{{c}}\\mathrm{e}^{-x}$ et ${{c}}\\mathrm{e}^{-x}$, qui tendent vers $0$.","Par encadrement, $f(x)$ tend vers $0$."],{'c':'2..9'},{'c':3}),
 o17('{{L}}+\\dfrac{ '+trig(0)+' }{x}',PI,'{{L}}',[('0','Constante oubliée',"Le quotient tend vers $0$, mais ${{L}}$ reste."),('{{eval:L+1}}','Terme borné',pdl)],["Le quotient reste compris entre $-\\dfrac{1}{x}$ et $\\dfrac{1}{x}$, qui tendent vers $0$.","Donc $f(x)$ tend vers ${{L}}$."],{'L':'1..9;±'},{'L':-3},R0),
 o17('\\dfrac{ {{a}}x+{{c}}'+trig(0)+' }{x}',PI,'{{a}}',[(PI,'Numérateur seul',"Le dénominateur tend aussi vers l'infini : sépare la fraction en deux."),('0','Terme en x oublié',"${{a}}x$ divisé par $x$ donne ${{a}}$.")],["$f(x)$ est la somme de ${{a}}$ et d'un quotient compris entre $-\\dfrac{ {{c}} }{x}$ et $\\dfrac{ {{c}} }{x}$.","Ce quotient tend vers $0$, donc $f(x)$ tend vers ${{a}}$."],{'a':'2..9;±','c':'2..9'},{'a':-3,'c':2},R0)])
# O18
C18=choix(["les opérations sur les limites, directement","factoriser par le terme qui l'emporte","les croissances comparées","comparer ou encadrer"],fixe=True)
LB=['Opérations','Factoriser','Croissances comparées','Comparer ou encadrer']
G={0:"Les opérations directes donnent une forme indéterminée.",1:"Il n'y a pas de somme à factoriser ici.",2:"Les croissances comparées servent quand une exponentielle et une puissance de $x$ donnent une forme indéterminée.",3:"Comparer ou encadrer sert quand un terme n'a pas de limite, comme un cosinus ou un sinus."}
def meth(j,liste,er={}):
    r=[]
    for ex,ou,vs,dr,ph in liste:
        e={**G,**er}
        r.append(V("On cherche la limite en $"+ou+"$ de $f(x)="+ex+"$.\n\nLa méthode adaptée est :\n\n"+C18,vs,[B(str(j),*[(str(k),LB[k],e[k]) for k in range(4) if k!=j])],[ph],"Cherche la limite de chaque morceau : y a-t-il une forme indéterminée ? un terme sans limite ?",dr))
    return r
ab={'a':'2..9','b':'2..9'}; dab={'a':3,'b':5}; T18="Choisir la méthode pour calculer une limite : cas %d"
pas="Il n'y a pas de forme indéterminée : inutile de transformer l'expression."
M(D,'O18a-methode-operations',T18%1,"Réponse : opérations directes.",'','TSPE-581',2,45,meth(0,[
 ('{{a}}x^2+\\dfrac{ {{b}} }{x}',PI,ab,dab,"${{a}}x^2$ tend vers $+\\infty$ et $\\dfrac{ {{b}} }{x}$ vers $0$ : la somme se calcule directement."),
 ('{{a}}x^2\\mathrm{e}^{x}',PI,{'a':'2..9'},{'a':3},"Les deux facteurs tendent vers $+\\infty$ : le produit se calcule directement."),
 ('{{a}}x^3+{{b}}x',PI,ab,dab,"Les deux termes tendent vers $+\\infty$ : la somme se calcule directement."),
 ('\\dfrac{ {{a}}+\\mathrm{e}^{-x} }{x^2+{{b}}}',PI,ab,dab,"Le numérateur tend vers ${{a}}$ et le dénominateur vers $+\\infty$ : le quotient se calcule directement.")],{1:pas,2:pas}))
M(D,'O18b-methode-factoriser',T18%2,"Réponse : factoriser.",FI:=' > formes indéterminées','TSPE-583',2,45,meth(1,[
 ('{{a}}x^3-{{b}}x^2',PI,ab,dab,"C'est une forme $\\infty-\\infty$, sans exponentielle : on factorise par $x^3$."),
 ('\\dfrac{ {{a}}x^2+1 }{x^2+{{b}}x}',PI,ab,dab,"C'est une forme $\\dfrac{\\infty}{\\infty}$, sans exponentielle : on factorise par $x^2$ en haut et en bas."),
 ('\\dfrac{ {{a}}\\mathrm{e}^{x}+1 }{\\mathrm{e}^{x}+{{b}}}',PI,ab,dab,"C'est une forme $\\dfrac{\\infty}{\\infty}$ : on factorise par $\\mathrm{e}^x$ en haut et en bas."),
 ('{{a}}x-{{b}}\\sqrt{x}',PI,ab,dab,"C'est une forme $\\infty-\\infty$, sans exponentielle : on factorise par $x$.")],{2:"Aucune exponentielle ne s'oppose ici à une puissance de $x$."}))
np={'a':'2..9','n':'2..5'}; dnp={'a':3,'n':2}
M(D,'O18c-methode-croissances-comparees',T18%3,"Réponse : croissances comparées.",' > croissances comparées','TSPE-580',2,45,meth(2,[
 ('{{a}}x^{ {{n}} }\\mathrm{e}^{-x}',PI,np,dnp,"C'est une forme $\\infty\\times0$ avec une puissance et une exponentielle."),
 ('\\dfrac{\\mathrm{e}^{x} }{ {{a}}x^{ {{n}} } }',PI,np,dnp,"C'est une forme $\\dfrac{\\infty}{\\infty}$ avec une puissance et une exponentielle."),
 ('{{a}}x^{ {{n}} }\\mathrm{e}^{x}',MI,np,dnp,"C'est une forme $\\infty\\times0$ avec une puissance et une exponentielle.")]))
M(D,'O18d-methode-comparer',T18%4,"Réponse : comparer ou encadrer.",CE,'TSPE-582',2,45,meth(3,[
 ('\\dfrac{ {{a}}\\cos x }{x}',PI,{'a':'2..9'},{'a':3},"$\\cos x$ n'a pas de limite, mais il reste compris entre $-1$ et $1$ : on encadre $f(x)$."),
 ('{{a}}x+{{b}}\\sin x',PI,ab,dab,"$\\sin x$ n'a pas de limite, mais il reste compris entre $-1$ et $1$ : on compare $f(x)$ à ${{a}}x-{{b}}$."),
 ('{{a}}\\mathrm{e}^{-x}\\cos x',PI,{'a':'2..9'},{'a':3},"$\\cos x$ n'a pas de limite, mais il reste compris entre $-1$ et $1$ : on encadre $f(x)$."),
 ('x^2-{{a}}\\cos x',MI,{'a':'2..9'},{'a':3},"$\\cos x$ n'a pas de limite, mais il reste compris entre $-1$ et $1$ : on compare $f(x)$ à $x^2-{{a}}$.")],{0:"Un cosinus ou un sinus n'a pas de limite en l'infini : les opérations ne s'appliquent pas.",1:"Factoriser ne suffit pas : le cosinus ou le sinus n'a pas de limite.",2:"Aucune puissance de $x$ ne s'oppose ici à une exponentielle."}))

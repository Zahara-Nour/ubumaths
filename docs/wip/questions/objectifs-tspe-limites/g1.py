from lib import *
D='tspe-objectifs-limites-lire'
def courbe(expr,desc,x='-8 ; 8',y='-7 ; 7'): return '```courbe\nx: %s\ny: %s\ngrille: 1 ; 1\nf(x) = %s   bleu\ntaille: moyenne\ndescription: %s\n```'%(x,y,expr,desc)
AD="On admet qu'en dehors de la fenêtre, la courbe garde l'allure qu'elle a sur ses bords."
def o1a(expr,desc):
    fini=lambda c:'{{if:%s>0|{{L}}|{{if:k>0|+\\infty|-\\infty}}}}'%c
    return V("Voici la courbe d'une fonction $f$ définie sur $\\mathbb{R}$. "+AD+"\n\n"+courbe(expr,desc)+"\n\n"+lim('-\\infty')+"\n\n"+lim('+\\infty'),
     {'L':'1..4;±','k':'1|-1','s':'1|-1'},
     [B(fini('s'),(fini('-s'),'Côtés échangés',"C'est la limite en $+\\infty$ : ici, regarde le bord gauche."),('0','Axe des abscisses',"Regarde de quelle droite horizontale la courbe se rapproche.")),
      B(fini('-s'),(fini('s'),'Côtés échangés',"C'est la limite en $-\\infty$ : ici, regarde le bord droit."),('{{if:k>0|-\\infty|+\\infty}}','Signe',"Regarde si la courbe monte ou descend quand on va vers la droite."))],
     ["{{if:s>0|À gauche|À droite}}, la courbe se rapproche de la droite d'équation $y={{L}}$ : la limite est ${{L}}$.",
      "{{if:s>0|À droite|À gauche}}, elle {{if:k>0|monte|descend}} sans s'arrêter : la limite est ${{if:k>0|+\\infty|-\\infty}}$."],
     "Pour $-\\infty$, suis la courbe vers la gauche ; pour $+\\infty$, suis-la vers la droite.",{'L':2,'k':1,'s':1})
M(D,'O1a-limites-en-l-infini-sur-la-courbe',"Lire les limites sur une courbe : cas 1","Limites en −∞ et en +∞.",'','TSPE-397',1,60,[
 o1a('{{L}}+({{k}})*exp(({{s}})*x/2)',"Courbe proche d'une droite horizontale d'un côté, qui sort de la fenêtre de l'autre."),
 o1a('{{L}}+({{k}})*(sqrt(x^2+4)+({{s}})*x)/2',"Courbe proche d'une droite horizontale d'un côté, qui s'en éloigne de l'autre.")])
cote=lambda a,c:"{{if:0>1||}}"
def deux(a='{{a}}',f='f(x)'): return "À gauche de $%s$ (pour $x<%s$) : $\\displaystyle\\lim_{x\\to %s}%s=?$\n\nÀ droite de $%s$ (pour $x>%s$) : $\\displaystyle\\lim_{x\\to %s}%s=?$"%(a,a,a,f,a,a,a,f)
def o1b(expr,g,d,desc,phr):
    e=lambda s:[('{{if:%s>0|-\\infty|+\\infty}}'%s,'Signe',"Regarde si la courbe monte ou descend quand $x$ se rapproche de ${{a}}$ de ce côté."),('{{b}}',"Limite en l'infini","C'est la limite quand $x$ tend vers l'infini."),('{{a}}','Valeur de x',"${{a}}$ est le nombre dont $x$ se rapproche, pas la limite.")]
    return V("Voici la courbe d'une fonction $f$ définie "+Rs('a')+".\n\n"+courbe(expr,desc)+"\n\n"+deux(),
     {'a':'1..3;±','b':'1..2;±','k':'1..2;±'},[B(inf(g),*e(g)),B(inf(d),*e(d))],
     ["Quand $x$ se rapproche de ${{a}}$ par la gauche, la courbe {{if:%s>0|monte|descend}} sans s'arrêter ; par la droite, elle {{if:%s>0|monte|descend}} sans s'arrêter."%(g,d),phr],
     "Suis la courbe avec le doigt en te rapprochant de ${{a}}$, d'abord par la gauche, puis par la droite.",{'a':2,'b':1,'k':1},["a != b"])
M(D,'O1b-limites-en-un-nombre-sur-la-courbe',"Lire les limites sur une courbe : cas 2","Limites à gauche et à droite d'un nombre.",' > limite en un point','TSPE-573',1,60,[
 o1b('{{b}}+({{k}})/(x-({{a}}))','-k','k',"Courbe en deux branches, de part et d'autre d'une droite verticale.","La limite est ${{if:k>0|-\\infty|+\\infty}}$ à gauche et ${{if:k>0|+\\infty|-\\infty}}$ à droite."),
 o1b('{{b}}+({{k}})/(x-({{a}}))^2','k','k',"Courbe en deux branches, de part et d'autre d'une droite verticale, allant dans le même sens.","La limite est ${{if:k>0|+\\infty|-\\infty}}$ des deux côtés.")])
# O2
TV="Voici le tableau de variations d'une fonction $f$ définie %s."
bh=lambda c:"{{if:%s>0|bottom|top}}"%c
th=lambda c:"{{if:%s>0|top|bottom}}"%c
i_=lambda c:"{{if:%s>0|+inf|-inf}}"%c
ext="C'est la valeur prise en ${{c}}$, pas une limite."
g="{{if:s>0|{{b}}|{{if:w>0|-\\infty|+\\infty}}}}"; dr="{{if:s>0|{{if:w>0|-\\infty|+\\infty}}|{{b}}}}"
M(D,'O2a-limites-dans-un-tableau',"Lire les limites dans un tableau de variations : cas 1","Fonction définie sur ℝ.",'','TSPE-397',1,60,[
 V(TV%'sur $\\mathbb{R}$'+"\n\n```variation\nvariable: x\ndomain: -inf, {{c}}, +inf\n\nvariation: f(x)\n  -inf: {{if:s>0|{{b}}|{{if:w>0|-inf|+inf}}}}, "+bh('w')+"\n  {{c}}: {{y}}, "+th('w')+"\n  +inf: {{if:s>0|{{if:w>0|-inf|+inf}}|{{b}}}}, "+bh('w')+"\n```\n\n"+lim('-\\infty')+"\n\n"+lim('+\\infty'),
  {'s':'1|-1','w':'1|-1','b':'1..5;±','c':'1..4;±','h':'2..5','y':'eval:b+w*h'},
  [B(g,('{{y}}','Extremum',ext),(dr,'Côtés échangés',"C'est la limite en $+\\infty$.")),B(dr,('{{y}}','Extremum',ext),(g,'Côtés échangés',"C'est la limite en $-\\infty$."))],
  ["Les limites en $-\\infty$ et en $+\\infty$ se lisent aux deux extrémités de la ligne des variations.","La valeur ${{y}}$ est {{if:w>0|le maximum|le minimum}} de $f$, atteint en ${{c}}$."],
  "Repère $-\\infty$ et $+\\infty$ sur la ligne de $x$, puis descends sur la ligne de $f(x)$.",{'s':1,'w':1,'b':3,'c':2,'h':4}),
 V(TV%'sur $\\mathbb{R}$'+"\n\n```variation\nvariable: x\ndomain: -inf, {{c}}, {{d}}, +inf\n\nvariation: f(x)\n  -inf: "+i_('-w')+", "+bh('w')+"\n  {{c}}: {{y}}, "+th('w')+"\n  {{d}}: {{z}}, "+bh('w')+"\n  +inf: {{b}}, "+th('w')+"\n```\n\n"+lim('-\\infty')+"\n\n"+lim('+\\infty'),
  {'w':'1|-1','b':'1..5;±','c':'-4..-1','d':'1..4','h':'2..4','m':'1..3','z':'eval:b-w*h','y':'eval:b+w*m'},
  [B(inf('-w'),('{{y}}','Extremum',ext),('{{b}}','Côtés échangés',"C'est la limite en $+\\infty$.")),B('{{b}}',('{{z}}','Extremum',"C'est la valeur prise en ${{d}}$, pas une limite."),(inf('w'),'Flèche qui continue',"Regarde la valeur écrite au bout de la flèche."))],
  ["Les limites en $-\\infty$ et en $+\\infty$ se lisent aux deux extrémités de la ligne des variations.","Les valeurs ${{y}}$ et ${{z}}$ sont prises en ${{c}}$ et en ${{d}}$ : ce ne sont pas des limites en l'infini."],
  "Repère $-\\infty$ et $+\\infty$ sur la ligne de $x$, puis descends sur la ligne de $f(x)$.",{'w':1,'b':3,'c':-2,'d':1,'h':4,'m':2})])
def o2b(gs,ds,p1,p2,q1,q2,vs,draw,conds):
    er=lambda o,x:[(inf('-(%s)'%x),'Signe',"Lis la valeur écrite de ce côté de la double barre."),('{{a}}','Valeur de x',"${{a}}$ est le nombre dont $x$ se rapproche, pas la limite.")]
    return V(TV%Rs('a')+"\n\n```variation\nvariable: x\ndomain: -inf, {{a}}, +inf\n\nvariation: f(x)\n  -inf: {{b}}, "+p1+"\n  {{a}}: ||, "+i_(gs)+", "+p2+", "+i_(ds)+", "+q1+"\n  +inf: {{c}}, "+q2+"\n```\n\n"+lim('-\\infty')+"\n\n"+deux()+"\n\n"+lim('+\\infty'),
     vs,[B('{{b}}',('{{c}}','Côtés échangés',"C'est la limite en $+\\infty$.")),B(inf(gs),*er(0,gs)),B(inf(ds),*er(1,ds)),B('{{c}}',('{{b}}','Côtés échangés',"C'est la limite en $-\\infty$."))],
     ["Les limites en $-\\infty$ et en $+\\infty$ se lisent aux extrémités : ${{b}}$ et ${{c}}$.","La limite à gauche de ${{a}}$ se lit à gauche de la double barre, la limite à droite se lit à droite."],
     "La double barre marque la valeur interdite : chaque côté a sa limite.",draw,conds)
vs={'w':'1|-1','a':'1..5;±','b':'1..6;±','c':'1..6;±'}
M(D,'O2b-limites-dans-un-tableau-valeur-interdite',"Lire les limites dans un tableau de variations : cas 2","Avec une valeur interdite.",' > limite en un point','TSPE-573',1,75,[
 o2b('-w','w',th('w'),bh('w'),th('w'),bh('w'),vs,{'w':1,'a':2,'b':3,'c':-1},['b != c','a != b','a != c']),
 o2b('w','w',bh('w'),th('w'),th('w'),bh('w'),vs,{'w':1,'a':2,'b':3,'c':-1},['b != c','a != b','a != c'])])
# O3
Q="On en déduit que la courbe de $f$ a pour asymptote la droite d'équation $?$."
eq=lambda v,a,*e:B('%s=%s'%(v,a),*e,answerKind='equation')
H1="La limite est-elle prise en un nombre ou en l'infini ? L'asymptote est-elle horizontale ou verticale ?"
exh=('x={{b}}','Axes échangés',"C'est $f(x)$, donc $y$, qui se rapproche de ${{b}}$.")
exv=('y={{a}}','Axes échangés',"C'est $x$ qui se rapproche de ${{a}}$.")
M(D,'O3a-equation-asymptote-limite-finie',"Trouver l'équation d'une asymptote : cas 1","Limite finie en l'infini.",' > asymptotes','TSPE-404',1,45,[
 V("Une fonction $f$ définie sur $\\mathbb{R}$ vérifie $\\displaystyle\\lim_{x\\to {{s}}\\infty}f(x)={{b}}$.\n\n"+Q,{'s':'+|-','b':'1..9;±'},[eq('y','{{b}}',exh)],["Quand $x$ tend vers ${{s}}\\infty$, $f(x)$ se rapproche de ${{b}}$ : la courbe se rapproche de la droite horizontale d'équation $y={{b}}$."],H1,{'s':'+','b':3}),
 V("Une fonction $f$ définie sur $\\mathbb{R}$ vérifie $\\displaystyle\\lim_{x\\to {{if:s>0|+|-}}\\infty}f(x)={{b}}$ et $\\displaystyle\\lim_{x\\to {{if:s>0|-|+}}\\infty}f(x)={{t}}\\infty$.\n\n"+Q,{'s':'1|-1','t':'+|-','b':'1..9;±'},[eq('y','{{b}}',exh)],["Seule la limite finie donne une asymptote : c'est la droite horizontale d'équation $y={{b}}$."],H1,{'s':1,'t':'-','b':-4})])
M(D,'O3b-equation-asymptote-limite-infinie',"Trouver l'équation d'une asymptote : cas 2","Limite infinie en un nombre.",' > asymptotes','TSPE-404',1,45,[
 V("Une fonction $f$ définie sur $\\left]{{a}}\\,;+\\infty\\right[$ vérifie $\\displaystyle\\lim_{x\\to {{a}}}f(x)={{s}}\\infty$.\n\n"+Q,{'s':'+|-','a':'1..9;±'},[eq('x','{{a}}',exv)],["Quand $x$ se rapproche de ${{a}}$, $f(x)$ tend vers l'infini : la courbe se rapproche de la droite verticale d'équation $x={{a}}$."],H1,{'s':'+','a':3}),
 V("Une fonction $f$ définie sur $\\left]-\\infty\\,;{{a}}\\right[$ vérifie $\\displaystyle\\lim_{x\\to-\\infty}f(x)={{t}}\\infty$ et $\\displaystyle\\lim_{x\\to {{a}}}f(x)={{s}}\\infty$.\n\n"+Q,{'s':'+|-','t':'+|-','a':'1..9;±'},[eq('x','{{a}}',exv)],["La limite infinie en ${{a}}$ donne une asymptote verticale, d'équation $x={{a}}$.","La limite infinie en $-\\infty$ ne donne pas d'asymptote parallèle à un axe."],H1,{'s':'+','t':'-','a':-2})])
C3=choix(["une asymptote horizontale","une asymptote verticale","aucune asymptote parallèle à un axe"],fixe=True)
MS={'0':"Une asymptote horizontale correspond à une limite finie en l'infini.",'1':"Une asymptote verticale correspond à une limite infinie en un nombre.",'2':"Regarde si la limite est finie ou infinie, et où elle est prise."}
LB=['Horizontale','Verticale','Aucune']
def o3c(l,vs,j,st,dr): return V("On sait que $"+l+"$. La courbe de $f$ a donc :\n\n"+C3,vs,[B(j,*[(k,LB[int(k)],MS[k]) for k in '012' if k!=j])],st,H1,dr)
M(D,'O3c-une-limite-une-asymptote',"Trouver l'équation d'une asymptote : cas 3","Dire quelle asymptote donne une limite, ou aucune.",' > asymptotes','TSPE-404',1,45,[
 o3c('\\displaystyle\\lim_{x\\to {{s}}\\infty}f(x)={{b}}',{'s':'+|-','b':'1..9;±'},'0',["La limite est finie, en l'infini : la droite d'équation $y={{b}}$ est une asymptote horizontale."],{'s':'+','b':3}),
 o3c('\\displaystyle\\lim_{x\\to {{a}}}f(x)={{s}}\\infty',{'s':'+|-','a':'1..9;±'},'1',["La limite est infinie, en un nombre : la droite d'équation $x={{a}}$ est une asymptote verticale."],{'s':'+','a':3}),
 o3c('\\displaystyle\\lim_{x\\to {{s}}\\infty}f(x)={{t}}\\infty',{'s':'+|-','t':'+|-'},'2',["La limite est infinie, en l'infini : elle ne donne pas d'asymptote parallèle à un axe."],{'s':'+','t':'-'}),
 o3c('\\displaystyle\\lim_{x\\to {{a}}}f(x)={{b}}',{'a':'1..9;±','b':'1..9;±'},'2',["La limite est finie, en un nombre : elle ne donne pas d'asymptote parallèle à un axe."],{'a':3,'b':-2})])
# O4
def petites(l,desc): return '````choix\n'+'\n'.join('- ```courbe\n  x: -6 ; 6\n  y: -6 ; 6\n  grille: 1 ; 1\n  f(x) = %s   bleu\n  taille: petite\n  description: %s\n  ```'%(e,desc) for e in l)+'\n````'
def o4a(sh,desc):
    c=lambda L,k,s:sh.replace('LL',L).replace('KK',k).replace('SS',s)
    l=lambda c:'{{if:%s>0|{{L}}|{{if:k>0|+\\infty|-\\infty}}}}'%c
    return V("Une fonction $f$ définie sur $\\mathbb{R}$ vérifie $\\displaystyle\\lim_{x\\to-\\infty}f(x)="+l('s')+"$ et $\\displaystyle\\lim_{x\\to+\\infty}f(x)="+l('-s')+"$.\n\nSa courbe peut être :\n\n"+petites([c('{{L}}','{{k}}','{{s}}'),c('{{L}}','{{k}}','{{eval:-s}}'),c('{{L}}','{{eval:-k}}','{{s}}'),c('{{eval:-L}}','{{k}}','{{s}}')],desc),
     {'L':'2..3;±','k':'1|-1','s':'1|-1'},[B('0',('1','Côtés échangés',"Les limites en $-\\infty$ et en $+\\infty$ sont échangées."),('2',"Signe de l'infini","La limite infinie de cette courbe n'a pas le bon signe."),('3','Valeur de la limite finie',"Cette courbe se rapproche de la droite d'équation $y={{eval:-L}}$."))],
     ["{{if:s>0|À gauche|À droite}}, la courbe doit se rapprocher de la droite d'équation $y={{L}}$.","{{if:s>0|À droite|À gauche}}, elle doit {{if:k>0|monter|descendre}} sans s'arrêter."],
     "Regarde d'abord le bord gauche de chaque courbe, puis le bord droit.",{'L':2,'k':1,'s':1})
DE="Courbe d'une fonction définie sur R, dans une fenêtre de −6 à 6."
M(D,'O4a-reconnaitre-la-courbe-infini',"Reconnaître une courbe à ses limites : cas 1","Limites en −∞ et en +∞ données.",'','TSPE-397',2,60,[o4a('LL+(KK)*exp((SS)*x/2)',DE),o4a('LL+(KK)*(sqrt(x^2+4)+(SS)*x)/2',DE)])
def o4b(ok,opts,gs,ds,errs,st):
    return V("Une fonction $f$ définie "+Rs('a')+" vérifie :\n\n- $\\displaystyle\\lim_{x\\to-\\infty}f(x)={{b}}$ et $\\displaystyle\\lim_{x\\to+\\infty}f(x)={{b}}$ ;\n- à gauche de ${{a}}$, $\\displaystyle\\lim_{x\\to {{a}}}f(x)="+inf(gs)+"$ ;\n- à droite de ${{a}}$, $\\displaystyle\\lim_{x\\to {{a}}}f(x)="+inf(ds)+"$.\n\nSa courbe peut être :\n\n"+petites([ok]+opts,"Courbe en deux branches, dans une fenêtre de −6 à 6."),
     {'a':'1..3;±','b':'1..3;±','k':'1|-1'},[B('0',*errs)],st,"Cherche d'abord les deux asymptotes, puis le sens de chaque branche près de $x={{a}}$.",{'a':2,'b':-1,'k':1},['a != b'])
h='{{b}}+({{k}})/(x-({{a}}))'; hm='{{b}}+({{eval:-k}})/(x-({{a}}))'; he='{{a}}+({{k}})/(x-({{b}}))'
c='{{b}}+({{k}})/(x-({{a}}))^2'; cm='{{b}}+({{eval:-k}})/(x-({{a}}))^2'; ce='{{a}}+({{k}})/(x-({{b}}))^2'
EA="Ici, les asymptotes ont pour équations $x={{b}}$ et $y={{a}}$ : ce sont les mauvaises."
AS="Les asymptotes ont pour équations $y={{b}}$ et $x={{a}}$."
M(D,'O4b-reconnaitre-la-courbe-valeur-interdite',"Reconnaître une courbe à ses limites : cas 2","Avec une limite infinie en un nombre.",' > limite en un point','TSPE-573',2,75,[
 o4b(h,[hm,he,c],'-k','k',[('1','Signes',"Près de ${{a}}$, les deux branches vont dans le mauvais sens."),('2','Asymptotes échangées',EA),('3','Même sens des deux côtés',"Près de ${{a}}$, les deux limites doivent être de signes contraires.")],[AS,"Près de ${{a}}$, la courbe {{if:k>0|descend à gauche et monte à droite|monte à gauche et descend à droite}}."]),
 o4b(c,[cm,ce,h],'k','k',[('1','Signes',"Près de ${{a}}$, les deux branches vont dans le mauvais sens."),('2','Asymptotes échangées',EA),('3','Sens contraires',"Près de ${{a}}$, les deux limites doivent être les mêmes.")],[AS,"Près de ${{a}}$, la courbe {{if:k>0|monte|descend}} des deux côtés."])])

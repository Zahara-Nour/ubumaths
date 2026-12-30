"""Écrit les 17 modèles neufs du groupe « Formules et choix de l'écriture » (objectifs 26 à 31).

Usage : python3 docs/wip/questions/objectifs-2de-calcul-algebrique/g5.py scripts/questions/2de-objectifs-calcul-algebrique-formules
"""
import sys

from commun import G, case, choix, distinctes, err, ev, groupe, qcm, var, variation

LITTERAL = 'Algèbre > Calcul littéral'
modele = groupe(sys.argv[1], LITTERAL, G)
U = {'pattern': 'u'}


def question(texte, attendu, erreurs, variables, etapes, hint, conditions=(), forme=None):
    """Énoncé avec sa case `?` ; `erreurs` : (réponse, nom, message)."""
    return variation(texte, variables, [case(attendu, [err(*e) for e in erreurs], forme)], etapes, hint, list(conditions))


# --- Objectif 26 : valeur d'une expression ---------------------------------------------------------------------------------------
T26 = 'Calculer la valeur d\'une expression : cas %d'
M26 = {'noeud': LITTERAL + ' > substitution', 'delay': 60}
E26 = 'Calcule ${{a}}x^2%s{{b}}x+{{c}}$ pour $x=%s$.\n\n$?$'
H26 = 'Remplace $x$ par sa valeur, entre parenthèses. Le carré se calcule en premier.'
ABC = [var('a', '2..5'), var('b', '2..7'), var('c', '1..9')]


def negatif(s):
    o = '+' if s == '-' else '-'
    r = 'a*n^2%sb*n+c' % o
    f1, f2 = '-a*n^2%sb*n+c' % o, 'a*n^2%sb*n+c' % s
    return question(E26 % (s, '-{{n}}'), ev(r), [(ev(f1), 'Carré d\'un nombre négatif', 'Le carré d\'un nombre négatif est positif : pense aux parenthèses.'), (ev(f2), 'Signe du produit', 'Regarde le signe du second terme : $x$ est négatif.')], ABC + [var('n', '2..5')],
                    ['On remplace : ${{a}}\\times(-{{n}})^2%s{{b}}\\times(-{{n}})+{{c}}$.' % s, '$%s%s%s+{{c}}=%s$.' % (ev('a*n^2'), o, ev('b*n'), ev(r))], H26, distinctes(r, f1, f2))


modele('O26a-nombre-negatif', T26 % 1, 'Pour un nombre négatif.', '2-496', [negatif('-'), negatif('+')], [{'a': 2, 'b': 3, 'c': 1, 'n': 3}] * 2, **M26)


def fraction(s):
    r, f1, f2 = 'a*p^2/q^2%sb*p/q+c' % s, 'a*p^2/q%sb*p/q+c' % s, 'a^2*p^2/q^2%sb*p/q+c' % s
    x = '\\dfrac{ {{p}} }{ {{q}} }'
    return question(E26 % (s, x) + ' (fraction irréductible)', ev(r), [(ev(f1), 'Dénominateur non élevé au carré', 'Le carré porte aussi sur le dénominateur.'), (ev(f2), 'Produit avant le carré', 'Le carré porte seulement sur $x$ : calcule-le avant de multiplier.')], ABC + [var('p', '1..3'), var('q', '2..5')],
                    ['Le carré : $\\left(%s\\right)^2=%s$.' % (x, ev('p^2/q^2')), '$%s%s%s+{{c}}=%s$.' % (ev('a*p^2/q^2'), s, ev('b*p/q'), ev(r))], H26, ['gcd(p,q) == 1', 'mod(a*p^2,q^2) != 0'] + distinctes(r, f1, f2), 'reducedFraction')


modele('O26b-fraction', T26 % 2, 'Pour une fraction.', '2-496', [fraction('-'), fraction('+')], [{'a': 2, 'b': 3, 'c': 1, 'p': 1, 'q': 3}] * 2, **{**M26, 'delay': 90})


def racine(s):
    fin = '%s{{b}}\\sqrt{ {{r}} }' % s
    return question(E26 % (s, '\\sqrt{ {{r}} }') + ' (forme la plus simple)', ev('a*r+c') + fin, [(ev('a*r^2+c') + fin, 'Carré d\'une racine', 'Le carré de la racine carrée d\'un nombre est ce nombre.'), (ev('a^2*r+c') + fin, 'Produit avant le carré', 'Le carré porte seulement sur $x$ : calcule-le avant de multiplier.')], ABC + [var('r', '2|3|5|6|7')],
                    ['Le carré : $\\left(\\sqrt{ {{r}} }\\right)^2={{r}}$.', '${{a}}\\times{{r}}%s+{{c}}=%s%s$.' % (fin, ev('a*r+c'), fin)], H26)


modele('O26c-racine-carree', T26 % 3, 'Pour une racine carrée.', '2-496', [racine('-'), racine('+')], [{'a': 2, 'b': 3, 'c': 1, 'r': 3}] * 2, **M26)

# --- Objectif 27 : grandeur avec une formule --------------------------------------------------------------------------------------------
T27 = 'Calculer une grandeur avec une formule : cas %d'
M27 = {'noeud': LITTERAL + ' > substitution', 'delay': 75}
modele('O27a-carre-et-coefficient', T27 % 1, 'Un carré et un coefficient.', '2-496',
       [question('Un objet tombe sans vitesse de départ. Au bout de $t$ secondes, il est tombé d\'environ $h=5t^2$ mètres.\n\nCalcule $h$, en mètres, pour $t={{t;d}}$.\n\n$h=?$', ev('5*t^2', 'd'), [(ev('25*t^2', 'd'), 'Produit avant le carré', 'Le carré porte seulement sur $t$ : calcule-le avant de multiplier.'), (ev('10*t', 'd'), 'Double au lieu du carré', 'Un carré n\'est pas un double : multiplie le nombre par lui-même.')], [var('t', '3|4|5|6|7|1.2|1.5|2.5')], ['Le carré : $t^2=%s$.' % ev('t^2', 'd'), '$h=5\\times%s=%s$.' % (ev('t^2', 'd'), ev('5*t^2', 'd'))], 'Quelle opération faut-il faire en premier ?'),
        question('L\'aire totale des faces d\'un cube d\'arête $c$ est $A=6c^2$.\n\nCalcule $A$, en $\\unit{cm^2}$, pour $c={{c;d}}$ (en cm).\n\n$A=?$', ev('6*c^2', 'd'), [(ev('36*c^2', 'd'), 'Produit avant le carré', 'Le carré porte seulement sur $c$ : calcule-le avant de multiplier.'), (ev('12*c', 'd'), 'Double au lieu du carré', 'Un carré n\'est pas un double : multiplie le nombre par lui-même.')], [var('c', '3|4|5|6|7|8|1.5|2.5')], ['Le carré : $c^2=%s$.' % ev('c^2', 'd'), '$A=6\\times%s=%s$.' % (ev('c^2', 'd'), ev('6*c^2', 'd'))], 'Quelle opération faut-il faire en premier ?')],
       [{'t': 3}, {'c': 5}], **M27)
modele('O27b-quotient', T27 % 2, 'Un quotient.', '2-496',
       [question('Un cycliste fait l\'aller à la vitesse $a$ et le retour, par la même route, à la vitesse $b$. Sa vitesse moyenne sur tout le trajet est $v=\\dfrac{2ab}{a+b}$.\n\nCalcule $v$, en km/h, pour $a={{a}}$ et $b={{b}}$ (en km/h).\n\n$v=?$', ev('2*k*m'), [(ev('(a+b)/2'), 'Moyenne des deux vitesses', 'Utilise la formule de l\'énoncé : ce n\'est pas la moyenne des deux vitesses.'), (ev('3*b'), 'Dénominateur coupé en deux', 'La barre de fraction porte sur toute la somme : calcule d\'abord le dénominateur.')], [var('k', '5|6|7'), var('m', '2'), var('a', 'eval:k*(m+1)'), var('b', 'eval:k*m*(m+1)')], ['Numérateur : $2\\times{{a}}\\times{{b}}=%s$ ; dénominateur : ${{a}}+{{b}}=%s$.' % (ev('2*a*b'), ev('a+b')), '$v=\\dfrac{ %s }{ %s }=%s$.' % (ev('2*a*b'), ev('a+b'), ev('2*k*m'))], 'Calcule le numérateur, puis le dénominateur, chacun de son côté.'),
        question('Dans un concours, l\'épreuve pratique compte double. Le résultat est $M=\\dfrac{E+2P}{3}$, où $E$ est la note d\'écrit et $P$ la note de pratique.\n\nCalcule $M$ pour $E={{x}}$ et $P={{p}}$.\n\n$M=?$', ev('(x+2*p)/3'), [(ev('(3*x+2*p)/3'), 'Seul le second terme divisé', 'La barre de fraction porte sur toute la somme : calcule d\'abord le numérateur.'), (ev('(x+p)/2'), 'Moyenne simple', 'La pratique compte double : utilise la formule de l\'énoncé.')], [var('x', '6..19'), var('p', '6..19')], ['Numérateur : ${{x}}+2\\times{{p}}=%s$.' % ev('x+2*p'), '$M=\\dfrac{ %s }{3}=%s$.' % (ev('x+2*p'), ev('(x+2*p)/3'))], 'Calcule d\'abord le numérateur en entier.', ['mod(x+2*p,3) == 0', 'x != p'])],
       [{'k': 5, 'm': 2}, {'x': 9, 'p': 12}], **M27)
modele('O27c-unite-a-convertir', T27 % 3, 'Une unité à convertir avant.', '2-496',
       [question('L\'énergie consommée par un appareil est $W=Pt$ : $W$ est en kilowattheures (kWh), $P$ en kilowatts (kW) et $t$ en heures.\n\nUn appareil de ${{p}}$ watts fonctionne ${{t}}$ heures. Calcule l\'énergie consommée, en kWh.\n\n$W=?$', ev('p*t/1000', 'd'), [(ev('p*t'), 'Unité non convertie', 'La puissance est donnée en watts : convertis-la en kilowatts avant d\'utiliser la formule.'), (ev('p*t/100', 'd'), 'Mauvaise conversion', 'Un kilowatt vaut mille watts.')], [var('p', '200|300|400|600|800|1200|1500'), var('t', '2..6')], ['${{p}}$ W $=%s$ kW.' % ev('p/1000', 'd'), '$W=%s\\times{{t}}=%s$.' % (ev('p/1000', 'd'), ev('p*t/1000', 'd'))], 'Compare les unités de l\'énoncé avec celles de la formule.'),
        question('Le débit d\'un robinet est $D=\\dfrac{V}{t}$ : $D$ est en litres par minute, $V$ en litres et $t$ en minutes.\n\nLe robinet remplit un seau de ${{v}}$ litres en ${{s}}$ secondes. Calcule son débit, en litres par minute.\n\n$D=?$', ev('60*v/s'), [(ev('v/s'), 'Unité non convertie', 'La durée est donnée en secondes : convertis-la en minutes avant d\'utiliser la formule.'), (ev('s/(60*v)'), 'Quotient inversé', 'On divise le volume par la durée, pas la durée par le volume.')], [var('v', '3..12'), var('s', '20|30|40|90')], ['${{s}}$ s $=%s$ min.' % ev('s/60'), '$D={{v}}\\div%s=%s$.' % (ev('s/60'), ev('60*v/s'))], 'Compare les unités de l\'énoncé avec celles de la formule.', ['mod(60*v,s) == 0', '60*v != s'])],
       [{'p': 800, 't': 3}, {'v': 6, 's': 40}], **M27)

# --- Objectif 28 : isoler une grandeur ---------------------------------------------------------------------------------------------------------
T28 = 'Exprimer une grandeur en fonction des autres : cas %d'
M28 = {'noeud': LITTERAL + ' > isoler une variable', 'delay': 60}


def isoler(formule, lettre, autres, attendu, erreurs, etapes, hint, detail='', consigne=''):
    return question('On donne la formule $%s$%s. Exprime $%s$ en fonction de %s%s.\n\n$%s=?$' % (formule, detail, lettre, autres, consigne, lettre), attendu, erreurs, [], etapes, hint, (), U)


NULS = ' (toutes les grandeurs sont non nulles)'
HP = 'Par quoi la grandeur cherchée est-elle multipliée ?'
modele('O28a-produit', T28 % 1, 'Dans un produit.', '2-273',
       [isoler('V=abh', 'h', '$V$, $a$ et $b$', '\\frac{V}{ab}', [('V-ab', 'Soustraction', 'La grandeur est multipliée : on défait un produit par une division.'), ('\\frac{ab}{V}', 'Quotient renversé', 'On divise les deux membres par ce qui multiplie la grandeur cherchée.')], ['$h$ est multiplié par $ab$ : on divise les deux membres par $ab$.', '$h=\\dfrac{V}{ab}$.'], HP, NULS),
        isoler('L=2\\pi r', 'r', '$L$', '\\frac{L}{2\\pi}', [('L-2\\pi', 'Soustraction', 'La grandeur est multipliée : on défait un produit par une division.'), ('\\frac{L\\pi}{2}', 'Un facteur mal placé', 'Il faut diviser par les deux facteurs, pas seulement par le premier.')], ['$r$ est multiplié par $2\\pi$ : on divise les deux membres par $2\\pi$.', '$r=\\dfrac{L}{2\\pi}$.'], HP)], [{}, {}], **M28)
HD = 'Multiplie d\'abord les deux membres par la grandeur qui est au dénominateur.'
modele('O28b-lettre-au-denominateur', T28 % 2, 'Au dénominateur.', '2-273',
       [isoler(f, l, au, r, [(p, 'Produit', 'Après avoir multiplié les deux membres, il reste une division à faire.'), (q, 'Quotient renversé', 'Vérifie avec des nombres simples : le quotient est renversé.')], ['On multiplie les deux membres par $%s$ : $%s$.' % (l, m), 'On divise les deux membres par $%s$ : $%s=%s$.' % (d, l, r.replace('frac', 'dfrac'))], HD, NULS)
        for f, l, au, r, p, q, m, d in [('v=\\dfrac{d}{t}', 't', '$d$ et $v$', '\\frac{d}{v}', 'dv', '\\frac{v}{d}', 'vt=d', 'v'), ('p=\\dfrac{F}{S}', 'S', '$F$ et $p$', '\\frac{F}{p}', 'pF', '\\frac{p}{F}', 'pS=F', 'p')]], [{}, {}], **M28)
HS = 'Défais les opérations une par une, en commençant par la dernière faite.'
modele('O28c-somme-et-produit', T28 % 3, 'Dans une somme multipliée ou divisée.', '2-273',
       [isoler('P=2(a+b)', 'b', '$P$ et $a$', '\\frac{P}{2}-a', [('P-2a', 'Division oubliée', 'Il reste à diviser par deux.'), ('\\frac{P-a}{2}', 'Mauvais ordre', 'Divise d\'abord les deux membres par deux, puis soustrais.')], ['On divise les deux membres par $2$ : $\\dfrac{P}{2}=a+b$.', 'On soustrait $a$ : $b=\\dfrac{P}{2}-a$.'], HS),
        isoler('m=\\dfrac{a+b}{2}', 'b', '$m$ et $a$', '2m-a', [('2m+a', 'Erreur de signe', 'Pour défaire une addition, on soustrait.'), ('2(m-a)', 'Mauvais ordre', 'Multiplie d\'abord les deux membres par deux, puis soustrais.')], ['On multiplie les deux membres par $2$ : $2m=a+b$.', 'On soustrait $a$ : $b=2m-a$.'], HS)], [{}, {}], **M28)
HC = 'Isole d\'abord le carré. Ensuite, quel nombre positif a ce carré ?'
UNE = ', avec une seule racine carrée'
DEUX = ('Deux racines', 'C\'est égal, mais on demande une seule racine carrée : elle porte sur tout le quotient.')
RO = ('Racine oubliée', 'Tu as trouvé le carré de la grandeur : il reste à prendre la racine carrée.')
modele('O28d-carre', T28 % 4, 'Dans un carré.', '2-273',
       [isoler('S=\\pi r^2', 'r', '$S$', '\\sqrt{\\frac{S}{\\pi}}', [('\\frac{S}{\\pi}', *RO), ('\\frac{\\sqrt{S}}{\\sqrt{\\pi}}', *DEUX), ('\\frac{\\sqrt{S}}{\\pi}', 'Racine du numérateur seul', 'La racine carrée porte sur tout le quotient.')], ['On divise par $\\pi$ : $r^2=\\dfrac{S}{\\pi}$.', '$r$ est positif : $r=\\sqrt{\\dfrac{S}{\\pi}}$.'], HC, ', où $r$ est positif', UNE),
        isoler('A=6c^2', 'c', '$A$', '\\sqrt{\\frac{A}{6}}', [('\\frac{A}{6}', *RO), ('\\frac{\\sqrt{A}}{\\sqrt{6}}', *DEUX), ('\\frac{\\sqrt{A}}{6}', 'Racine du numérateur seul', 'La racine carrée porte sur tout le quotient.')], ['On divise par $6$ : $c^2=\\dfrac{A}{6}$.', '$c$ est positif : $c=\\sqrt{\\dfrac{A}{6}}$.'], HC, ', où $c$ est positif', UNE)], [{}, {}], **M28)

# --- Objectif 29 : y en fonction de x ----------------------------------------------------------------------------------------------------------------
T29 = 'Exprimer $y$ en fonction de $x$ : cas %d'
H29 = 'Garde seulement le terme en $y$ d\'un côté, puis divise tout le reste par son coefficient.'
V29 = [var('a', '1..9'), var('b', '2..7'), var('k', '1..6'), var('c', 'eval:b*k')]
C29 = ['gcd(a,b) == 1', 'k != 1', 'a != b']


def ligne(s):
    r = ev('-a/b') + 'x+{{k}}' if s == '+' else ev('a/b') + 'x-{{k}}'
    if s == '+':
        faux = [(ev('a/b') + 'x+{{k}}', 'Erreur de signe', 'Le terme en $x$ change de membre : son signe change.'), (ev('-a/b') + 'x+{{c}}', 'Un seul terme divisé', 'Il faut diviser tout le membre, pas seulement le terme en $x$.')]
    else:
        faux = [(ev('-a/b') + 'x+{{k}}', 'Coefficient négatif', 'Le coefficient de $y$ est négatif : diviser par lui change tous les signes.'), (ev('a/b') + 'x-{{c}}', 'Un seul terme divisé', 'Il faut diviser tout le membre, pas seulement le terme en $x$.')]
    ax = '{{if:a==1||{{a}}}}x'
    return question('Deux nombres $x$ et $y$ vérifient $%s%s{{b}}y={{c}}$. Exprime $y$ en fonction de $x$.\n\n$y=?$' % (ax, s), r, faux, V29,
                    ['On isole le terme en $y$ : $%s{{b}}y=-%s+{{c}}$.' % ('' if s == '+' else '-', ax), 'On divise tout par $%s{{b}}$ : $y=%s$.' % ('' if s == '+' else '-', r)], H29, C29, U)


for lettre29, n29, s29, d29 in (('a-coefficient-positif', 1, '+', 'Coefficient de y positif.'), ('b-coefficient-negatif', 2, '-', 'Coefficient de y négatif.')):
    modele('O29' + lettre29, 'Exprimer y en fonction de x : cas %d' % n29, d29, '2-274', [ligne(s29)], [{'a': 2, 'b': 3, 'k': 2}], noeud=LITTERAL + ' > isoler une variable', delay=75)

# --- Objectif 30 : écriture la plus pratique ----------------------------------------------------------------------------------------------------------------
T30 = 'Choisir l\'écriture la plus pratique : cas %d'
FACTO, DEVE = '{{a}}(x{{eval:-p;+}})(x{{eval:-q;+}})', '{{a}}x^2{{eval:-a*(p+q);+}}x{{eval:a*p*q;+}}'
V30 = [var('a', '2..4'), var('p', '1..6;±'), var('q', '1..6;±')]
C30 = ['p < q', 'p != -q']


def pratique(but, juste, message, demande, attendu, erreurs, etapes, hint, conditions=(), **options):
    texte = 'Pour tout réel $x$, $f(x)=%s$ (forme factorisée) et $f(x)=%s$ (forme développée).\n\nQuelle forme est la plus pratique pour %s ?\n\n%s\n\n%s' % (FACTO, DEVE, but, choix(['la forme factorisée', 'la forme développée'], melanger=False), demande)
    return variation(texte, V30, [case(str(juste), [err(str(1 - juste), 'Mauvaise forme', message)]), case(attendu, [err(*e) for e in erreurs], **options)], etapes, hint, C30 + list(conditions))


def ens(*v):
    return '\\{ ' + ' ; '.join(v) + ' \\}'


J30 = [{'a': 2, 'p': 1, 'q': 3}]
modele('O30a-image-de-zero', T30 % 1, 'Calculer f(0).', '2-275',
       [pratique('calculer $f(0)$', 1, 'Pour $x=0$, une des deux formes donne le résultat sans calcul.', '$f(0)=?$', ev('a*p*q'), [(ev('p*q'), 'Coefficient oublié', 'N\'oublie pas le nombre placé devant les parenthèses.'), (ev('-a*(p+q)'), 'Coefficient de x', 'Ce nombre multiplie $x$, qui vaut zéro.')], ['Dans la forme développée, les termes en $x^2$ et en $x$ sont nuls pour $x=0$.', '$f(0)=%s$.' % ev('a*p*q')], 'Remplace $x$ par $0$ dans chaque forme : laquelle est immédiate ?', ['p*q != -a*(p+q)', 'a*p*q != -a*(p+q)'])], J30, delay=60)
modele('O30b-valeur-nulle', T30 % 2, 'Résoudre f(x) = 0.', '2-275',
       [pratique('résoudre $f(x)=0$', 0, 'Pour résoudre une équation dont le second membre est zéro, on veut un produit.', 'L\'ensemble des solutions de $f(x)=0$ est $S=?$.', ens('{{p}}', '{{q}}'), [(ens(ev('-q'), ev('-p')), 'Solutions opposées', 'Remplace $x$ par ta solution dans la forme factorisée : un facteur doit être nul.'), (ens('{{p}}'), 'Une seule solution', 'Un produit est nul si l\'un ou l\'autre des facteurs est nul : il y a deux solutions.')], ['Un produit est nul si l\'un des facteurs est nul : $x%s=0$ ou $x%s=0$.' % (ev('-p', '+'), ev('-q', '+')), '$S=\\{ {{p}}\\,;{{q}} \\}$.'], 'Quand un produit est-il nul ?', answerKind='intervalles')], J30, delay=75)
modele('O30c-terme-constant', T30 % 3, 'Résoudre f(x) = c, où c est le terme constant.', '2-275',
       [pratique('résoudre $f(x)=%s$' % ev('a*p*q'), 1, 'Regarde le second membre : il apparaît dans l\'une des deux formes.', 'L\'ensemble des solutions de $f(x)=%s$ est $S=?$.' % ev('a*p*q'), '\\{ 0 ; %s \\}' % ev('p+q'), [(ens('{{p}}', '{{q}}'), 'Solutions de f(x) = 0', 'Ces nombres annulent $f(x)$ : ici le second membre n\'est pas zéro.'), (ens(ev('p+q')), 'Division par x', 'Tu as divisé par $x$ : la solution $0$ est perdue. Factorise plutôt.')], ['Avec la forme développée, le terme constant disparaît des deux côtés : ${{a}}x^2%sx=0$.' % ev('-a*(p+q)', '+'), 'On factorise : ${{a}}x(x%s)=0$, donc $x=0$ ou $x=%s$.' % (ev('-(p+q)', '+'), ev('p+q'))], 'Le second membre est-il visible dans l\'une des deux formes ?', answerKind='intervalles')], J30, delay=90)

# --- Objectif 31 : deux programmes de calcul --------------------------------------------------------------------------------------------------------------------
T31 = 'Comparer deux programmes de calcul : cas %d'


def programmes(a, b):
    return '\n\n'.join('**Programme %s**\n\n%s' % (n, '\n'.join('- %s.' % e for e in ['Choisir un nombre'] + p)) for n, p in (('A', a), ('B', b)))


def comparer(ajoute, juste, conclusion):
    b = ev('a*c') + 'x+' + ev(ajoute)
    return variation(programmes(['Le multiplier par ${{a}}$', 'Ajouter ${{b}}$', 'Multiplier le résultat par ${{c}}$'], ['Le multiplier par $%s$' % ev('a*c'), 'Ajouter $%s$' % ev(ajoute)])
                     + '\n\nLe nombre choisi est $x$. Écris le résultat de chaque programme sous forme développée.\n\nProgramme A : $?$\n\nProgramme B : $?$\n\nLes deux programmes donnent-ils toujours le même résultat ?\n\n' + choix(['Oui', 'Non'], melanger=False),
                     [var('a', '2..5'), var('b', '2..9'), var('c', '2..5')],
                     [case(ev('a*c') + 'x+' + ev('b*c'), [err(ev('a*c') + 'x+{{b}}', 'Parenthèses oubliées', 'La dernière multiplication porte sur tout le résultat précédent.')]), case(b, [err(ev('a*c+' + ajoute) + 'x', 'Termes regroupés à tort', 'On ne peut pas ajouter un nombre seul et un terme en $x$.')]), case(str(juste), [err(str(1 - juste), 'Mauvaise conclusion', 'Compare les deux expressions développées.')])],
                     ['Programme A : ${{c}}({{a}}x+{{b}})=%sx+%s$. Programme B : $%s$.' % (ev('a*c'), ev('b*c'), b), conclusion], 'Écris le résultat de chaque programme avec $x$, puis développe.')


modele('O31a-deux-expressions', T31 % 1, 'Conclure avec les deux expressions.', '2-262',
       [comparer('b*c', 0, 'Les deux expressions sont les mêmes : les résultats sont toujours égaux.'), comparer('b', 1, 'Les deux expressions sont différentes : les résultats ne sont pas égaux.')], [{'a': 2, 'b': 3, 'c': 4}] * 2, delay=150)
A31 = ['Ajouter ${{p}}$', 'Élever le résultat au carré', 'Soustraire $%s$' % ev('p^2')]
XA = 'x^2+%sx' % ev('2*p')
ESSAI = '\n\nAvec le nombre ${{t}}$, les deux programmes donnent $%s$. Donnent-ils toujours le même résultat ?' % ev('t^2+2*p*t')
UN_ESSAI = ('Un seul essai', 'Un essai ne suffit pas à prouver que c\'est toujours vrai : écris les deux expressions.')
CARRE31 = ('Double produit oublié', 'Développe le carré de la somme : il manque le double produit.')
H31 = 'Appelle $x$ le nombre choisi et écris le résultat de chaque programme.'
V31 = [var('p', '1..5'), var('t', '1..6'), var('m', 'eval:t+2*p')]
modele('O31b-un-essai-ne-suffit-pas', T31 % 2, 'Égaux pour le nombre essayé : et pour les autres ?', '2-262',
       [qcm(programmes(A31, ['Le multiplier par ${{m}}$']) + ESSAI, ['Non : ils donnent $%s$ et ${{m}}x$' % XA, 'Oui : on vient de le vérifier avec ${{t}}$', 'Oui : ils donnent tous les deux ${{m}}x$', 'Non : ils donnent $x^2$ et ${{m}}x$'], 0,
            {1: UN_ESSAI, 2: ('Expression fausse', 'Le programme A contient un carré : développe-le.'), 3: CARRE31}, V31, ['Programme A : $(x+{{p}})^2-%s=%s$. Programme B : ${{m}}x$.' % (ev('p^2'), XA), 'Les expressions sont différentes. Par exemple, pour $x=%s$, on trouve $%s$ et $%s$.' % (ev('t+1'), ev('(t+1)^2+2*p*(t+1)'), ev('m*(t+1)'))], H31, melanger=True),
        qcm(programmes(A31, ['Lui ajouter $%s$' % ev('2*p'), 'Multiplier le résultat par le nombre choisi']) + ESSAI, ['Oui : ils donnent tous les deux $%s$' % XA, 'Oui : on vient de le vérifier avec ${{t}}$', 'Non : ils donnent $x^2$ et $%s$' % XA, 'Non : les étapes ne sont pas les mêmes'], 0,
            {1: UN_ESSAI, 2: CARRE31, 3: ('Étapes différentes', 'Des étapes différentes peuvent donner le même résultat : compare les expressions.')}, V31[:2], ['Programme A : $(x+{{p}})^2-%s=%s$.' % (ev('p^2'), XA), 'Programme B : $x(x+%s)=%s$. Les expressions sont les mêmes : les résultats sont toujours égaux.' % (ev('2*p'), XA)], H31, melanger=True)],
       [{'p': 2, 't': 3}] * 2, delay=120)

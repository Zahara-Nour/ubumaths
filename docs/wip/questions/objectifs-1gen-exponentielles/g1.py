"""Écrit les 10 modèles neufs du groupe « Calculer avec des exposants non entiers » (objectifs 1 à 4).

`1{/}n` en exposant : écrit `1/n` seul, l'appli le change en grande fraction, illisible en exposant.

Usage : python3 docs/wip/questions/objectifs-1gen-exponentielles/g1.py scripts/questions/1gen-objectifs-exponentielles-exposants
"""
import sys

from commun import AX, G, approche, case, ecarts, err, fonction, groupe, var, variation

modele = groupe(sys.argv[1], AX, G)
FORME = {'constraints': {'form': 'off'}}

# --- Objectif 1 : puissance d'exposant non entier ---------------------------------------------------------
H1 = 'Remplace $x$, puis tape le calcul en une seule fois : la puissance se calcule avant la multiplication.'


def image(bases):
    return variation(fonction('{{k}}\\times{{a}}^x') + '\n\n$f({{x}})\\approx ?$ (arrondi au centième).',
                     [var('k', '3..9'), var('a', bases), var('x', '0.5|1.5|2.5|3.5')],
                     [approche('k*a^x', [('(k*a)^x', 'Produit avant la puissance', 'L\'exposant ne porte que sur le nombre juste avant lui : calcule d\'abord la puissance.'),
                                         ('k*a*x', 'Produit au lieu de puissance', 'Une puissance n\'est pas un produit : utilise la touche de puissance.'),
                                         ('a^x', 'Premier facteur oublié', 'Il manque la multiplication par ${{k}}$.')])],
                     ['On remplace $x$ : $f({{x}})={{k}}\\times{{a}}^{ {{x}} }$.', 'À la calculatrice, la puissance d\'abord : $f({{x}})\\approx{{eval:round(100*k*a^x)/100;a2}}$.'],
                     H1, ecarts(0.03, 'k*a^x', '(k*a)^x', 'k*a*x', 'a^x'))


T1 = 'Calculer une puissance d\'exposant non entier : cas %d'
modele('O1a-image-k-fois-puissance', T1 % 1, 'Image par une fonction k × aˣ, exposant décimal.', '1GEN-032',
       [image('1.2|1.4|1.5|2|3'), image('0.2|0.4|0.5|0.7|0.8')], [{'k': 5, 'a': 2, 'x': '1.5'}, {'k': 8, 'a': '0.5', 'x': '2.5'}], delay=60)
modele('O1b-exposant-fraction', T1 % 2, 'Exposant en fraction, à la calculatrice.', '1GEN-032',
       [variation('${{a}}^{ {{p}}/{{q}} }\\approx ?$ (arrondi au centième).', [var('a', '2..7'), var('p', plage), var('q', '3|4|5')],
                  [approche('a^(p/q)', [('a^p/q', 'Parenthèses oubliées', 'La calculatrice a calculé la puissance, puis divisé : mets l\'exposant entre parenthèses.'),
                                        ('a*p/q', 'Produit au lieu de puissance', 'Une puissance n\'est pas un produit : utilise la touche de puissance.'),
                                        ('a^(q/p)', 'Fraction à l\'envers', 'Le numérateur et le dénominateur de l\'exposant sont échangés.')])],
                  ['L\'exposant est une fraction : on le met entre parenthèses.', 'On tape ${{a}}$, la touche de puissance, puis $({{p}}\\div{{q}})$ : ${{a}}^{ {{p}}/{{q}} }\\approx{{eval:round(100*a^(p/q))/100;a2}}$.'],
                  'Tout l\'exposant se tape entre parenthèses.', ['gcd(p,q) == 1', cond, 'abs(a^(p/q)-round(a^(p/q))) > 0.02'] + ecarts(0.03, 'a^(p/q)', 'a^p/q', 'a*p/q', 'a^(q/p)'))
        for plage, cond in (('2|3|4', 'p < q'), ('4|5|7', 'p > q'))],
       [{'a': 2, 'p': 3, 'q': 4}, {'a': 3, 'p': 5, 'q': 4}], consigne='Calcule.', delay=45)

# --- Objectif 2 : une seule puissance --------------------------------------------------------------------------
UNE = 'Écris sous la forme d\'une seule puissance.'
T2 = 'Écrire sous la forme d\'une seule puissance (exposants décimaux) : cas %d'
A, NE = '2|3|5|7', '0.5|1.5|2.5|3.5|1.2|2.4'


def une(formule, juste, erreurs, variables, etapes, hint, conditions):
    return variation('$$%s=?$$' % formule, variables, [case(juste, [err(*e) for e in erreurs], 'power')], etapes, hint, conditions)


AJOUTE = 'Pour un produit de puissances d\'un même nombre, on ajoute les exposants.'
SOUSTRAIT = 'Pour un quotient de puissances d\'un même nombre, on soustrait les exposants.'
GARDE = 'Le nombre élevé à la puissance ne change pas : seul l\'exposant change.'
SEUL = 'Un nombre sans exposant a pour exposant $1$ : ne l\'oublie pas.'
modele('O2a-produit', T2 % 1, 'Produit de puissances d\'un même nombre.', '1GEN-033',
       [une('{{a}}^{ {{m}} }\\times{{a}}^{ {{p}} }', '{{a}}^{ {{eval:m+p;d}} }',
            [('{{a}}^{ {{eval:m*p;d}} }', 'Exposants multipliés', AJOUTE), ('{{eval:a^2}}^{ {{eval:m+p;d}} }', 'Nombres multipliés', GARDE)],
            [var('a', A), var('m', NE), var('p', '0.4|1.3|2|3|1.5')], ['On ajoute les exposants : ${{m}}+{{p}}={{eval:m+p;d}}$.', '${{a}}^{ {{m}} }\\times{{a}}^{ {{p}} }={{a}}^{ {{eval:m+p;d}} }$.'], 'Que fait-on des exposants quand on multiplie ?', ecarts(0.05, 'm+p', 'm*p', '2*(m+p)')),
        une('{{a}}\\times{{a}}^{ {{m}} }', '{{a}}^{ {{eval:m+1;d}} }',
            [('{{a}}^{ {{m}} }', 'Exposant 1 oublié', SEUL), ('{{eval:a^2}}^{ {{m}} }', 'Nombres multipliés', GARDE)],
            [var('a', A), var('m', NE)], ['${{a}}={{a}}^1$ : on ajoute $1$ à l\'exposant.', '${{a}}\\times{{a}}^{ {{m}} }={{a}}^{1+{{m}} }={{a}}^{ {{eval:m+1;d}} }$.'], 'Quel est l\'exposant du premier facteur ?', ecarts(0.05, 'm+1', 'm', '2*m'))],
       [{'a': 2, 'm': '1.5', 'p': 2}, {'a': 3, 'm': '2.5'}], consigne=UNE, delay=45)
modele('O2b-quotient', T2 % 2, 'Quotient de puissances d\'un même nombre.', '1GEN-033',
       [une('\\dfrac{ {{a}}^{ {{m}} } }{ {{a}}^{ {{p}} } }', '{{a}}^{ {{eval:m-p;d}} }',
            [('{{a}}^{ {{eval:m+p;d}} }', 'Exposants ajoutés', SOUSTRAIT), ('{{a}}^{\\frac{ {{m}} }{ {{p}} }}', 'Exposants divisés', SOUSTRAIT), ('1^{ {{eval:m-p;d}} }', 'Nombres divisés', GARDE)],
            [var('a', A), var('m', '2.5|3.5|4.5|3.2|4.8|6'), var('p', '0.5|1.5|2|1.2|2.4')], ['On soustrait les exposants : ${{m}}-{{p}}={{eval:m-p;d}}$.', '$\\dfrac{ {{a}}^{ {{m}} } }{ {{a}}^{ {{p}} } }={{a}}^{ {{eval:m-p;d}} }$.'], 'Que fait-on des exposants quand on divise ?', ['m > p+0.1'] + ecarts(0.05, 'm-p', 'm/p', 'm+p')),
        une('\\dfrac{ {{a}}^{ {{m}} } }{ {{a}} }', '{{a}}^{ {{eval:m-1;d}} }',
            [('{{a}}^{ {{m}} }', 'Exposant 1 oublié', SEUL), ('1^{ {{m}} }', 'Nombres divisés', GARDE), ('{{a}}^{ {{eval:m+1;d}} }', 'Exposants ajoutés', SOUSTRAIT)],
            [var('a', A), var('m', '1.5|2.5|3.5|2.4|3.2|4.8')], ['${{a}}={{a}}^1$ : on retire $1$ à l\'exposant.', '$\\dfrac{ {{a}}^{ {{m}} } }{ {{a}} }={{a}}^{ {{m}}-1}={{a}}^{ {{eval:m-1;d}} }$.'], 'Quel est l\'exposant du dénominateur ?', [])],
       [{'a': 5, 'm': '3.5', 'p': '1.5'}, {'a': 2, 'm': '2.5'}], consigne=UNE, delay=45)
MULTIPLIE = 'Pour la puissance d\'une puissance, on multiplie les exposants.'


def double(dedans, dehors, variables, donnees):
    d, h = '{{%s}}' % dedans, '{{%s}}' % dehors
    erreurs = [('{{a}}^{ {{eval:m+k;d}} }', 'Exposants ajoutés', MULTIPLIE), ('{{eval:a*%s;d}}^{ %s }' % (dehors, d), 'Nombre multiplié par l\'exposant', GARDE)]
    conds = ecarts(0.05, 'm*k', 'm+k') + [f'abs(ln(a*{dehors})*{dedans}-ln(a)*m*k) > 0.05', f'abs(ln(a*{dehors})*{dedans}-ln(a)*(m+k)) > 0.05']
    return une('\\left({{a}}^{ %s }\\right)^{ %s }' % (d, h), '{{a}}^{ {{eval:m*k;d}} }', erreurs, variables,
               ['On multiplie les exposants : $%s\\times%s={{eval:m*k;d}}$.' % (d, h), '$\\left({{a}}^{ %s }\\right)^{ %s }={{a}}^{ {{eval:m*k;d}} }$.' % (d, h)], 'Écris la puissance comme un produit de facteurs égaux : que devient l\'exposant ?', conds)


VD = [var('a', A), var('m', NE), var('k', '2..4')]
modele('O2c-puissance-de-puissance', T2 % 3, 'Puissance d\'une puissance.', '1GEN-033',
       [double('m', 'k', VD, None), double('k', 'm', VD, None)], [{'a': 2, 'm': '1.5', 'k': 4}, {'a': 3, 'm': '2.5', 'k': 2}], consigne=UNE, delay=45)
MEME = 'Les deux puissances ont le même exposant : on le garde, et on multiplie les nombres.'


def deux_bases(va, vb):
    return une('{{a}}^{ {{m}} }\\times{{b}}^{ {{m}} }', '{{eval:a*b;d}}^{ {{m}} }',
               [('{{eval:a*b;d}}^{ {{eval:2*m;d}} }', 'Exposants ajoutés', MEME), ('{{eval:a+b;d}}^{ {{m}} }', 'Nombres ajoutés', MEME)],
               [var('a', va), var('b', vb), var('m', NE)], ['Même exposant : on multiplie les nombres, ${{a}}\\times{{b}}={{eval:a*b;d}}$.', '${{a}}^{ {{m}} }\\times{{b}}^{ {{m}} }={{eval:a*b;d}}^{ {{m}} }$.'],
               'Les nombres sont différents, mais que remarques-tu sur les exposants ?', ['a != b', 'abs(a*b-1) > 0.1'] + ecarts(0.1, 'a*b', 'a+b', '(a*b)^2'))


modele('O2d-deux-bases', T2 % 4, 'Produit de puissances de même exposant.', '1GEN-033',
       [deux_bases('2|3|5|6', '3|4|7|10'), deux_bases('0.5|1.5|2.5', '4|6|8')], [{'a': 2, 'b': 3, 'm': '1.5'}, {'a': '2.5', 'b': 4, 'm': '0.5'}], consigne=UNE, delay=45)

# --- Objectif 3 : exposant 1/n -----------------------------------------------------------------------------------
INVERSE = 'Tu as élevé à la puissance ${{n}}$ : cherche au contraire le nombre positif qui, élevé à la puissance ${{n}}$, donne ${{b}}$.'
DIVISE = 'L\'exposant ne divise pas ${{b}}$ : cherche le nombre positif qui, élevé à la puissance ${{n}}$, donne ${{b}}$.'
CARRE = 'La racine carrée correspond à la puissance $2$ ; ici, c\'est la puissance ${{n}}$.'
H3 = 'Quel nombre positif, élevé à la puissance ${{n}}$, donne ${{b}}$ ?'
T3 = 'Calculer une puissance d\'exposant 1/n : cas %d'


def exacte(vr, vn, racine):
    erreurs = [err('\\frac{ {{b}} }{ {{n}} }', 'Division par n', DIVISE), err('{{b}}^{ {{n}} }', 'Puissance n-ième', INVERSE)]
    return variation('$${{b}}^{1{/}{{n}} }=?$$', [var('r', vr), var('n', vn), var('b', 'eval:r^n')], [case('{{r}}', erreurs + ([err('\\sqrt{ {{b}} }', 'Racine carrée', CARRE)] if racine else []))],
                     ['On cherche le nombre positif qui, élevé à la puissance ${{n}}$, donne ${{b}}$.', '${{r}}^{ {{n}} }={{b}}$, donc ${{b}}^{1{/}{{n}} }={{r}}$.'], H3, ['b <= 700'])


modele('O3a-valeur-exacte', T3 % 1, 'Valeur exacte.', '1GEN-036', [exacte('2..6', '3..5', True), exacte('3..12', '2', False)],
       [{'r': 3, 'n': 4}, {'r': 7, 'n': 2}], options=FORME, consigne='Calcule.', delay=45)
modele('O3b-valeur-arrondie', T3 % 2, 'Valeur arrondie, à la calculatrice.', '1GEN-036',
       [variation('${{b}}^{1{/}{{n}} }\\approx ?$ (arrondi au centième).', [var('b', '6..60'), var('n', '3..5')],
                  [approche('b^(1/n)', [('b/n', 'Parenthèses oubliées', 'Tu as divisé ${{b}}$ par ${{n}}$ : à la calculatrice, mets l\'exposant entre parenthèses.'), ('b^0.5', 'Racine carrée', CARRE)])],
                  ['On tape ${{b}}$, la touche de puissance, puis $(1\\div{{n}})$.', '${{b}}^{1{/}{{n}} }\\approx{{eval:round(100*b^(1/n))/100;a2}}$.'], 'Tout l\'exposant se tape entre parenthèses.',
                  ['abs(b^(1/n)-round(b^(1/n))) > 0.02'] + ecarts(0.03, 'b^(1/n)', 'b/n', 'b^0.5'))],
       [[{'b': 20, 'n': 3}, {'b': 50, 'n': 4}]], consigne='Calcule.', delay=45)

# --- Objectif 4 : retrouver un nombre dont on connaît une puissance ---------------------------------------------------
T4 = 'Retrouver un nombre positif à partir d\'une de ses puissances : cas %d'
modele('O4a-puissance-connue', T4 % 1, 'Équation xⁿ = b.', '1GEN-036',
       [variation('Le nombre positif $x$ tel que $x^{ {{n}} }={{b}}$ est $x\\approx ?$ (arrondi au centième).', [var('b', '6..90'), var('n', '3..6')],
                  [approche('b^(1/n)', [('b/n', 'Division par n', DIVISE), ('b^0.5', 'Racine carrée', CARRE)])],
                  ['Le nombre positif cherché est $x={{b}}^{1{/}{{n}} }$.', 'À la calculatrice : $x\\approx{{eval:round(100*b^(1/n))/100;a2}}$.'], 'Quel exposant annule l\'effet de la puissance ${{n}}$ ?',
                  ['abs(b^(1/n)-round(b^(1/n))) > 0.02'] + ecarts(0.03, 'b^(1/n)', 'b/n', 'b^0.5')),
        variation('Le nombre positif $x$ tel que $x^{ {{n}} }={{b}}$ est $x=?$.', [var('r', '2..6'), var('n', '3..5'), var('b', 'eval:r^n')],
                  [case('{{r}}', [err('\\frac{ {{b}} }{ {{n}} }', 'Division par n', DIVISE), err('\\sqrt{ {{b}} }', 'Racine carrée', CARRE), err('{{b}}^{ {{n}} }', 'Puissance n-ième', INVERSE)])],
                  ['On cherche le nombre positif qui, élevé à la puissance ${{n}}$, donne ${{b}}$.', '${{r}}^{ {{n}} }={{b}}$, donc $x={{r}}$.'], H3, ['b <= 700'])],
       [{'b': 40, 'n': 5}, {'r': 5, 'n': 3}], options=FORME, delay=60)
DABORD = 'Divise d\'abord par ${{k}}$ : la puissance ne porte que sur $x$.'
H4 = 'Commence par isoler la puissance.'
modele('O4b-puissance-multipliee', T4 % 2, 'Équation k × xⁿ = b.', '1GEN-036',
       [variation('Le nombre positif $x$ tel que ${{k}}\\times x^{ {{n}} }={{b}}$ est $x\\approx ?$ (arrondi au centième).', [var('k', '2..8'), var('b', '30..200'), var('n', '3..5')],
                  [approche('(b/k)^(1/n)', [('b^(1/n)', 'Facteur oublié', DABORD), ('b^(1/n)/k', 'Division en dernier', DABORD), ('b/k', 'Puissance oubliée', 'C\'est la puissance de $x$, pas encore $x$.')])],
                  ['On divise par ${{k}}$ : $x^{ {{n}} }=\\dfrac{ {{b}} }{ {{k}} }$.', 'Donc $x=\\left(\\dfrac{ {{b}} }{ {{k}} }\\right)^{1{/}{{n}} }\\approx{{eval:round(100*(b/k)^(1/n))/100;a2}}$.'], H4,
                  ['abs((b/k)^(1/n)-round((b/k)^(1/n))) > 0.02'] + ecarts(0.03, '(b/k)^(1/n)', 'b^(1/n)', 'b^(1/n)/k', 'b/k')),
        variation('Le nombre positif $x$ tel que ${{k}}\\times x^{ {{n}} }={{b}}$ est $x=?$.', [var('k', '3|5|6|7'), var('r', '2..4'), var('n', '3..5'), var('b', 'eval:k*r^n')],
                  [case('{{r}}', [err('{{b}}^{\\frac{1}{ {{n}} }}', 'Facteur oublié', DABORD), err('({{eval:b-k}})^{\\frac{1}{ {{n}} }}', 'Soustraction', 'Le facteur ${{k}}$ multiplie la puissance : on divise, on ne soustrait pas.'), err('{{eval:b/k}}', 'Puissance oubliée', 'C\'est la puissance de $x$, pas encore $x$.')])],
                  ['On divise par ${{k}}$ : $x^{ {{n}} }={{eval:b/k}}$.', '${{r}}^{ {{n}} }={{eval:b/k}}$, donc $x={{r}}$.'], H4, ['b <= 900'])],
       [{'k': 5, 'b': 60, 'n': 3}, {'k': 5, 'r': 2, 'n': 4}], options=FORME, delay=75)

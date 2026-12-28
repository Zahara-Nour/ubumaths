"""Écrit les 19 modèles neufs des objectifs « Générer une suite » (1 à 6) des suites de 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-suites-progress.md, « Étape 2 ».
Motifs (objectif 5) : d'autres dessins que ceux de 41100a51 et 05edc72b, qui servent à s'entraîner.

Usage : python3 docs/wip/questions/objectifs-suites-generer.py scripts/questions/1spe-objectifs-suites-generer
"""
import sys

from objectifs_suites_commun import FORME, GEN, case, distinctes, err, groupe, spec, suite, var, variation

modele = groupe(sys.argv[1], FORME)
REC = ' et, pour tout entier naturel $n$, '

# --- Objectif 1 : terme, formule explicite ------------------------------------------------------
juste, carre, double, signe = 'a*k^2+b*k+c', '(a*k)^2+b*k+c', '2*a*k+b*k+c', 'a*k^2-b*k+c'
modele('O1a-terme-second-degre', 'Calculer un terme avec un carré', 'uₙ = an² + bn + c, avec des signes.', '1SPE-223',
       [variation(suite('{{a}}n^2{{b;+}}n{{c;+}}') + '\n\n$u_{ {{k}} }=?$',
                  [var('a', '-4|-3|-2|-1|2|3'), var('b', '2..9;±'), var('c', '1..9;±'), var('k', '3..6')],
                  [case('{{eval:%s}}' % juste,
                        [err('{{eval:%s}}' % carre, 'Carré du produit', 'Le carré ne porte que sur $n$, pas sur le nombre devant.'),
                         err('{{eval:%s}}' % double, 'Double au lieu du carré', 'Le carré de $n$, c\'est $n$ fois $n$, pas $2$ fois $n$.'),
                         err('{{eval:%s}}' % signe, 'Signe du terme en n', 'Attention au signe du terme en $n$.')])],
                  ['On remplace $n$ par ${{k}}$ partout, en calculant d\'abord le carré.',
                   '$u_{ {{k}} }={{a}}\\times{{k}}^2{{b;+}}\\times{{k}}{{c;+}}={{eval:a*k^2}}{{eval:b*k;+}}{{c;+}}={{eval:%s}}$.' % juste],
                  'Remplace $n$ par ${{k}}$ partout, et calcule le carré avant de multiplier.',
                  distinctes(juste, carre, double, signe))],
       [{'a': -2, 'b': 3, 'c': -5, 'k': 4}], delay=60)

juste, simpl, inverse = '(a*k+b)/(c*k+d)', '(a+b)/(c+d)', '(c*k+d)/(a*k+b)'
modele('O1b-terme-quotient', 'Calculer un terme avec un quotient', 'uₙ = (an + b)/(cn + d), valeur exacte.', '1SPE-223',
       [variation(suite('\\dfrac{ {{a}}n{{b;+}} }{ {{c}}n{{d;+}} }') + '\n\n$u_{ {{k}} }=?$ (valeur exacte)',
                  [var('a', '2..5;±'), var('b', '1..9;±'), var('c', '2..4'), var('d', '1..9'), var('k', '2..6')],
                  [dict(case('{{eval:%s}}' % juste,
                             [err('{{eval:%s}}' % simpl, 'Simplification par n', 'On ne simplifie pas par $n$ dans une somme : remplace $n$ par ${{k}}$ en haut et en bas.'),
                              err('{{eval:%s}}' % inverse, 'Quotient inversé', 'Tu as échangé le numérateur et le dénominateur.')]),
                        acceptDecimal=True)],
                  ['On remplace $n$ par ${{k}}$ au numérateur et au dénominateur.',
                   '$u_{ {{k}} }=\\dfrac{ {{a}}\\times{{k}}{{b;+}} }{ {{c}}\\times{{k}}{{d;+}} }=\\dfrac{ {{eval:a*k+b}} }{ {{eval:c*k+d}} }={{eval:%s}}$.' % juste],
                  'Remplace $n$ par ${{k}}$ en haut et en bas, puis simplifie la fraction obtenue.',
                  ['a*d-b*c != 0', 'a*k+b != 0', 'a+b != 0', 'mod(a*k+b, c*k+d) != 0'] + distinctes(juste, simpl, inverse))],
       [{'a': 3, 'b': -1, 'c': 2, 'd': 5, 'k': 4}], delay=60)

juste, oppose, facteur = 'a+b*(-1)^k', 'a-b*(-1)^k', 'a-b*k'
modele('O1c-terme-puissance', 'Calculer un terme avec une puissance de −1', 'uₙ = a + b × (−1)ⁿ.', '1SPE-223',
       [variation(suite('{{a}}{{b;+}}\\times(-1)^n') + '\n\n$u_{ {{k}} }=?$',
                  [var('a', '1..9;±'), var('b', '2..7;±'), var('k', '5..20')],
                  [case('{{eval:%s}}' % juste,
                        [err('{{eval:%s}}' % oppose, 'Parité', 'La puissance de $-1$ vaut $1$ si l\'exposant est pair, $-1$ s\'il est impair.'),
                         err('{{eval:%s}}' % facteur, 'Exposant pris pour un facteur', 'L\'exposant n\'est pas un facteur : une puissance de $-1$ vaut $1$ ou $-1$.')])],
                  ['${{k}}$ est {{if:mod(k,2)==0|pair|impair}}, donc $(-1)^{ {{k}} }={{eval:(-1)^k}}$.',
                   '$u_{ {{k}} }={{a}}{{b;+}}\\times{{eval:(-1)^k;()}}={{eval:%s}}$.' % juste],
                  'Que vaut une puissance de $-1$ quand l\'exposant est pair ? impair ?',
                  distinctes(juste, oppose, facteur))],
       [[{'a': 5, 'b': -2, 'k': 7}, {'a': 5, 'b': -2, 'k': 8}]], delay=45)

# --- Objectif 2 : terme, récurrence --------------------------------------------------------------
M_AVANT = 'Tu t\'es arrêté trop tôt : c\'est le terme précédent.'
modele('O2a-recurrence-affine', 'Calculer un terme par récurrence', 'uₙ₊₁ = buₙ + c, de u₀ à u₃.', '1SPE-377',
       [variation('La suite $(u_n)$ est définie par $u_0={{a}}$' + REC + '$u_{n+1}={{b}}u_n{{c;+}}$.\n\n$u_3=?$',
                  [var('a', '-3..5'), var('b', '-3|-2|2|3'), var('c', '1..6;±'), var('p', 'eval:b*a+c'),
                   var('q', 'eval:b*p+c'), var('w', 'eval:b*q+c')],
                  [case('{{w}}', [err('{{q}}', 'Un terme trop tôt', M_AVANT),
                                  err('{{eval:3*b+c}}', 'Rang pris pour le terme', 'Tu as mis le rang à la place du terme précédent : calcule un terme après l\'autre.')])],
                  ['On calcule les termes un par un, chacun à partir du précédent.',
                   '$u_1={{b}}\\times{{a;()}}{{c;+}}={{p}}$', '$u_2={{b}}\\times{{p;()}}{{c;+}}={{q}}$',
                   '$u_3={{b}}\\times{{q;()}}{{c;+}}={{w}}$'],
                  'Calcule d\'abord $u_1$ à partir de $u_0$, puis $u_2$, puis $u_3$.',
                  ['a != 0', 'p != a'] + distinctes('w', 'q', '3*b+c'))],
       [{'a': 2, 'b': 3, 'c': -2}], delay=75)

M_RANG = 'Attention au rang : pour calculer $u_1$, on prend $n$ égal à $0$.'
modele('O2b-recurrence-avec-n', 'Calculer un terme quand n intervient', 'La relation contient n ; de u₀ à u₃.', '1SPE-377',
       [variation('La suite $(u_n)$ est définie par $u_0={{a}}$' + REC + '$u_{n+1}=u_n{{b;+}}n{{c;+}}$.\n\n$u_3=?$',
                  [var('a', '1..9;±'), var('b', '2..5;±'), var('c', '1..6;±'), var('p', 'eval:a+c'),
                   var('q', 'eval:p+b+c'), var('w', 'eval:q+2*b+c')],
                  [case('{{w}}', [err('{{eval:a+6*b+3*c}}', 'Rang décalé', M_RANG), err('{{q}}', 'Un terme trop tôt', M_AVANT)])],
                  ['$n$ change à chaque étape : $0$, puis $1$, puis $2$.',
                   '$u_1=u_0{{b;+}}\\times0{{c;+}}={{p}}$', '$u_2=u_1{{b;+}}\\times1{{c;+}}={{q}}$',
                   '$u_3=u_2{{b;+}}\\times2{{c;+}}={{w}}$'],
                  'Pour calculer $u_1$, quelle valeur de $n$ faut-il prendre dans la relation ?',
                  distinctes('w', 'a+6*b+3*c', 'q')),
        variation('La suite $(u_n)$ est définie par $u_0={{a}}$' + REC + '$u_{n+1}={{b}}u_n-n$.\n\n$u_3=?$',
                  [var('a', '1..5;±'), var('b', '2|3'), var('p', 'eval:b*a'), var('q', 'eval:b*p-1'), var('w', 'eval:b*q-2'),
                   var('d', 'eval:b*(b*(b*a-1)-2)-3')],
                  [case('{{w}}', [err('{{d}}', 'Rang décalé', M_RANG), err('{{q}}', 'Un terme trop tôt', M_AVANT)])],
                  ['$n$ change à chaque étape : $0$, puis $1$, puis $2$.',
                   '$u_1={{b}}u_0-0={{p}}$', '$u_2={{b}}u_1-1={{q}}$', '$u_3={{b}}u_2-2={{w}}$'],
                  'Pour calculer $u_1$, quelle valeur de $n$ faut-il prendre dans la relation ?',
                  distinctes('w', 'd', 'q'))],
       [{'a': 4, 'b': 2, 'c': -3}, {'a': 2, 'b': 2}], delay=75)

modele('O2c-recurrence-depart-un', 'Calculer un terme à partir de u₁', 'Premier terme u₁, relation avec un carré ; u₃.', '1SPE-377',
       [variation('La suite $(u_n)$ est définie par $u_1={{a}}$ et, pour tout entier $n\\geqslant1$, $u_{n+1}=u_n^2{{c;+}}$.\n\n$u_3=?$',
                  [var('a', '1..3;±'), var('c', '1..6;±'), var('p', 'eval:a^2+c'), var('w', 'eval:p^2+c'), var('t', 'eval:w^2+c')],
                  [case('{{w}}', [err('{{t}}', 'Un terme trop loin', 'Compte les étapes : on part de $u_1$, pas de $u_0$.'),
                                  err('{{p}}', 'Un terme trop tôt', M_AVANT),
                                  err('{{eval:c-p^2}}', 'Carré d\'un négatif', 'Le carré d\'un nombre négatif est positif.')])],
                  ['Le premier terme est $u_1$ : il reste deux étapes.', '$u_2={{a;()}}^2{{c;+}}={{p}}$',
                   '$u_3={{p;()}}^2{{c;+}}={{w}}$'],
                  'Le premier terme est $u_1$ : combien d\'étapes jusqu\'à $u_3$ ?',
                  ['p != 0'] + distinctes('w', 't', 'p', 'c-p^2'))],
       [{'a': -2, 'c': -5}], delay=60)

# --- Objectif 3 : valeur calculée par un algorithme ----------------------------------------------
U = [var('a', '1..5'), var('b', '2|3'), var('c', '1..5'), var('t1', 'eval:b*a+c'), var('t2', 'eval:b*t1+c'),
     var('t3', 'eval:b*t2+c'), var('t4', 'eval:b*t3+c'), var('t5', 'eval:b*t4+c')]


def tours(intervalle, nombre, explication):
    return variation('On considère la fonction Python suivante.\n\n```python\ndef terme(n):\n    u = {{a}}\n    for i in range(%s):\n'
                     '        u = {{b}} * u + {{c}}\n    return u\n```\n\nLa valeur renvoyée par `terme(3)` est $?$.' % intervalle, U,
                     [case('{{t%d}}' % nombre,
                           [err('{{t%d}}' % (nombre + 1), 'Un tour de trop', 'Tu as fait un tour de boucle de trop.'),
                            err('{{t%d}}' % (nombre - 1), 'Un tour oublié', 'Il manque un tour de boucle.')])],
                     [explication + ' : la boucle fait ${{n}}$ tours.'.replace('{{n}}', str(nombre)),
                      'Valeurs successives de `u` : ' + ', '.join('${{%s}}$' % x for x in ['a'] + ['t%d' % i for i in range(1, nombre + 1)]) + '.'],
                     'Écris les valeurs que prend `i`, puis compte les tours de boucle.')


modele('O3a-nombre-de-tours', 'Trouver la valeur renvoyée par une boucle', 'Compter les tours : range(n), range(1, n), range(n + 1).',
       '1SPE-378', [tours('n', 3, 'Avec `n = 3`, `i` vaut $0$, $1$, $2$'), tours('1, n', 2, 'Avec `n = 3`, `i` vaut $1$, $2$'),
                    tours('n + 1', 4, 'Avec `n = 3`, `i` vaut $0$, $1$, $2$, $3$')],
       [{'a': 2, 'b': 3, 'c': 1}] * 3, delay=90, level=2)

V3 = [var('a', '1..12'), var('b', '2..6')]
ERR_K = [err('{{eval:a+16*b}}', 'Compteur constant', 'Le compteur change à chaque tour : il vaut $1$, puis $2$, puis $3$, puis $4$.'),
         err('{{eval:a+6*b}}', 'Dernier tour oublié', 'Il manque le dernier tour de boucle.')]
ETAPES_K = ['`k` vaut $1$, $2$, $3$, puis $4$.', 'On ajoute donc ${{b}}\\times(1+2+3+4)={{eval:10*b}}$ : ${{a}}+{{eval:10*b}}={{eval:a+10*b}}$.']
modele('O3b-compteur-dans-le-calcul', 'Suivre un compteur dans une boucle', 'Le compteur sert dans le calcul.', '1SPE-378',
       [variation('On considère la fonction Python suivante.\n\n```python\ndef terme(n):\n    u = {{a}}\n    for k in range(1, n + 1):\n'
                  '        u = u + {{b}} * k\n    return u\n```\n\nLa valeur renvoyée par `terme(4)` est $?$.', V3,
                  [case('{{eval:a+10*b}}', ERR_K)], ETAPES_K, 'Que vaut `k` au premier tour ? au dernier ?'),
        variation('On considère l\'algorithme suivant.\n\n```\nu ← {{a}}\nPour k allant de 1 à 4 :\n    u ← u + {{b}} × k\nFin Pour\n```\n\n'
                  'À la fin, $u$ vaut $?$.', V3, [case('{{eval:a+10*b}}', ERR_K)], ETAPES_K, 'Que vaut `k` au premier tour ? au dernier ?'),
        variation('On considère la fonction Python suivante.\n\n```python\ndef terme(n):\n    u = {{a}}\n    for k in range(n):\n'
                  '        u = 2 * u + k\n    return u\n```\n\nLa valeur renvoyée par `terme(4)` est $?$.', [var('a', '1..5')],
                  [case('{{eval:16*a+11}}', [err('{{eval:16*a+26}}', 'Compteur décalé', 'Le compteur commence à $0$, pas à $1$.'),
                                             err('{{eval:8*a+4}}', 'Dernier tour oublié', 'Il manque le dernier tour de boucle.')])],
                  ['`k` vaut $0$, $1$, $2$, puis $3$.',
                   'Valeurs successives de `u` : ${{a}}$, ${{eval:2*a}}$, ${{eval:4*a+1}}$, ${{eval:8*a+4}}$, ${{eval:16*a+11}}$.'],
                  'Que vaut `k` au premier tour ? au dernier ?')],
       [{'a': 5, 'b': 3}, {'a': 7, 'b': 2}, {'a': 3}], delay=90, level=2)

# --- Objectif 4 : terme suivant ------------------------------------------------------------------
SUIV = '\n\nEn fonction de $n$ : $u_{n+1}=?$'
M_PLUS1 = 'Tu as ajouté $1$ au terme : il faut remplacer $n$ par $n+1$.'
M_PAREN = 'Il manque des parenthèses : le nombre devant multiplie $n+1$ en entier.'
H4 = 'Remplace $n$ par $n+1$ partout, entre parenthèses.'
modele('O4a-terme-suivant-affine', 'Écrire le terme suivant : forme an + b', 'uₙ = an + b.', '1SPE-212',
       [variation(suite('{{a}}n{{b;+}}') + SUIV, [var('a', '2..9;±'), var('b', '1..9;±')],
                  [case('{{a}}n{{eval:a+b;+}}', [err('{{a}}n{{eval:b+1;+}}', 'Terme plus 1', M_PAREN),
                                                err('{{eval:a+1}}n{{b;+}}', 'Coefficient plus 1', 'C\'est $n$ qui augmente de $1$, pas le nombre devant.')])],
                  ['$u_{n+1}={{a}}(n+1){{b;+}}={{a}}n{{a;+}}{{b;+}}={{a}}n{{eval:a+b;+}}$.'], H4,
                  ['a+b != 0', 'b != -1', 'a != -1'])],
       [{'a': 3, 'b': -5}], [spec('forme non développée', 0, ['3(n+1)-5'], 'correct', {'a': 3, 'b': -5})], noeud=GEN, delay=45)
modele('O4b-terme-suivant-carre', 'Écrire le terme suivant : avec un carré', 'uₙ = n² + bn, uₙ = an² + c.', '1SPE-212',
       [variation(suite('n^2{{b;+}}n') + SUIV, [var('b', '2..9;±')],
                  [case('n^2{{eval:b+2;+}}n{{eval:b+1;+}}',
                        [err('n^2{{b;+}}n{{eval:b+1;+}}', 'Double produit oublié', 'Développe bien le carré de $n+1$ : il y a un double produit.'),
                         err('n^2{{b;+}}n+1', 'Terme plus 1', M_PLUS1)])],
                  ['$u_{n+1}=(n+1)^2{{b;+}}(n+1)$.', '$u_{n+1}=n^2+2n+1{{b;+}}n{{b;+}}=n^2{{eval:b+2;+}}n{{eval:b+1;+}}$.'], H4, ['b != -3', 'b != -2']),
        variation(suite('{{a}}n^2{{c;+}}') + SUIV, [var('a', '2..5;±'), var('c', '1..9;±')],
                  [case('{{a}}(n+1)^2{{c;+}}',
                        [err('{{a}}n^2{{eval:a+c;+}}', 'Double produit oublié', 'Développe bien le carré de $n+1$ : il y a un double produit.'),
                         err('{{a}}n^2{{eval:c+1;+}}', 'Terme plus 1', M_PLUS1)])],
                  ['$u_{n+1}={{a}}(n+1)^2{{c;+}}$, ou, sous forme développée, ${{a}}n^2{{eval:2*a;+}}n{{eval:a+c;+}}$.'], H4, ['a+c != 0', 'c != -1'])],
       [{'b': 3}, {'a': 2, 'c': -7}], [spec('forme non développée', 0, ['(n+1)^2+3(n+1)'], 'correct', {'b': 3}),
                                      spec('forme développée', 1, ['2n^2+4n-5'], 'correct', {'a': 2, 'c': -7})], noeud=GEN, delay=60)
modele('O4c-terme-suivant-quotient', 'Écrire le terme suivant : avec un quotient', 'uₙ = (an + b)/(n + c).', '1SPE-212',
       [variation(suite('\\dfrac{ {{a}}n{{b;+}} }{n+{{c}}}') + SUIV, [var('a', '2..6'), var('b', '1..9;±'), var('c', '1..8')],
                  [case('\\dfrac{ {{a}}n{{eval:a+b;+}} }{n+{{eval:c+1}}}',
                        [err('\\dfrac{ {{a}}n{{eval:b+1;+}} }{n+{{eval:c+1}}}', 'Parenthèses oubliées', M_PAREN),
                         err('\\dfrac{ {{a}}n{{eval:a+b;+}} }{n+{{c}}}', 'Dénominateur inchangé', 'Remplace aussi $n$ par $n+1$ au dénominateur.')])],
                  ['$u_{n+1}=\\dfrac{ {{a}}(n+1){{b;+}} }{(n+1)+{{c}}}=\\dfrac{ {{a}}n{{eval:a+b;+}} }{n+{{eval:c+1}}}$.'], H4,
                  ['a*c-b != 0', 'a+b != 0', 'b != -1'])],
       [{'a': 3, 'b': 2, 'c': 4}], noeud=GEN, delay=60)
modele('O4d-terme-suivant-puissance', 'Écrire le terme suivant : avec une puissance', 'uₙ = a × qⁿ, uₙ = qⁿ + c.', '1SPE-212',
       [variation(suite('{{a}}\\times{{q}}^n') + SUIV, [var('a', '2..9'), var('q', '2..7')],
                  [case('{{a}}\\times{{q}}^{n+1}',
                        [err('{{a}}\\times{{q}}^n+1', 'Terme plus 1', M_PLUS1),
                         err('{{eval:a+1}}\\times{{q}}^n', 'Coefficient plus 1', 'C\'est l\'exposant qui augmente de $1$, pas le nombre devant.')])],
                  ['On remplace $n$ par $n+1$ dans l\'exposant : $u_{n+1}={{a}}\\times{{q}}^{n+1}$.'], 'Où se trouve $n$ dans la formule ? Remplace-le par $n+1$.',
                  ['a != q']),
        variation(suite('{{q}}^n{{c;+}}') + SUIV, [var('q', '2..7'), var('c', '1..9;±')],
                  [case('{{q}}^{n+1}{{c;+}}',
                        [err('{{q}}^n{{eval:c+1;+}}', 'Terme plus 1', M_PLUS1),
                         err('{{eval:q+1}}^n{{c;+}}', 'Base plus 1', 'C\'est l\'exposant qui augmente de $1$, pas le nombre du bas.')])],
                  ['On remplace $n$ par $n+1$ dans l\'exposant : $u_{n+1}={{q}}^{n+1}{{c;+}}$.'], 'Où se trouve $n$ dans la formule ? Remplace-le par $n+1$.',
                  ['c != -1'])],
       [{'a': 5, 'q': 2}, {'q': 3, 'c': -4}], [spec('autre écriture', 0, ['10\\times2^n'], 'correct', {'a': 5, 'q': 2})], noeud=GEN, delay=45)

# --- Objectif 5 : motifs ---------------------------------------------------------------------------


class Dessin:
    def __init__(self):
        self.n, self.lignes, self.xs, self.ys = 0, [], [], []

    def point(self, x, y):
        self.n += 1
        self.xs.append(x), self.ys.append(y)
        self.lignes.append(f'Q{self.n} = point({x:g}, {y:g}, visible=faux)')
        return f'Q{self.n}'

    def jeton(self, x, y, couleur='bleu', rayon=0.3):
        q = self.point(x, y)
        self.lignes += [f'J{q[1:]} = cercle({q}, {rayon:g})', f'style(J{q[1:]}, couleur="{couleur}", remplissage="{couleur}", opacite_fond=0.85)']

    def trait(self, x1, y1, x2, y2):
        self.lignes.append(f'segment({self.point(x1, y1)}, {self.point(x2, y2)}, couleur="marron", epaisseur=3)')

    def carreau(self, x, y):
        for a, b, c, d in ((0, 0, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (0, 1, 0, 0)):
            self.trait(x + a, y + b, x + c, y + d)

    def bloc(self, description):
        x0, x1, y1 = min(self.xs) - 1, max(self.xs) + 1, max(self.ys) + 0.7
        return (f'```figure\nfenetre: {x0:g} ; {x1:g} ; -1.7 ; {y1:g}\ntaille: grande\ndescription: {description}\n---\n'
                + '\n'.join(self.lignes) + '\n```')


def motif(etape, description, ecart=2.5):
    """`etape(dessin, x, m)` dessine l'étape de taille m à partir de l'abscisse x et rend sa largeur."""
    d, x = Dessin(), 0
    for m in (1, 2, 3):
        largeur = etape(d, x, m)
        d.lignes.append(f'texte({x + largeur / 2:g}, -1.1, "Étape {{{{eval:p+{m - 1}}}}}")')
        x += largeur + ecart
    return d.bloc(description)


def triangles(d, x, m):
    h = 0.87
    bas = [(x + i, 0) for i in range(m // 2 + m % 2 + 1)]
    haut = [(x + 0.5 + i, h) for i in range((m + 1) // 2 + (0 if m % 2 else 1))]
    if m % 2:
        haut = haut[:(m + 1) // 2]
    ligne = [p for couple in zip(bas, haut + [None] * 9) for p in couple if p][:m + 2]
    for a, b in zip(ligne, ligne[1:]):
        d.trait(*a, *b)
    for a, b in zip(ligne, ligne[2:]):
        d.trait(*a, *b)
    return ligne[-1][0] - x


def trois_branches(d, x, m):
    d.jeton(x + m, 0)
    for i in range(1, m + 1):
        d.jeton(x + m - i, 0), d.jeton(x + m + i, 0), d.jeton(x + m, i)
    return 2 * m


def en_u(d, x, m):
    for i in range(3):
        d.jeton(x + i, 0)
    for i in range(1, m + 1):
        d.jeton(x, i), d.jeton(x + 2, i)
    return 2


def tables(d, x, m):
    for i in range(m):
        d.carreau(x + 0.6 + i, 0.6)
        d.jeton(x + 1.1 + i, 0.2, 'orange', 0.22), d.jeton(x + 1.1 + i, 2, 'orange', 0.22)
    d.jeton(x + 0.2, 1.1, 'orange', 0.22), d.jeton(x + m + 1, 1.1, 'orange', 0.22)
    return m + 1.2


def rectangle(d, x, m, plus):
    for i in range(m + plus):
        for j in range(m):
            d.jeton(x + i, j)
    return m + plus - 1


def escalier(d, x, m):
    for i in range(m):
        for j in range(m - i):
            d.carreau(x + i, j)
    return m


def carre_plus_un(d, x, m):
    for i in range(m):
        for j in range(m):
            d.jeton(x + i, j)
    d.jeton(x + m, 0, 'rouge')
    return m


P = [var('p', '0|1')]
NOTE = '\n\nOn note $u_n$ le nombre %s de l\'étape $n$ (la première étape dessinée est l\'étape ${{p}}$).\n\n'
TROIS = ' Voici les trois premières étapes.\n\n'
F_TRI = 'Des triangles d\'allumettes sont accolés en rangée.' + TROIS + motif(triangles, 'Trois étapes d\'un motif d\'allumettes : une rangée de 1, 2 puis 3 triangles accolés, qui comptent 3, 5 puis 7 allumettes.')
F_BRA = 'Des points forment trois branches.' + TROIS + motif(trois_branches, 'Trois étapes d\'un motif de points : un point central et trois branches de 1, 2 puis 3 points, soit 4, 7 puis 10 points.')
F_U = 'Des points sont disposés en U.' + TROIS + motif(en_u, 'Trois étapes d\'un motif de points en U : une base de 3 points et deux branches de 1, 2 puis 3 points, soit 5, 7 puis 9 points.')
F_TAB = 'Des tables carrées sont mises bout à bout, avec des chaises autour.' + TROIS + motif(tables, 'Trois étapes : 1, 2 puis 3 tables en rangée, entourées de 4, 6 puis 8 chaises.', 1.8)
F_REC = 'Des points sont disposés en rectangle.' + TROIS + motif(lambda d, x, m: rectangle(d, x, m, 1), 'Trois étapes d\'un motif de points en rectangle : 1 ligne de 2, 2 lignes de 3, puis 3 lignes de 4 points.')
F_REC2 = 'Des points sont disposés en rectangle.' + TROIS + motif(lambda d, x, m: rectangle(d, x, m, 2), 'Trois étapes d\'un motif de points en rectangle : 1 ligne de 3, 2 lignes de 4, puis 3 lignes de 5 points.')
F_ESC = 'Des carreaux sont disposés en escalier.' + TROIS + motif(escalier, 'Trois étapes d\'un escalier de carreaux : des colonnes de 1, puis 2 et 1, puis 3, 2 et 1 carreaux.')
F_CAR = 'Un carré de points bleus est suivi d\'un point rouge.' + TROIS + motif(carre_plus_un, 'Trois étapes : un carré de 1, 4 puis 9 points bleus, avec un point rouge en plus.')
RELATION = 'Relation de récurrence : $u_{n+1}=u_n+?$'
FORMULE = 'En fonction de $n$ : $u_n=?$'
H_REC = 'Combien en ajoute-t-on pour passer d\'une étape à la suivante ?'
H_EXP = 'Compte les éléments des trois étapes : de combien augmentent-ils ? Vérifie ta formule sur l\'étape ${{p}}$.'

modele('O5a-motif-recurrence', 'Motif : trouver la relation de récurrence', 'Ajout constant.', '1SPE-376',
       [variation(F_TRI + NOTE % 'd\'allumettes' + RELATION, P,
                  [case('2', [err('3', 'Côté commun recompté', 'Un nouveau triangle utilise un côté déjà posé.')])],
                  ['Un nouveau triangle utilise une allumette déjà posée : on en ajoute $2$.', '$u_{n+1}=u_n+2$.'], H_REC),
        variation(F_BRA + NOTE % 'de points' + RELATION, P,
                  [case('3', [err('4', 'Point central recompté', 'Le point central est déjà là : compte seulement les points ajoutés.'),
                              err('1', 'Une seule branche', 'On ajoute un point à chaque branche.')])],
                  ['On ajoute un point au bout de chacune des trois branches.', '$u_{n+1}=u_n+3$.'], H_REC)],
       [{'p': 0}, {'p': 1}], delay=60)
modele('O5b-motif-recurrence-variable', 'Motif : trouver la relation de récurrence (suite)', 'L\'ajout dépend de n.', '1SPE-376',
       [variation(F_REC + NOTE % 'de points' + RELATION, P,
                  [case('2n{{eval:4-2*p;+}}', [err('2n{{eval:6-2*p;+}}', 'Une étape trop loin', 'Vérifie ta formule sur les deux premières étapes dessinées.'),
                                              err('4', 'Ajout constant', 'Le nombre de points ajoutés change d\'une étape à l\'autre.')])],
                  ['On ajoute $4$ points, puis $6$ : à chaque étape, une ligne et une colonne.',
                   'De l\'étape $n$ à l\'étape $n+1$, on ajoute $2n{{eval:4-2*p;+}}$ points : c\'est bien $4$ pour $n={{p}}$ et $6$ pour $n={{eval:p+1}}$.'],
                  'Combien de points ajoute-t-on à chaque étape ? Écris-le avec $n$.'),
        variation(F_ESC + NOTE % 'de carreaux' + RELATION, P,
                  [case('n{{eval:2-p;+}}', [err('n{{eval:3-p;+}}', 'Une étape trop loin', 'Vérifie ta formule sur les deux premières étapes dessinées.'),
                                           err('2', 'Ajout constant', 'Le nombre de carreaux ajoutés change d\'une étape à l\'autre.')])],
                  ['On ajoute $2$ carreaux, puis $3$ : une colonne de plus en plus haute.',
                   'De l\'étape $n$ à l\'étape $n+1$, on ajoute $n{{eval:2-p;+}}$ carreaux : c\'est bien $2$ pour $n={{p}}$ et $3$ pour $n={{eval:p+1}}$.'],
                  'Combien de carreaux ajoute-t-on à chaque étape ? Écris-le avec $n$.')],
       [{'p': 1}, {'p': 0}], delay=90, level=2)


def explicite(figure, quoi, alpha, beta, pourquoi):
    return variation(figure + NOTE % quoi + FORMULE, P,
                     [case('%dn{{eval:%d-%d*p;+}}' % (alpha, alpha + beta, alpha),
                           [err('%dn{{eval:%d+%d*p;+}}' % (alpha, beta, alpha), 'Rang décalé', 'Vérifie ta formule sur la première étape dessinée.'),
                            err('n+%d' % alpha, 'Récurrence prise pour la formule', 'Ce qu\'on ajoute à chaque étape devient le nombre devant $n$.')])],
                     [pourquoi, 'La suite est arithmétique de raison $%d$, et $u_{ {{p}} }=%d$ : $u_n=%dn{{eval:%d-%d*p;+}}$.'
                      % (alpha, alpha + beta, alpha, alpha + beta, alpha)], H_EXP)


modele('O5c-motif-explicite', 'Motif : trouver la formule explicite', 'Ajout constant.', '1SPE-222',
       [explicite(F_U, 'de points', 2, 3, 'À chaque étape, on ajoute un point à chacune des deux branches.'),
        explicite(F_TAB, 'de chaises', 2, 2, 'À chaque étape, une table de plus apporte deux chaises.')],
       [[{'p': 0}, {'p': 1}], [{'p': 1}]], delay=75)
modele('O5d-motif-explicite-carre', 'Motif : trouver la formule explicite (suite)', 'Formule avec n².', '1SPE-222',
       [variation(F_REC2 + NOTE % 'de points' + FORMULE, P,
                  [case('{{if:p==1|n|(n+1)}}(n{{if:p==1|+2|+3}})',
                        [err('{{if:p==1|(n+1)|n}}(n{{if:p==1|+3|+2}})', 'Rang décalé', 'Vérifie ta formule sur la première étape dessinée.')])],
                  ['À l\'étape $n$, il y a ${{if:p==1|n|n+1}}$ lignes de ${{if:p==1|n+2|n+3}}$ points.', '$u_n={{if:p==1|n(n+2)|(n+1)(n+3)}}$.'],
                  'À l\'étape $n$, combien y a-t-il de lignes ? de points par ligne ?'),
        variation(F_CAR + NOTE % 'de points' + FORMULE, P,
                  [case('{{if:p==1|n^2|(n+1)^2}}+1',
                        [err('{{if:p==1|(n+1)^2|n^2}}+1', 'Rang décalé', 'Vérifie ta formule sur la première étape dessinée.'),
                         err('{{if:p==1|n^2|(n+1)^2}}', 'Point rouge oublié', 'N\'oublie pas le point rouge.')])],
                  ['À l\'étape $n$, le carré a ${{if:p==1|n|n+1}}$ points de côté, et il y a un point rouge.', '$u_n={{if:p==1|n^2|(n+1)^2}}+1$.'],
                  'À l\'étape $n$, combien de points y a-t-il sur un côté du carré ?')],
       [[{'p': 1}, {'p': 0}], [{'p': 1}, {'p': 0}]], delay=75, level=2)

# --- Objectif 6 : situations -----------------------------------------------------------------------
UN = '\n\nEn fonction de $n$ : $u_n=?$'
modele('O6a-situation-explicite', 'Traduire une situation par une formule', 'Prix ou quantité au bout de n.', '1SPE-375',
       [variation('Un taxi facture ${{f}}~\\unit{€}$ de prise en charge, puis ${{k}}~\\unit{€}$ par kilomètre. On note $u_n$ le prix, en euros, d\'une course de $n$ kilomètres.' + UN,
                  [var('f', '4..9'), var('k', '2|3')],
                  [case('{{f}}+{{k}}n', [err('{{f}}n+{{k}}', 'Nombres échangés', 'C\'est le prix par kilomètre qui multiplie $n$.'),
                                         err('{{eval:f+k}}n', 'Prise en charge répétée', 'La prise en charge se paie une seule fois.')])],
                  ['On paie ${{f}}~\\unit{€}$ une seule fois, et ${{k}}~\\unit{€}$ pour chacun des $n$ kilomètres.', '$u_n={{f}}+{{k}}n$.'],
                  'Écris le prix pour $1$, puis $2$ kilomètres.'),
        variation('Une cuve contient ${{f}}$ litres d\'eau. On la vide de ${{k}}$ litres par minute. On note $u_n$ le volume d\'eau, en litres, au bout de $n$ minutes, tant que la cuve n\'est pas vide.' + UN,
                  [var('f', '300|400|500|600|800'), var('k', '5..15')],
                  [case('{{f}}-{{k}}n', [err('{{f}}+{{k}}n', 'Hausse au lieu d\'une baisse', 'La cuve se vide : le volume diminue.'),
                                         err('{{f}}-{{k}}', 'Une seule minute', 'Tu as retiré l\'eau d\'une seule minute.')])],
                  ['En $n$ minutes, on retire ${{k}}\\times n$ litres.', '$u_n={{f}}-{{k}}n$.'],
                  'Écris le volume au bout de $1$, puis de $2$ minutes.')],
       [{'f': 5, 'k': 2}, {'f': 400, 'k': 12}], delay=60)
M_DEC = 'Vérifie avec $n$ égal à $1$ : tu dois retrouver le premier terme.'
modele('O6b-situation-premier-rang', 'Traduire une situation qui commence au rang 1', 'u₁ est le premier terme.', '1SPE-375',
       [variation('Zoé fait ${{a}}$ pompes le premier jour, puis chaque jour ${{r}}$ de plus que la veille. On note $u_n$ le nombre de pompes du $n$-ième jour : $u_1={{a}}$.' + UN,
                  [var('a', '10..30'), var('r', '2..6')],
                  [case('{{eval:a-r}}+{{r}}n', [err('{{a}}+{{r}}n', 'Rang décalé', M_DEC),
                                                err('{{eval:a+r}}n', 'Tout multiplié par n', 'Seul ce qu\'on ajoute chaque jour est répété.')])],
                  ['Du premier au $n$-ième jour, on ajoute $n-1$ fois ${{r}}$.', '$u_n={{a}}+(n-1)\\times{{r}}={{eval:a-r}}+{{r}}n$.'],
                  'Du premier au $n$-ième jour, combien de fois a-t-elle ajouté ${{r}}$ ?', ['a != 2*r']),
        variation('Des boîtes sont empilées. La rangée du bas compte ${{a}}$ boîtes, et chaque rangée en compte ${{r}}$ de moins que celle du dessous. On note $u_n$ le nombre de boîtes de la $n$-ième rangée en partant du bas : $u_1={{a}}$.' + UN,
                  [var('a', '40..70'), var('r', '2..5')],
                  [case('{{eval:a+r}}-{{r}}n', [err('{{a}}-{{r}}n', 'Rang décalé', M_DEC),
                                                err('{{eval:a-r}}+{{r}}n', 'Hausse au lieu d\'une baisse', 'Le nombre de boîtes diminue quand on monte.')])],
                  ['De la première à la $n$-ième rangée, on retire $n-1$ fois ${{r}}$.', '$u_n={{a}}-(n-1)\\times{{r}}={{eval:a+r}}-{{r}}n$.'],
                  'De la première à la $n$-ième rangée, combien de fois retire-t-on ${{r}}$ ?')],
       [{'a': 20, 'r': 5}, {'a': 50, 'r': 3}], [spec('forme non réduite', 0, ['20+(n-1)\\times5'], 'correct', {'a': 20, 'r': 5})], delay=75)
RR = '\n\nRelation de récurrence : $u_{n+1}=?\\times u_n+?$'
M_PART = 'Tu as pris la part qui change, pas ce que devient le total.'
modele('O6c-situation-pourcentage', 'Traduire une situation par une relation de récurrence', 'Pourcentage, puis ajout ou retrait.', '1SPE-375',
       [variation('Une forêt compte ${{f}}\\,000$ arbres. Chaque année, on coupe ${{p}}\\,\\%$ des arbres, puis on en plante ${{a}}$. On note $u_n$ le nombre d\'arbres au bout de $n$ années.' + RR,
                  [var('f', '2..5'), var('p', '4..20'), var('a', '100|150|200|250')],
                  [case('{{eval:1-p/100;d}}', [err('{{eval:p/100;d}}', 'Part coupée', M_PART), err('{{eval:1+p/100;d}}', 'Hausse au lieu d\'une baisse', 'Couper des arbres fait baisser leur nombre.')]),
                   case('{{a}}', [err('{{eval:-a}}', 'Signe', 'Planter des arbres augmente leur nombre.')])],
                  ['Couper ${{p}}\\,\\%$ des arbres revient à en garder ${{eval:100-p}}\\,\\%$ : on multiplie par ${{eval:1-p/100;d}}$.', '$u_{n+1}={{eval:1-p/100;d}}\\times u_n+{{a}}$.'],
                  'Quel pourcentage des arbres reste-t-il après la coupe ?'),
        variation('Une ruche compte ${{f}}\\,000$ abeilles. Chaque mois, leur nombre augmente de ${{p}}\\,\\%$, puis ${{a}}$ abeilles quittent la ruche. On note $u_n$ le nombre d\'abeilles au bout de $n$ mois.' + RR,
                  [var('f', '10|20|30'), var('p', '4..20'), var('a', '300|500|800')],
                  [case('{{eval:1+p/100;d}}', [err('{{eval:p/100;d}}', 'Part ajoutée', M_PART), err('{{eval:1-p/100;d}}', 'Baisse au lieu d\'une hausse', 'Le nombre d\'abeilles augmente : on multiplie par un nombre plus grand que $1$.')]),
                   case('{{eval:-a}}', [err('{{a}}', 'Signe', 'Des abeilles s\'en vont : leur nombre diminue.')])],
                  ['Augmenter de ${{p}}\\,\\%$ revient à multiplier par ${{eval:1+p/100;d}}$.', '$u_{n+1}={{eval:1+p/100;d}}\\times u_n-{{a}}$.'],
                  'Augmenter de ${{p}}\\,\\%$, c\'est multiplier par quel nombre ?')],
       [{'f': 3, 'p': 15, 'a': 200}, {'f': 20, 'p': 8, 'a': 500}], delay=75)

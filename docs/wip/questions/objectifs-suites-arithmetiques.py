"""Écrit les 16 modèles neufs des objectifs « Suites arithmétiques » (14 à 20) des suites de 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-suites-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-suites-arithmetiques.py scripts/questions/1spe-objectifs-suites-arithmetiques
"""
import sys

from objectifs_suites_commun import case, cocher, distinctes, err, groupe, sens, spec, suite, var, variation

AR = 'Suites > Suites arithmétiques'
DEF, TERME, SOMME = AR + ' > définition', AR + ' > terme général', AR + ' > somme des termes'
modele = groupe(sys.argv[1], AR)
LA = 'La suite $(u_n)$ est arithmétique'
N = '\n\nEn fonction de $n$ : $u_n=?$'

# --- Objectif 14 : reconnaître --------------------------------------------------------------------
C14 = 'Coche les suites arithmétiques.'
H14 = 'Une suite est arithmétique quand on ajoute toujours le même nombre pour passer d\'un terme au suivant.'
A, B, C = var('a', '2..9'), var('b', '2..9'), var('c', '2..5')
modele('O14a-reconnaitre-formules', 'Reconnaître les suites arithmétiques : cas 1', 'Formules explicites.', '1SPE-213',
       [cocher(C14, ['$u_n={{a}}-{{b}}n$', '$u_n=\\dfrac{n}{ {{c}} }+{{a}}$', '$u_n=n^2+{{b}}$', '$u_n={{a}}\\times{{c}}^n$', '$u_n=\\dfrac{ {{b}} }{n+1}$'],
               [('Carré', 'Avec $n^2$, l\'écart entre deux termes change.'), ('Suite géométrique', 'Ici, on multiplie toujours par le même nombre.'),
                ('n au dénominateur', 'Avec $n$ au dénominateur, l\'écart entre deux termes change.')], [A, B, C],
               ['$u_n={{a}}-{{b}}n$ et $u_n=\\dfrac{n}{ {{c}} }+{{a}}$ sont de la forme $u_0+nr$, avec $r=-{{b}}$ et $r=\\dfrac{1}{ {{c}} }$.', 'Pour les autres, l\'écart entre deux termes qui se suivent change.'], H14),
        cocher(C14, ['$u_n=(n+{{a}})^2-n^2$', '$u_n=\\dfrac{ {{b}}n+1}{ {{c}} }$', '$u_n=n(n+{{a}})$', '$u_n={{b}}+(-1)^n$', '$u_n={{c}}^n-{{a}}$'],
               [('Produit', 'Développe : il reste un terme en $n^2$.'), ('Alternance', 'Les termes montent et descendent tour à tour.'), ('Puissance', 'Calcule trois termes : l\'écart change.')], [A, B, C],
               ['$(n+{{a}})^2-n^2={{eval:2*a}}n+{{eval:a^2}}$ : raison ${{eval:2*a}}$.', '$\\dfrac{ {{b}}n+1}{ {{c}} }=\\dfrac{ {{b}} }{ {{c}} }n+\\dfrac{1}{ {{c}} }$ : raison ${{eval:b/c}}$.', 'Pour les autres, l\'écart entre deux termes qui se suivent change.'], H14, ['b != c'])],
       [{'a': 7, 'b': 3, 'c': 2}] * 2, noeud=DEF, delay=60)
modele('O14b-reconnaitre-recurrences', 'Reconnaître les suites arithmétiques : cas 2', 'Relations de récurrence.', '1SPE-213',
       [cocher(C14, ['$u_0={{b}}$ et $u_{n+1}=u_n-{{a}}$', '$u_0={{a}}$ et $u_{n+1}-u_n=\\dfrac{1}{ {{c}} }$', '$u_0={{a}}$ et $u_{n+1}=u_n+n$', '$u_0={{b}}$ et $u_{n+1}={{c}}u_n$', '$u_0={{b}}$ et $u_{n+1}={{c}}u_n+{{a}}$'],
               [('Ajout variable', 'Le nombre ajouté, $n$, change à chaque étape.'), ('Suite géométrique', 'Ici, on multiplie : l\'écart entre deux termes change.'), ('Multiplication et ajout', 'Le terme est aussi multiplié : l\'écart change.')], [A, B, C],
               ['$u_{n+1}=u_n-{{a}}$ : raison $-{{a}}$. $u_{n+1}-u_n=\\dfrac{1}{ {{c}} }$ : raison $\\dfrac{1}{ {{c}} }$.', 'Dans les autres, ce qu\'on ajoute au terme change à chaque étape.'], H14, ['a != b']),
        cocher(C14, ['$u_0={{a}}$ et $u_n=u_{n+1}+{{b}}$', '$u_0={{b}}$ et $u_{n+1}=\\dfrac{ {{c}}u_n+{{a}} }{ {{c}} }$', '$u_0={{b}}$ et $u_{n+1}={{a}}-u_n$', '$u_0={{a}}$ et $u_{n+1}=u_n+{{c}}^n$', '$u_0={{b}}$ et $u_{n+1}=\\dfrac{u_n}{ {{c}} }$'],
               [('Signe devant le terme', 'On retranche $u_n$ : calcule les premiers termes.'), ('Ajout variable', 'Le nombre ajouté change à chaque étape.'), ('Division', 'Ici, on divise : l\'écart entre deux termes change.')], [A, B, C],
               ['$u_{n+1}=u_n-{{b}}$ : raison $-{{b}}$.', '$\\dfrac{ {{c}}u_n+{{a}} }{ {{c}} }=u_n+\\dfrac{ {{a}} }{ {{c}} }$ : raison ${{eval:a/c}}$.', 'Dans les autres, l\'écart entre deux termes change.'], H14, ['a != 2*b', 'a != c'])],
       [{'a': 7, 'b': 3, 'c': 2}] * 2, noeud=DEF, delay=60)
L14 = 'Voici les quatre premiers termes de cinq suites. Coche celles qui peuvent être arithmétiques.'


def liste(*termes):
    return ' ; '.join(f'${t}$' for t in termes)


modele('O14c-reconnaitre-listes', 'Reconnaître les suites arithmétiques : cas 3', 'Listes de premiers termes.', '1SPE-213',
       [cocher(L14, [liste('{{a}}', '{{eval:a-r}}', '{{eval:a-2*r}}', '{{eval:a-3*r}}'), liste('{{b}}', '{{b}}{,}5', '{{eval:b+1}}', '{{eval:b+1}}{,}5'),
                     liste('{{b}}', '{{eval:2*b}}', '{{eval:4*b}}', '{{eval:8*b}}'), liste('{{a}}', '{{eval:a+1}}', '{{eval:a+4}}', '{{eval:a+9}}'), liste('{{a}}', '{{eval:a+r}}', '{{a}}', '{{eval:a+r}}')],
               [('Suite géométrique', 'On double à chaque fois : l\'écart change.'), ('Écarts qui grandissent', 'Calcule tous les écarts, pas seulement le premier.'), ('Alternance', 'On ajoute, puis on retranche : l\'écart change de signe.')],
               [var('a', '1..12'), var('b', '2..9'), var('r', '3..8')],
               ['De ${{a}}$ à ${{eval:a-3*r}}$, on ajoute $-{{r}}$ à chaque fois. De ${{b}}$ à ${{eval:b+1}}{,}5$, on ajoute $0{,}5$ à chaque fois.', 'Dans les autres, l\'écart entre deux termes qui se suivent change.'], 'Calcule les trois écarts de chaque liste.')],
       [{'a': 5, 'b': 3, 'r': 4}], noeud=DEF, delay=60)

# --- Objectif 15 : raison ------------------------------------------------------------------------------
R = '\n\nSa raison est $?$.'
U0 = 'C\'est un terme, pas la raison : la raison est le nombre qui multiplie $n$.'
modele('O15a-raison-formule', 'Trouver la raison d\'une suite arithmétique', 'Par la formule explicite.', '1SPE-228',
       [variation(LA + ' et $u_n={{b}}{{r;+}}n$ pour tout entier naturel $n$.' + R, [var('b', '1..12;±'), var('r', '2..9;±')],
                  [case('{{r}}', [err('{{b}}', 'Premier terme', U0), err('{{eval:-r}}', 'Signe', 'Garde le signe du nombre qui multiplie $n$.'), err('{{eval:b+r}}', 'Deuxième terme', U0)])],
                  ['La formule est de la forme $u_0+nr$ : la raison est ${{r}}$.'], 'De combien change $u_n$ quand $n$ augmente de $1$ ?', distinctes('r', 'b', '-r', 'b+r')),
        variation(LA + ' et $u_n=\\dfrac{ {{r}}n{{b;+}} }{ {{k}} }$ pour tout entier naturel $n$.' + R, [var('r', '2..9;±'), var('b', '1..12;±'), var('k', '2..5')],
                  [dict(case('{{eval:r/k}}', [err('{{r}}', 'Dénominateur oublié', 'Tout est divisé par ${{k}}$, la raison aussi.'), err('{{eval:b/k}}', 'Premier terme', U0)]), acceptDecimal=True)],
                  ['$u_n=\\dfrac{ {{r}} }{ {{k}} }n{{if:b>0|+|-}}\\dfrac{ {{eval:abs(b)}} }{ {{k}} }$ : la raison est ${{eval:r/k}}$.'], 'De combien change $u_n$ quand $n$ augmente de $1$ ?', ['gcd(abs(r),k) == 1', 'r != b']),
        variation(LA + ' et $u_n={{b}}{{r;+}}(n-1)$ pour tout entier naturel $n$.' + R, [var('b', '1..12;±'), var('r', '2..9;±')],
                  [case('{{r}}', [err('{{b}}', 'Terme', U0), err('{{eval:b-r}}', 'Premier terme', U0), err('{{eval:-r}}', 'Signe', 'Garde le signe du nombre qui multiplie $n$.')])],
                  ['$u_n={{eval:b-r}}{{r;+}}n$ : la raison est ${{r}}$.'], 'De combien change $u_n$ quand $n$ augmente de $1$ ?', distinctes('r', 'b', '-r', 'b-r'))],
       [{'b': 7, 'r': -3}, {'r': 5, 'b': -4, 'k': 3}, {'b': 7, 'r': -3}], delay=45)

# --- Objectif 16 : terme général ---------------------------------------------------------------------------
H16 = 'De $u_%s$ à $u_n$, combien de fois ajoute-t-on la raison ?'
RAN = 'Vérifie ta formule avec le terme donné.'
RI = var('r', '2..9;±')
modele('O16a-terme-general-u0', 'Écrire le terme général d\'une suite arithmétique : cas 1', 'Premier terme et récurrence.', '1SPE-224',
       [variation('La suite $(u_n)$ est définie par $u_0={{a}}$ et, pour tout entier naturel $n$, $u_{n+1}=u_n{{r;+}}$.' + N, [var('a', '1..12;±'), RI],
                  [case('{{a}}{{r;+}}n', [err('{{r}}{{a;+}}n', 'Nombres échangés', 'C\'est la raison qui multiplie $n$.'), err('{{a}}{{r;+}}(n+1)', 'Rang décalé', RAN), err('{{a}}{{r;+}}', 'n oublié', 'On ajoute la raison $n$ fois.')])],
                  ['La suite est arithmétique de premier terme $u_0={{a}}$ et de raison ${{r}}$.', '$u_n=u_0+nr={{a}}{{r;+}}n$.'], H16 % '0', ['a != r', 'a+r != 0'])],
       [{'a': 7, 'r': -3}], noeud=TERME, delay=45)
E16 = [err('{{c}}{{r;+}}n', 'Rang oublié', RAN), err('{{eval:c+p*r}}{{r;+}}n', 'Signe du décalage', RAN)]
modele('O16b-terme-general-rang-p', 'Écrire le terme général d\'une suite arithmétique : cas 2', 'Un terme de rang p et la raison.', '1SPE-224',
       [variation(LA + ' de raison ${{r}}$, et $u_{ {{p}} }={{c}}$.' + N, [RI, var('p', '1..9'), var('c', '1..20;±')], [case('{{eval:c-p*r}}{{r;+}}n', E16)],
                  ['$u_n=u_{ {{p}} }+(n-{{p}})r={{c}}{{r;+}}(n-{{p}})$.', '$u_n={{eval:c-p*r}}{{r;+}}n$.'], H16 % '{ {{p}} }', ['c-p*r != 0', 'c+p*r != 0'])],
       [{'r': -3, 'p': 4, 'c': 5}], [spec('forme non développée', 0, ['5-3(n-4)'], 'correct', {'r': -3, 'p': 4, 'c': 5})], noeud=TERME, delay=60)
modele('O16c-terme-general-deux-termes', 'Écrire le terme général d\'une suite arithmétique : cas 3', 'Deux termes.', '1SPE-224',
       [variation(LA + ', avec $u_{ {{p}} }={{c}}$ et $u_{ {{m}} }={{f}}$.' + N, [RI, var('p', '1..6'), var('d', '2..5'), var('m', 'eval:p+d'), var('c', '1..20;±'), var('f', 'eval:c+d*r')],
                  [case('{{eval:c-p*r}}{{r;+}}n', [E16[0], err('{{eval:c-p*d*r}}{{eval:d*r;+}}n', 'Écart pris pour la raison', 'L\'écart entre les deux termes compte ${{d}}$ fois la raison.')])],
                  ['$r=\\dfrac{ {{f}}-{{c;()}} }{ {{m}}-{{p}} }={{r}}$.', '$u_n={{c}}{{r;+}}(n-{{p}})={{eval:c-p*r}}{{r;+}}n$.'], 'Trouve d\'abord la raison : combien de fois l\'ajoute-t-on entre les deux termes ?', ['c-p*r != 0', 'c-p*d*r != 0', 'f != 0'])],
       [{'r': -3, 'p': 4, 'd': 2, 'c': 5}], noeud=TERME, delay=90)

# --- Objectif 17 : n'importe quel terme --------------------------------------------------------------------------
modele('O17a-terme-rang-plus-petit', 'Calculer un terme d\'une suite arithmétique : cas 1', 'Rang plus petit que celui du terme donné.', '1SPE-224',
       [variation(LA + ' de raison ${{r}}$, et $u_{ {{m}} }={{c}}$.\n\n$u_{ {{p}} }=?$', [RI, var('p', '1..9'), var('d', '4..12'), var('m', 'eval:p+d'), var('c', '1..30;±')],
                  [case('{{eval:c-d*r}}', [err('{{eval:c+d*r}}', 'Sens', 'Le rang diminue : on retranche la raison à chaque pas.'), err('{{eval:c-(d-1)*r}}', 'Un pas oublié', 'Compte les pas : c\'est la différence des deux rangs.'),
                                           err('{{eval:c-r}}', 'Un seul pas', 'Il y a plusieurs pas entre les deux rangs.')])],
                  ['$u_{ {{p}} }=u_{ {{m}} }+({{p}}-{{m}})r={{c}}-{{d}}\\times{{r;()}}={{eval:c-d*r}}$.'], 'Combien de pas y a-t-il entre les deux rangs, et dans quel sens ?')],
       [{'r': -3, 'p': 4, 'd': 6, 'c': 5}], noeud=TERME, delay=60)
modele('O17b-terme-sans-la-raison', 'Calculer un terme d\'une suite arithmétique : cas 2', 'Deux termes donnés, sans la raison.', '1SPE-224',
       [variation(LA + ', avec $u_{ {{p}} }={{c}}$ et $u_{ {{m}} }={{f}}$.\n\n$u_{ {{k}} }=?$',
                  [RI, var('p', '1..6'), var('d', '2..5'), var('g', '3..9'), var('m', 'eval:p+d'), var('k', 'eval:m+g'), var('c', '1..20;±'), var('f', 'eval:c+d*r')],
                  [case('{{eval:f+g*r}}', [err('{{eval:f+g*d*r}}', 'Écart pris pour la raison', 'L\'écart entre les deux termes compte ${{d}}$ fois la raison.'), err('{{eval:f+d*r}}', 'Écart ajouté une fois', 'Trouve la raison, puis compte les pas jusqu\'au rang ${{k}}$.'),
                                           err('{{eval:f+(g-1)*r}}', 'Un pas oublié', 'Compte les pas : c\'est la différence des deux rangs.')])],
                  ['$r=\\dfrac{ {{f}}-{{c;()}} }{ {{m}}-{{p}} }={{r}}$.', '$u_{ {{k}} }=u_{ {{m}} }+{{g}}r={{f}}+{{g}}\\times{{r;()}}={{eval:f+g*r}}$.'], 'Trouve d\'abord la raison.', ['f != 0', 'g != d', 'g != d+1'])],
       [{'r': -3, 'p': 4, 'd': 2, 'g': 5, 'c': 5}], noeud=TERME, delay=90)

# --- Objectif 18 : sens de variation -----------------------------------------------------------------------------------
M18 = {0: 'La raison est négative : on retranche à chaque pas.', 1: 'La raison est positive : on ajoute à chaque pas, même en partant d\'un nombre négatif.', 2: 'La raison garde toujours le même signe : le sens ne change pas.'}
H18 = 'C\'est le signe de la raison qui décide, pas celui du premier terme.'
modele('O18a-sens-signes-contraires', 'Trouver le sens de variation d\'une suite arithmétique : cas 1', 'Premier terme et raison de signes contraires.', '1SPE-228',
       [sens(LA + ', de premier terme $u_0=-{{a}}$ et de raison ${{r}}$.', 0, M18, [var('a', '20..90'), var('r', '2..9')], ['La raison ${{r}}$ est positive : la suite est croissante.'], H18),
        sens(LA + ', de premier terme $u_0={{a}}$ et de raison $-{{r}}$.', 1, M18, [var('a', '20..90'), var('r', '2..9')], ['La raison $-{{r}}$ est négative : la suite est décroissante.'], H18)],
       [{'a': 40, 'r': 3}] * 2, delay=30)
modele('O18b-sens-formule', 'Trouver le sens de variation d\'une suite arithmétique : cas 2', 'Formule b − an ou −b + an.', '1SPE-228',
       [sens(suite('{{b}}-{{a}}n'), 1, M18, [var('a', '2..9'), var('b', '10..90')], ['La suite est arithmétique de raison $-{{a}}$, négative : elle est décroissante.'], 'Quelle est la raison de cette suite ?'),
        sens(suite('-{{b}}+{{a}}n'), 0, M18, [var('a', '2..9'), var('b', '10..90')], ['La suite est arithmétique de raison ${{a}}$, positive : elle est croissante.'], 'Quelle est la raison de cette suite ?')],
       [{'a': 3, 'b': 40}] * 2, delay=30)

# --- Objectif 19 : fonction affine -----------------------------------------------------------------------------------------
UR = '\n\nSon premier terme est $u_0=?$ et sa raison est $?$.'
RA = [var('r', '2..9;±'), var('b', '1..12;±')]
SW1, SW2 = 'Le premier terme est l\'image de $0$.', 'La raison est le coefficient directeur de la droite.'
modele('O19a-de-la-droite-a-la-suite', 'Passer d\'une droite à une suite arithmétique', 'Fonction affine → u₀ et r.', '1SPE-372',
       [variation('Les points qui représentent la suite $(u_n)$ sont sur la droite d\'équation $y={{b}}{{r;+}}x$.' + UR, RA,
                  [case('{{b}}', [err('{{r}}', 'Raison', SW1), err('{{eval:b+r}}', 'u₁', SW1)]), case('{{r}}', [err('{{b}}', 'Premier terme', SW2), err('{{eval:-r}}', 'Signe', SW2)])],
                  ['Le point d\'abscisse $0$ a pour ordonnée ${{b}}$ : $u_0={{b}}$.', 'Quand $n$ augmente de $1$, $u_n$ varie de ${{r}}$ : la raison est ${{r}}$.'], 'Le terme $u_n$ est l\'ordonnée du point d\'abscisse $n$.', ['b != r', 'b+r != 0']),
        variation('Pour tout entier naturel $n$, $u_n=f(n)$, avec $f(x)={{k}}(x{{c;+}})$.\n\nLa suite $(u_n)$ est arithmétique.' + UR, [var('k', '2..6;±'), var('c', '1..6;±')],
                  [case('{{eval:k*c}}', [err('{{c}}', 'Parenthèse non développée', SW1), err('{{k}}', 'Raison', SW1)]), case('{{k}}', [err('{{eval:k*c}}', 'Premier terme', SW2), err('{{c}}', 'Nombre de la parenthèse', SW2)])],
                  ['$f(x)={{k}}x{{eval:k*c;+}}$.', '$u_0=f(0)={{eval:k*c}}$ et la raison est ${{k}}$.'], 'Calcule $f(0)$ et $f(1)$.', ['c != 1', 'c != k'])],
       [{'r': -3, 'b': 7}, {'k': 3, 'c': -2}], delay=45)
YY = '\n\nLes points qui la représentent sont sur la droite d\'équation $y=?$.'
LIB = {'pattern': 'u'}
modele('O19b-de-la-suite-a-la-droite', 'Passer d\'une suite arithmétique à une droite', 'u₀ ou u₁, et r → équation.', '1SPE-372',
       [variation(LA + ', de premier terme $u_0={{b}}$ et de raison ${{r}}$.' + YY, RA, [case('{{r}}x{{b;+}}', [err('{{b}}x{{r;+}}', 'Nombres échangés', SW2), err('{{r}}x{{eval:b+r;+}}', 'Décalage', 'Le point d\'abscisse $0$ a pour ordonnée $u_0$.')], LIB)],
                  ['$u_n={{b}}{{r;+}}n$ : le point d\'abscisse $n$ est sur la droite d\'équation $y={{r}}x{{b;+}}$.'], 'La raison donne le coefficient directeur. Que donne $u_0$ ?', ['b != r', 'b+r != 0']),
        variation(LA + ' de raison ${{r}}$, avec $u_1={{c}}$.' + YY, [var('r', '2..9;±'), var('c', '1..12;±')], [case('{{r}}x{{eval:c-r;+}}', [err('{{r}}x{{c;+}}', 'u₁ pris pour u₀', 'C\'est $u_1$ qui est donné : trouve d\'abord $u_0$.'), err('{{c}}x{{r;+}}', 'Nombres échangés', SW2)], LIB)],
                  ['$u_0=u_1-r={{eval:c-r}}$.', 'La droite a pour équation $y={{r}}x{{eval:c-r;+}}$.'], 'Trouve d\'abord $u_0$.', ['c != r'])],
       [{'r': -3, 'b': 7}, {'r': 4, 'c': 9}], delay=45)

# --- Objectif 20 : sommes -----------------------------------------------------------------------------------------------------
H20 = 'Combien y a-t-il de termes ? Quels sont le premier et le dernier ?'
DEMI = 'N\'oublie pas de diviser par $2$.'
modele('O20a-somme-depuis-u0', 'Calculer une somme de termes d\'une suite arithmétique : cas 1', 'De u₀ à uₙ.', '1SPE-226',
       [variation(LA + ', de premier terme $u_0={{a}}$ et de raison ${{r}}$.\n\n$u_0+u_1+\\cdots+u_{ {{n}} }=?$', [var('a', '1..12;±'), var('r', '2..5;±'), var('n', '9..20'), var('z', 'eval:a+n*r')],
                  [case('{{eval:(n+1)*(a+z)/2}}', [err('{{eval:n*(a+z)/2}}', 'Un terme oublié', 'De $u_0$ à $u_{ {{n}} }$, il y a ${{eval:n+1}}$ termes.'), err('{{eval:(n+1)*(a+z)}}', 'Moitié oubliée', DEMI)])],
                  ['Il y a ${{eval:n+1}}$ termes, et $u_{ {{n}} }={{a}}+{{n}}\\times{{r;()}}={{z}}$.', '$S={{eval:n+1}}\\times\\dfrac{ {{a}}{{z;+}} }{2}={{eval:(n+1)*(a+z)/2}}$.'], H20, ['a+z != 0', 'z != 0'])],
       [{'a': 5, 'r': 3, 'n': 10}], noeud=SOMME, delay=90)
modele('O20b-somme-entre-deux-rangs', 'Calculer une somme de termes d\'une suite arithmétique : cas 2', 'De uₚ à uₘ.', '1SPE-226',
       [variation(LA + ', de premier terme $u_0={{a}}$ et de raison ${{r}}$.\n\n$u_{ {{p}} }+u_{ {{eval:p+1}} }+\\cdots+u_{ {{m}} }=?$',
                  [var('a', '1..12;±'), var('r', '2..5;±'), var('p', '3..9'), var('k', '8..15'), var('m', 'eval:p+k-1'), var('y', 'eval:a+p*r'), var('z', 'eval:a+m*r')],
                  [case('{{eval:k*(y+z)/2}}', [err('{{eval:(k-1)*(y+z)/2}}', 'Un terme oublié', 'De $u_{ {{p}} }$ à $u_{ {{m}} }$, il y a ${{k}}$ termes : compte aussi le premier.'), err('{{eval:k*(y+z)}}', 'Moitié oubliée', DEMI),
                                              err('{{eval:(m+1)*(a+z)/2}}', 'Somme depuis u₀', 'La somme commence à $u_{ {{p}} }$, pas à $u_0$.')])],
                  ['Il y a ${{m}}-{{p}}+1={{k}}$ termes, $u_{ {{p}} }={{y}}$ et $u_{ {{m}} }={{z}}$.', '$S={{k}}\\times\\dfrac{ {{y}}{{z;+}} }{2}={{eval:k*(y+z)/2}}$.'], H20,
                  ['y+z != 0', 'z != 0', 'y != 0', 'k*(y+z) != (m+1)*(a+z)', '(k-1)*(y+z) != (m+1)*(a+z)', '2*k*(y+z) != (m+1)*(a+z)'])],
       [{'a': 5, 'r': 3, 'p': 4, 'k': 10}], noeud=SOMME, delay=120, level=2)
modele('O20c-somme-ecrite', 'Calculer une somme de termes d\'une suite arithmétique : cas 3', 'Somme écrite avec ses termes.', '1SPE-226',
       [variation('$${{a}}+{{eval:a+r}}+{{eval:a+2*r}}+\\cdots+{{z}}=?$$\n\n(On ajoute toujours ${{r}}$ pour passer d\'un terme au suivant.)', [var('a', '1..12'), var('r', '3..9'), var('k', '10..25'), var('z', 'eval:a+(k-1)*r')],
                  [case('{{eval:k*(a+z)/2}}', [err('{{eval:(k-1)*(a+z)/2}}', 'Un terme oublié', 'Compte les termes : il y en a un de plus que de pas.'), err('{{eval:k*(a+z)}}', 'Moitié oubliée', DEMI)])],
                  ['De ${{a}}$ à ${{z}}$, il y a $\\dfrac{ {{z}}-{{a}} }{ {{r}} }={{eval:k-1}}$ pas, donc ${{k}}$ termes.', '$S={{k}}\\times\\dfrac{ {{a}}+{{z}} }{2}={{eval:k*(a+z)/2}}$.'], 'Combien de fois ajoute-t-on ${{r}}$ pour aller de ${{a}}$ à ${{z}}$ ?')],
       [{'a': 5, 'r': 3, 'k': 20}], noeud=SOMME, delay=90)

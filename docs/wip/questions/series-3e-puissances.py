"""Écrit les 18 modèles neufs du chantier series-3e-puissances (3e, « Écrire l'infiniment grand
et petit : les puissances ») dans scripts/questions/3-series-puissances/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-3e-puissances-progress.md, section
« Lot des modèles : phase 0 », groupes A à G.

Formes (comme le lot series-tspe-denombrement) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; case choix mélangée, la bonne
  proposition écrite en premier (index 0) ; vrai/faux en `melanger: non` (Vrai = 0, Faux = 1).
  Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche, jamais de calcul, ou étapes à ranger (```ranger,
  `signe: aucun`, ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Application (A1) : case, 10⁻ⁿ ↔ écriture décimale.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement = nœud du point (arbre en prod, 2026-12-13) : 3-004 → « définition », 3-005 → « produit
de puissances », 3-052 → « quotient de puissances », 3-006 et 3-007 → « notation scientifique ».

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues recopiés sous la forme que donne
`question:specs`.

Usage : python3 docs/wip/questions/series-3e-puissances.py scripts/questions/3-series-puissances
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    if violations:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['3'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [],
            'conditions': conditions or [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    return {'statement': enonce, 'variables': variables or [], 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct'),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect')]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect'))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Ordre affiché des étapes à ranger, relevé par ranger-attendus.ts (None = pas encore relevé)
ORDRES = {
    'M2': ['3', '0', '1', '2'],
    'M5': ['2', '0', '1'],
}

N_DEF = 'Nombres et calculs > Puissances : sens et écritures > définition'
N_PROD = 'Nombres et calculs > Puissances : calculs > produit de puissances'
N_QUO = 'Nombres et calculs > Puissances : calculs > quotient de puissances'
N_SCI = 'Nombres et calculs > Puissances : sens et écritures > notation scientifique'
PRIM = r'\textcolor{{{color:primary.0}}}'


# =============================================================================================
# A. Exposants négatifs · Cours, 3-004
# =============================================================================================

# C1 — carte « exposant négatif »
VERSO_C1 = [
    r'Pour un nombre $a\neq0$ et un entier positif $n$ : $a^{-n}=\dfrac{1}{a^n}$. Par exemple'
    r' $2^{-3}=\dfrac{1}{2^3}=\dfrac{1}{8}$.',
    r'$a^{0}=1$, et $a^{-1}=\dfrac{1}{a}$ est l\'**inverse** de $a$.',
    r'Un exposant négatif ne rend pas le nombre négatif : $2^{-3}$ est positif.',
    r'Puissances de $10$ : $10^{-n}=0{,}0\ldots01$, avec $n$ zéros en comptant celui des unités.'
    r' $10^{-3}=0{,}001$.']
ajouter('C1-cours-carte-exposant-negatif', modele(
    'Cours : puissance d\'exposant négatif', N_DEF, '3-004', 1,
    [carte_v('Que vaut $a^{-n}$ ? Et $a^{0}$, $a^{-1}$ ?', VERSO_C1,
             'Pense à l\'inverse.'),
     carte_v('Comment écrire $10^{-3}$ en écriture décimale ? $2^{-3}$ est-il négatif ?', VERSO_C1,
             'Un exposant négatif donne un inverse.')],
    [], 'Carte de cours : a⁻ⁿ = 1/aⁿ, a⁰ = 1, a⁻¹ inverse de a, 10⁻ⁿ en écriture décimale',
    cours=True, carte=True))

# C2 — vrai ou faux, exposants négatifs
H_C2 = 'Reviens à la définition : $a^{-n}=\\dfrac{1}{a^n}$.'
ajouter('C2-cours-vrai-faux-exposant-negatif', modele(
    'Cours : vrai ou faux sur les exposants négatifs', N_DEF, '3-004', 1,
    [vrai_faux(r'${{a}}^{-{{n}}}$ est un nombre négatif.', False,
               [r'${{a}}^{-{{n}}}=\dfrac{1}{ {{a}}^{ {{n}} } }$ : c\'est un quotient de deux nombres'
                r' positifs, il est positif.',
                r'Un exposant négatif donne un inverse, pas un nombre négatif.'], H_C2,
               [var('a', '2..9'), var('n', '2..5')]),
     vrai_faux(r'${{a}}^{0}=0$', False,
               [r'Pour tout nombre $a\neq0$, $a^{0}=1$.',
                r'Donc ${{a}}^{0}=1$, et non $0$.'], 'Que vaut $a^{0}$ ?',
               [var('a', '2..15')]),
     vrai_faux(r'$10^{-{{n}}}={{eval:10^(-n);d}}$', True,
               [r'$10^{-{{n}}}=\dfrac{1}{10^{ {{n}} }}=\dfrac{1}{ {{eval:10^n}} }$.',
                r'Soit ${{eval:10^(-n);d}}$ : le chiffre $1$ est à la ${{n}}$e place après la'
                r' virgule.'], 'Écris $10^{-n}$ sous la forme d\'une fraction.',
               [var('n', '2..5')]),
     vrai_faux(r'${{a}}^{-1}$ est l\'inverse de ${{a}}$.', True,
               [r'${{a}}^{-1}=\dfrac{1}{ {{a}} }$.',
                r'Et ${{a}}\times\dfrac{1}{ {{a}} }=1$ : c\'est bien l\'inverse de ${{a}}$.'], H_C2,
               [var('a', '2..15')])],
    specs_vf(0, False, {'a': 2, 'n': 3}) + specs_vf(1, False, {'a': 5})
    + specs_vf(2, True, {'n': 2}) + specs_vf(3, True, {'a': 7}),
    'Vrai ou faux : a⁻ⁿ n\'est pas négatif, a⁰ = 1, 10⁻ⁿ en écriture décimale, a⁻¹ est l\'inverse'
    ' de a', cours=True, delay=20))

# C3 — 10⁻ⁿ et 4⁻²
H_C3 = 'Un exposant négatif donne un inverse : $a^{-n}=\\dfrac{1}{a^n}$.'
ajouter('C3-cours-valeur-d-une-puissance-negative', modele(
    'Cours : la valeur d\'une puissance d\'exposant négatif', N_DEF, '3-004', 1,
    [choix(r'$10^{-{{n}}}$ est égal à :',
           r'${{eval:10^(-n);d}}$',
           [r'$-{{eval:10^n}}$', r'${{eval:10^(-n-1);d}}$', r'$-{{eval:10*n}}$'],
           [r'$10^{-{{n}}}=\dfrac{1}{10^{ {{n}} }}=\dfrac{1}{ {{eval:10^n}} }'
            r'=' + PRIM + r'{ {{eval:10^(-n);d}} }$.',
            r'Le nombre est positif ; il a ${{n}}$ zéros en comptant celui des unités.'], H_C3,
           [var('n', '2..4')]),
     choix(r'$4^{-2}$ est égal à :',
           r'$\dfrac{1}{16}$',
           [r'$-16$', r'$-8$', r'$\dfrac{1}{8}$'],
           [r'$4^{-2}=\dfrac{1}{4^2}=' + PRIM + r'{\dfrac{1}{16}}$.',
            r'L\'exposant ne multiplie pas la base : $4^2=4\times4=16$, et non $8$.'], H_C3)],
    specs_choix(0, '0,0…01', ['−10ⁿ', 'un zéro de trop', '−10n'], {'n': 3})
    + specs_choix(1, '1/16', ['−16', '−8', '1/8']),
    'Choisir la valeur de 10⁻ⁿ et de 4⁻² (pièges : nombre négatif, un zéro de trop, base ×'
    ' exposant)', cours=True, delay=30))


# =============================================================================================
# B. Exposants négatifs / puissances de 10 · Application, 3-004
# =============================================================================================

M_A1_SIGNE = 'Un exposant négatif ne rend pas le nombre négatif : il donne un nombre entre 0 et 1.'
M_A1_ZERO = ('Compte les zéros : $10^{-n}$ s\'écrit avec $n$ zéros, en comptant celui des'
             ' unités.')
M_A1_OUBLI = 'Le nombre est plus petit que $1$ : l\'exposant de $10$ est négatif.'
ajouter('A1-puissance-de-10-d-exposant-negatif', modele(
    'Puissances de 10 d\'exposant négatif et écriture décimale', N_DEF, '3-004', 2,
    [variation(r'Écris ce nombre en écriture décimale.' '\n\n' r'$$10^{-{{n}}}=?$$',
               [{'expectedAnswer': '{{eval:10^(-n);d}}',
                 'expectedErrors': [
                     erreur('-{{eval:10^n}}', M_A1_SIGNE, 'Nombre négatif'),
                     erreur('{{eval:10^(-n-1);d}}', M_A1_ZERO, 'Un zéro de trop'),
                     erreur('{{eval:10^(-n+1);d}}', M_A1_ZERO, 'Un zéro de moins')]}],
               [r'$10^{-{{n}}}=\dfrac{1}{10^{ {{n}} }}=\dfrac{1}{ {{eval:10^n}} }$.',
                r'Donc $10^{-{{n}}}=' + PRIM + r'{ {{eval:10^(-n);d}} }$ : le chiffre $1$ est à la'
                r' ${{n}}$e place après la virgule.'],
               'Écris $10^{-n}$ sous la forme d\'une fraction.',
               [var('n', '2..6')]),
     variation(r'Écris ce nombre sous la forme d\'une puissance de $10$.' '\n\n'
               r'$${{eval:10^(-n);d}}=?$$',
               [{'expectedAnswer': '10^{-{{n}}}',
                 'expectedErrors': [
                     erreur('10^{ {{n}} }', M_A1_OUBLI, 'Signe oublié'),
                     erreur('10^{-{{eval:n-1}}}', M_A1_ZERO, 'Zéro des unités oublié')]}],
               [r'${{eval:10^(-n);d}}=\dfrac{1}{ {{eval:10^n}} }=\dfrac{1}{10^{ {{n}} }}$.',
                r'Donc ${{eval:10^(-n);d}}=' + PRIM + r'{10^{-{{n}}}}$.'],
               'Écris ce nombre sous la forme d\'une fraction de dénominateur $10$, $100$, $1\\,000$…',
               [var('n', '2..6')])],
    [spec('v0 : 10⁻³ = 0,001', 0, '0{,}001', 'correct', {'n': 3}),
     spec('Erreur : nombre négatif', 0, '-1\\,000', 'incorrect', {'n': 3}, M_A1_SIGNE),
     spec('Erreur : un zéro de trop', 0, '0{,}0001', 'incorrect', {'n': 3}, M_A1_ZERO),
     spec('Erreur : un zéro de moins', 0, '0{,}01', 'incorrect', {'n': 3}, M_A1_ZERO),
     spec('v1 : 0,0001 = 10⁻⁴', 1, '10^{-4}', 'correct', {'n': 4}),
     spec('Erreur : signe oublié', 1, '10^{4}', 'incorrect', {'n': 4}, M_A1_OUBLI),
     spec('Erreur : zéro des unités oublié', 1, '10^{-3}', 'incorrect', {'n': 4}, M_A1_ZERO)],
    'Passer de 10⁻ⁿ à l\'écriture décimale, et de 0,0…01 à une puissance de 10', delay=45))


# =============================================================================================
# C. Calculer avec des puissances · Cours, 3-005 et 3-052
# =============================================================================================

# C4 — carte « règles de calcul »
VERSO_C4 = [
    r'Pour un nombre $a\neq0$ et des entiers relatifs $m$ et $n$ :',
    r'$a^{m}\times a^{n}=a^{m+n}$ : on **ajoute** les exposants. $2^{5}\times2^{-3}=2^{2}$.',
    r'$\dfrac{a^{m}}{a^{n}}=a^{m-n}$ : on **soustrait** les exposants. $\dfrac{7^{8}}{7^{3}}=7^{5}$.',
    r'$a^{n}\times b^{n}=(a\times b)^{n}$ : même exposant, on multiplie les bases.'
    r' $2^{4}\times5^{4}=10^{4}$.',
    r'Il n\'y a **pas de règle** pour une somme : $2^{3}+2^{4}=8+16=24$, et non $2^{7}$.']
ajouter('C4-cours-carte-regles-de-calcul', modele(
    'Cours : les règles de calcul sur les puissances', N_PROD, '3-005', 1,
    [carte_v('Comment écrire $a^{m}\\times a^{n}$ et $\\dfrac{a^{m}}{a^{n}}$ sous la forme d\'une'
             ' seule puissance ?', VERSO_C4, 'Compte les facteurs égaux à $a$.'),
     carte_v('Que vaut $a^{n}\\times b^{n}$ ? Y a-t-il une règle pour $a^{m}+a^{n}$ ?', VERSO_C4,
             'Écris les produits en entier.')],
    [], 'Carte de cours : produit et quotient de puissances d\'un même nombre, produit de'
    ' puissances de même exposant, pas de règle pour une somme', cours=True, carte=True))

# C5 — choix, la bonne règle
H_C5 = 'Écris les puissances comme des produits et compte les facteurs.'
ajouter('C5-cours-choisir-la-bonne-puissance', modele(
    'Cours : le produit ou le quotient de deux puissances', N_PROD, '3-005', 1,
    [choix(r'$a^{ {{m}} }\times a^{ {{n}} }$ est égal à :',
           r'$a^{ {{eval:m+n}} }$',
           [r'$a^{ {{eval:m*n}} }$', r'$2a^{ {{eval:m+n}} }$', r'$(2a)^{ {{eval:m+n}} }$'],
           [r'${{m}}$ facteurs $a$, puis ${{n}}$ facteurs $a$ : ${{m}}+{{n}}={{eval:m+n}}$'
            r' facteurs.',
            r'$a^{ {{m}} }\times a^{ {{n}} }=' + PRIM + r'{a^{ {{eval:m+n}} }}$ : on ajoute les'
            r' exposants.'], H_C5,
           [var('m', '2..6'), var('n', '3..7')], ['m*n!=m+n']),
     choix(r'$\dfrac{a^{ {{m}} }}{a^{ {{n}} }}$ est égal à :',
           r'$a^{ {{eval:m-n}} }$',
           [r'$a^{ {{eval:m+n}} }$', r'$1^{ {{eval:m-n}} }$', r'$a^{ {{eval:m*n}} }$'],
           [r'On simplifie ${{n}}$ facteurs $a$ en haut et en bas : il en reste'
            r' ${{m}}-{{n}}={{eval:m-n}}$.',
            r'$\dfrac{a^{ {{m}} }}{a^{ {{n}} }}=' + PRIM + r'{a^{ {{eval:m-n}} }}$ : on soustrait'
            r' les exposants.'], H_C5,
           [var('m', '7..9'), var('n', '2..5')]),
     choix(r'${{p}}^{ {{n}} }\times{{q}}^{ {{n}} }$ est égal à :',
           r'${{eval:p*q}}^{ {{n}} }$',
           [r'${{eval:p*q}}^{ {{eval:2*n}} }$', r'${{eval:p+q}}^{ {{n}} }$',
            r'${{eval:p*q}}^{ {{eval:n*n}} }$'],
           [r'Même exposant : on regroupe les facteurs deux par deux,'
            r' ${{p}}\times{{q}}={{eval:p*q}}$.',
            r'${{p}}^{ {{n}} }\times{{q}}^{ {{n}} }=({{p}}\times{{q}})^{ {{n}} }'
            r'=' + PRIM + r'{ {{eval:p*q}}^{ {{n}} }}$.'], H_C5,
           [var('p', '2|3'), var('q', '5|7'), var('n', '3..5')])],
    specs_choix(0, 'a^(m+n)', ['a^(mn)', '2a^(m+n)', '(2a)^(m+n)'], {'m': 3, 'n': 4})
    + specs_choix(1, 'a^(m−n)', ['a^(m+n)', '1^(m−n)', 'a^(mn)'], {'m': 9, 'n': 3})
    + specs_choix(2, '(pq)^n', ['(pq)^2n', '(p+q)^n', '(pq)^(n²)'], {'p': 2, 'q': 5, 'n': 3}),
    'Choisir le résultat de aᵐ × aⁿ, aᵐ / aⁿ et pⁿ × qⁿ (pièges : exposants multipliés, base'
    ' doublée, bases ajoutées)', cours=True, delay=30))

# C6 — vrai ou faux, pièges classiques
H_C6 = 'Les règles ne valent que pour un produit ou un quotient, avec la même base ou le même exposant.'
ajouter('C6-cours-vrai-faux-regles-de-calcul', modele(
    'Cours : vrai ou faux sur les règles de calcul des puissances', N_QUO, '3-052', 1,
    [vrai_faux(r'$2^{3}\times3^{2}=6^{5}$', False,
               [r'Les bases sont différentes et les exposants aussi : aucune règle ne s\'applique.',
                r'$2^{3}\times3^{2}=8\times9=72$, alors que $6^{5}=7\,776$.'], H_C6),
     vrai_faux(r'$2^{3}+2^{4}=2^{7}$', False,
               [r'Il n\'y a pas de règle pour une somme de puissances.',
                r'$2^{3}+2^{4}=8+16=24$, alors que $2^{7}=128$.'], H_C6),
     vrai_faux(r'$\dfrac{5^{6}}{5^{2}}=5^{3}$', False,
               [r'Pour un quotient, on soustrait les exposants : $6-2=4$.',
                r'$\dfrac{5^{6}}{5^{2}}=5^{4}$ : on ne divise pas les exposants.'], H_C6),
     vrai_faux(r'$3^{4}\times3^{-4}=1$', True,
               [r'On ajoute les exposants : $3^{4}\times3^{-4}=3^{4+(-4)}=3^{0}$.',
                r'Et $3^{0}=1$ : $3^{-4}$ est l\'inverse de $3^{4}$.'], H_C6)],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : 2³ × 3² ≠ 6⁵, 2³ + 2⁴ ≠ 2⁷, 5⁶ / 5² ≠ 5³, 3⁴ × 3⁻⁴ = 1', cours=True,
    delay=30))


# =============================================================================================
# D. Calculer avec des puissances · Méthodes, 3-005 et 3-052
# =============================================================================================

# M1 — quelle règle
R_AJ = 'ajouter les exposants'
R_SO = 'soustraire les exposants'
R_BA = 'multiplier les bases et garder l\'exposant'
R_AU = 'aucune règle : calculer chaque puissance, puis faire l\'opération'
H_M1 = 'Regarde l\'opération (produit, quotient, somme), puis les bases et les exposants.'


def m1(expr, bonne, autres, steps):
    return choix(r'Pour calculer ' + expr + r', quelle démarche faut-il suivre ?', bonne, autres,
                 steps, H_M1)


ajouter('M1-methode-quelle-regle-utiliser', modele(
    'Méthode : quelle règle de calcul utiliser', N_PROD, '3-005', 2,
    [m1(r'$2^{5}\times2^{-3}$', R_AJ, [R_SO, R_BA, R_AU],
        [r'C\'est un produit de deux puissances du même nombre $2$.',
         r'On ajoute les exposants : $2^{5+(-3)}=2^{2}$.']),
     m1(r'$\dfrac{7^{8}}{7^{3}}$', R_SO, [R_AJ, R_BA, R_AU],
        [r'C\'est un quotient de deux puissances du même nombre $7$.',
         r'On soustrait les exposants : $7^{8-3}=7^{5}$.']),
     m1(r'$2^{4}\times5^{4}$', R_BA, [R_AJ, R_SO, R_AU],
        [r'C\'est un produit de deux puissances de même exposant $4$.',
         r'On multiplie les bases : $(2\times5)^{4}=10^{4}$.']),
     m1(r'$2^{3}+2^{5}$', R_AU, [R_AJ, R_SO, R_BA],
        [r'C\'est une **somme** : aucune règle ne s\'applique.',
         r'$2^{3}+2^{5}=8+32=40$.'])],
    specs_choix(0, 'ajouter', ['soustraire', 'bases', 'aucune'])
    + specs_choix(1, 'soustraire', ['ajouter', 'bases', 'aucune'])
    + specs_choix(2, 'bases', ['ajouter', 'soustraire', 'aucune'])
    + specs_choix(3, 'aucune', ['ajouter', 'soustraire', 'bases']),
    'Choisir la règle : produit (ajouter les exposants), quotient (soustraire), même exposant'
    ' (multiplier les bases), somme (aucune règle)', cours=True, delay=45))

# M2 — étapes à ranger
ETAPES_M2 = [r'Au numérateur : $3^{5}\times3^{-2}=3^{5+(-2)}=3^{3}$',
             r'Le quotient : $\dfrac{3^{3}}{3^{4}}=3^{3-4}$',
             r'Le résultat : $3^{-1}$',
             r'Soit $\dfrac{1}{3}$, l\'inverse de $3$']
ajouter('M2-methode-ranger-une-seule-puissance', modele(
    'Méthode : écrire un calcul de puissances sous une seule puissance, étape par étape', N_QUO,
    '3-052', 2,
    [ranger(r'On veut écrire $\dfrac{3^{5}\times3^{-2}}{3^{4}}$ sous la forme d\'une seule'
            r' puissance de $3$. Remets les étapes dans l\'ordre.', ETAPES_M2,
            [r'On commence par le produit du numérateur : on ajoute les exposants.',
             r'Puis le quotient : on soustrait les exposants. $\dfrac{3^{5}\times3^{-2}}{3^{4}}='
             + PRIM + r'{3^{-1}}$.'],
            'Commence par ce qui est écrit au numérateur.')],
    specs_ranger(0, ORDRES['M2']) if ORDRES['M2'] else [],
    'Étapes à ranger : produit au numérateur, puis quotient, résultat 3⁻¹', cours=True, delay=60))

# M3 — 2⁷ × 5⁷ sans calculatrice
H_M3 = 'Les deux puissances ont le même exposant.'
ajouter('M3-methode-regrouper-meme-exposant', modele(
    'Méthode : calculer un produit de puissances de même exposant sans calculatrice', N_PROD,
    '3-005', 2,
    [choix(r'On veut calculer $2^{7}\times5^{7}$ sans calculatrice. Par quoi commencer ?',
           r'regrouper : $2^{7}\times5^{7}=(2\times5)^{7}=10^{7}$',
           [r'calculer $2^{7}$, puis $5^{7}$, puis multiplier',
            r'ajouter les exposants : $10^{14}$',
            r'multiplier les bases et les exposants : $10^{49}$'],
           [r'Même exposant : on regroupe les facteurs deux par deux, $2\times5=10$.',
            r'$2^{7}\times5^{7}=' + PRIM + r'{10^{7}}=10\,000\,000$, sans aucun calcul long.'],
           H_M3),
     choix(r'On veut calculer $4^{3}\times25^{3}$ sans calculatrice. Par quoi commencer ?',
           r'regrouper : $4^{3}\times25^{3}=(4\times25)^{3}=100^{3}$',
           [r'calculer $4^{3}$, puis $25^{3}$, puis multiplier',
            r'ajouter les exposants : $100^{6}$',
            r'multiplier les bases et les exposants : $100^{9}$'],
           [r'Même exposant : on regroupe, $4\times25=100$.',
            r'$4^{3}\times25^{3}=' + PRIM + r'{100^{3}}=10^{6}=1\,000\,000$.'], H_M3)],
    specs_choix(0, 'regrouper', ['calculer chaque', 'ajouter', 'multiplier tout'])
    + specs_choix(1, 'regrouper', ['calculer chaque', 'ajouter', 'multiplier tout']),
    'Calculer pⁿ × qⁿ sans calculatrice : regrouper en (p × q)ⁿ', cours=True, delay=45))


# =============================================================================================
# E. Notation scientifique · Cours, 3-006
# =============================================================================================

# C7 — carte « notation scientifique »
VERSO_C7 = [
    r'La **notation scientifique** d\'un nombre positif est l\'écriture $a\times10^{n}$, où'
    r' $1\leqslant a<10$ (un seul chiffre, non nul, avant la virgule) et $n$ est un entier relatif.',
    r'$3\,200=3{,}2\times10^{3}$ et $0{,}0045=4{,}5\times10^{-3}$.',
    r'Un nombre plus grand que $10$ a un exposant positif ; un nombre plus petit que $1$, un'
    r' exposant négatif.',
    r'$32\times10^{4}$ et $0{,}5\times10^{3}$ ne sont pas des notations scientifiques.']
ajouter('C7-cours-carte-notation-scientifique', modele(
    'Cours : la notation scientifique', N_SCI, '3-006', 1,
    [carte_v('Qu\'est-ce que la notation scientifique d\'un nombre ? Donne celle de $3\\,200$.',
             VERSO_C7, 'Combien de chiffres avant la virgule ?'),
     carte_v('Écris $0{,}0045$ en notation scientifique. Quel est le signe de l\'exposant ?',
             VERSO_C7, 'Le nombre est-il plus petit que $1$ ?')],
    [], 'Carte de cours : a × 10ⁿ avec 1 ⩽ a < 10, exemples, signe de l\'exposant', cours=True,
    carte=True))

# C8 — vrai ou faux, est-ce une notation scientifique ?
H_C8 = 'Dans $a\\times10^{n}$, le nombre $a$ doit vérifier $1\\leqslant a<10$.'
ajouter('C8-cours-vrai-faux-notation-scientifique', modele(
    'Cours : reconnaître une notation scientifique', N_SCI, '3-006', 1,
    [vrai_faux(r'${{a}}\times10^{ {{n}} }$ est une notation scientifique.', False,
               [r'${{a}}$ n\'est pas compris entre $1$ et $10$ : il a deux chiffres avant la'
                r' virgule.',
                r'${{a}}\times10^{ {{n}} }={{eval:a/10;d}}\times10^{ {{eval:n+1}} }$.'], H_C8,
               [var('a', '12..98!m(10)'), var('n', '2..6')]),
     vrai_faux(r'$0{,}{{a}}\times10^{ {{n}} }$ est une notation scientifique.', False,
               [r'$0{,}{{a}}$ est plus petit que $1$ : ce n\'est pas une notation scientifique.',
                r'$0{,}{{a}}\times10^{ {{n}} }={{a}}\times10^{ {{eval:n-1}} }$.'], H_C8,
               [var('a', '2..9'), var('n', '3..6')]),
     vrai_faux(r'${{a}}{,}{{b}}\times10^{-{{n}}}$ est une notation scientifique.', True,
               [r'$1\leqslant{{a}}{,}{{b}}<10$ et $-{{n}}$ est un entier relatif.',
                r'C\'est bien une notation scientifique, d\'un nombre plus petit que $1$.'], H_C8,
               [var('a', '1..9'), var('b', '1..9'), var('n', '2..8')]),
     vrai_faux(r'$1\times10^{ {{n}} }$ est une notation scientifique.', True,
               [r'$a=1$ est permis : $1\leqslant1<10$.',
                r'$1\times10^{ {{n}} }$ est la notation scientifique de $10^{ {{n}} }$.'], H_C8,
               [var('n', '3..9')])],
    specs_vf(0, False, {'a': 32, 'n': 4}) + specs_vf(1, False, {'a': 5, 'n': 3})
    + specs_vf(2, True, {'a': 7, 'b': 1, 'n': 6}) + specs_vf(3, True, {'n': 5}),
    'Vrai ou faux : 32 × 10⁴ et 0,5 × 10³ ne sont pas des notations scientifiques, 7,1 × 10⁻⁶ et'
    ' 1 × 10⁵ en sont', cours=True, delay=30))

# C9 — signe de l'exposant
H_C9 = 'Compare le nombre à $1$ et à $10$.'
ajouter('C9-cours-signe-de-l-exposant', modele(
    'Cours : le signe de l\'exposant en notation scientifique', N_SCI, '3-006', 1,
    [choix(r'En notation scientifique, $0{,}000\,3$ s\'écrit avec un exposant :',
           'négatif', ['positif', 'nul', 'qui dépend du chiffre $3$'],
           [r'$0{,}000\,3$ est plus petit que $1$ : il faut diviser $3$ par $10$ plusieurs fois.',
            r'$0{,}000\,3=3\times10^{-4}$ : exposant $' + PRIM + r'{\text{négatif}}$.'], H_C9),
     choix(r'En notation scientifique, $52\,000$ s\'écrit avec un exposant :',
           'positif', ['négatif', 'nul', 'qui dépend du chiffre $5$'],
           [r'$52\,000$ est plus grand que $10$ : il faut multiplier $5{,}2$ par $10$ plusieurs'
            r' fois.',
            r'$52\,000=5{,}2\times10^{4}$ : exposant $' + PRIM + r'{\text{positif}}$.'], H_C9)],
    specs_choix(0, 'négatif', ['positif', 'nul', 'dépend']) + specs_choix(1, 'positif', ['négatif', 'nul', 'dépend']),
    'Le signe de l\'exposant : négatif pour un nombre plus petit que 1, positif pour un nombre plus'
    ' grand que 10', cours=True, delay=20))


# =============================================================================================
# F. Notation scientifique · Méthodes, 3-006
# =============================================================================================

H_M4 = 'Commence par écrire le nombre devant la puissance de $10$ en notation scientifique.'
ajouter('M4-methode-presque-notation-scientifique', modele(
    'Méthode : mettre en notation scientifique un nombre déjà écrit avec une puissance de 10',
    N_SCI, '3-006', 2,
    [choix(r'On veut écrire $45\times10^{3}$ en notation scientifique. Par quoi commencer ?',
           r'écrire $45=4{,}5\times10^{1}$, puis ajouter les exposants',
           [r'déplacer la virgule et garder l\'exposant : $4{,}5\times10^{3}$',
            r'écrire $45\,000$ et s\'arrêter',
            r'diviser l\'exposant par $10$'],
           [r'$45$ n\'est pas entre $1$ et $10$ : $45=4{,}5\times10^{1}$.',
            r'$45\times10^{3}=4{,}5\times10^{1}\times10^{3}=' + PRIM + r'{4{,}5\times10^{4}}$.'],
           H_M4),
     choix(r'On veut écrire $0{,}6\times10^{-2}$ en notation scientifique. Par quoi commencer ?',
           r'écrire $0{,}6=6\times10^{-1}$, puis ajouter les exposants',
           [r'déplacer la virgule et garder l\'exposant : $6\times10^{-2}$',
            r'écrire $0{,}006$ et s\'arrêter',
            r'changer le signe de l\'exposant : $6\times10^{2}$'],
           [r'$0{,}6$ est plus petit que $1$ : $0{,}6=6\times10^{-1}$.',
            r'$0{,}6\times10^{-2}=6\times10^{-1}\times10^{-2}=' + PRIM + r'{6\times10^{-3}}$.'],
           H_M4)],
    specs_choix(0, 'décomposer 45', ['garder l\'exposant', '45 000', 'diviser'])
    + specs_choix(1, 'décomposer 0,6', ['garder l\'exposant', '0,006', 'changer le signe']),
    'a × 10ⁿ avec a hors de [1 ; 10[ : écrire a en notation scientifique, puis ajouter les'
    ' exposants', cours=True, delay=45))

ETAPES_M5 = [r'$0{,}036=3{,}6\times10^{-2}$',
             r'$0{,}036\times10^{5}=3{,}6\times10^{-2}\times10^{5}=3{,}6\times10^{-2+5}$',
             r'$0{,}036\times10^{5}=3{,}6\times10^{3}$']
ajouter('M5-methode-ranger-notation-scientifique', modele(
    'Méthode : écrire 0,036 × 10⁵ en notation scientifique, étape par étape', N_SCI, '3-006', 2,
    [ranger(r'On veut écrire $0{,}036\times10^{5}$ en notation scientifique. Remets les étapes'
            r' dans l\'ordre.', ETAPES_M5,
            [r'On écrit d\'abord $0{,}036$ en notation scientifique.',
             r'Puis on ajoute les exposants : $0{,}036\times10^{5}=' + PRIM
             + r'{3{,}6\times10^{3}}$.'],
            'Le nombre devant $10^{5}$ n\'est pas entre $1$ et $10$ : commence par lui.')],
    specs_ranger(0, ORDRES['M5']) if ORDRES['M5'] else [],
    'Étapes à ranger : 0,036 = 3,6 × 10⁻², ajouter les exposants, 3,6 × 10³', cours=True,
    delay=45))

H_M6 = 'L\'exposant dit l\'ordre de grandeur du nombre.'
ajouter('M6-methode-comparer-en-notation-scientifique', modele(
    'Méthode : comparer deux nombres en notation scientifique', N_SCI, '3-006', 2,
    [choix(r'On veut comparer $3{,}2\times10^{5}$ et $9{,}8\times10^{4}$. Par quoi commencer ?',
           r'comparer les exposants de $10$, puis les nombres devant si les exposants sont égaux',
           [r'comparer d\'abord les nombres devant : $3{,}2$ et $9{,}8$',
            r'compter les chiffres écrits',
            r'le nombre le plus long à écrire est le plus grand'],
           [r'$10^{5}$ est dix fois plus grand que $10^{4}$ : $3{,}2\times10^{5}=320\,000$ et'
            r' $9{,}8\times10^{4}=98\,000$.',
            r'Donc $' + PRIM + r'{3{,}2\times10^{5}>9{,}8\times10^{4}}$ : l\'exposant décide'
            r' d\'abord.'], H_M6)],
    specs_choix(0, 'exposants d\'abord', ['nombres devant', 'chiffres', 'plus long']),
    'Comparer en notation scientifique : les exposants d\'abord, puis les nombres devant',
    cours=True, delay=45))


# =============================================================================================
# G. Problèmes et notation scientifique · Méthodes, 3-007
# =============================================================================================

H_M7 = 'Demande-toi : on répète une quantité (produit) ou on compare, on partage (quotient) ?'
ajouter('M7-methode-quelle-operation-notation-scientifique', modele(
    'Méthode : quelle opération pour un problème en notation scientifique', N_SCI, '3-007', 2,
    [choix(r'Une molécule d\'eau a une masse de $3\times10^{-26}$ kg. Quel calcul donne la masse'
           r' de $5\times10^{6}$ molécules d\'eau ?',
           r'$(5\times10^{6})\times(3\times10^{-26})$',
           [r'$\dfrac{3\times10^{-26}}{5\times10^{6}}$', r'$5\times10^{6}+3\times10^{-26}$',
            r'$\dfrac{5\times10^{6}}{3\times10^{-26}}$'],
           [r'On répète $5\times10^{6}$ fois la même masse : c\'est un produit.',
            r'$(5\times10^{6})\times(3\times10^{-26})=15\times10^{-20}=1{,}5\times10^{-19}$ kg.'],
           H_M7),
     choix(r'Un proton a une masse de $1{,}67\times10^{-27}$ kg et un électron de'
           r' $9{,}11\times10^{-31}$ kg. Quel calcul dit combien de fois le proton est plus lourd'
           r' que l\'électron ?',
           r'$\dfrac{1{,}67\times10^{-27}}{9{,}11\times10^{-31}}$',
           [r'$\dfrac{9{,}11\times10^{-31}}{1{,}67\times10^{-27}}$',
            r'$1{,}67\times10^{-27}-9{,}11\times10^{-31}$',
            r'$(1{,}67\times10^{-27})\times(9{,}11\times10^{-31})$'],
           [r'« Combien de fois plus lourd » : on divise la plus grande masse par la plus petite.',
            r'$\dfrac{1{,}67\times10^{-27}}{9{,}11\times10^{-31}}\approx1\,833$ : le proton est'
            r' environ $1\,800$ fois plus lourd.'], H_M7),
     choix(r'La lumière parcourt $3\times10^{5}$ km par seconde. Le Soleil est à'
           r' $1{,}5\times10^{8}$ km de la Terre. Quel calcul donne le temps, en secondes, mis par'
           r' sa lumière pour arriver jusqu\'à nous ?',
           r'$\dfrac{1{,}5\times10^{8}}{3\times10^{5}}$',
           [r'$\dfrac{3\times10^{5}}{1{,}5\times10^{8}}$',
            r'$(1{,}5\times10^{8})\times(3\times10^{5})$',
            r'$1{,}5\times10^{8}-3\times10^{5}$'],
           [r'Temps $=\dfrac{\text{distance}}{\text{vitesse}}$, avec la même unité de longueur'
            r' (ici le km).',
            r'$\dfrac{1{,}5\times10^{8}}{3\times10^{5}}=0{,}5\times10^{3}=500$ s, soit environ'
            r' $8$ minutes.'], 'Combien de fois parcourt-elle $3\\times10^{5}$ km pour arriver ?')],
    specs_choix(0, 'produit', ['quotient inversé', 'somme', 'quotient'])
    + specs_choix(1, 'quotient', ['quotient inversé', 'différence', 'produit'])
    + specs_choix(2, 'distance ÷ vitesse', ['vitesse ÷ distance', 'produit', 'différence']),
    'Choisir l\'opération : masse de N objets (produit), combien de fois plus (quotient), temps ='
    ' distance ÷ vitesse', cours=True, delay=45))

H_M8 = 'Les deux grandeurs sont-elles exprimées dans la même unité ?'
ajouter('M8-methode-meme-unite-avant-de-calculer', modele(
    'Méthode : la même unité avant de calculer', N_SCI, '3-007', 2,
    [choix(r'La lumière parcourt $3\times10^{5}$ km par seconde. Une sonde est à $6\times10^{11}$ m'
           r' de la Terre. On cherche le temps mis par un signal lumineux pour l\'atteindre. Avant'
           r' de calculer, que faut-il faire ?',
           r'écrire les deux longueurs dans la même unité',
           [r'diviser tout de suite $6\times10^{11}$ par $3\times10^{5}$',
            r'arrondir les deux nombres', r'ajouter les exposants $11$ et $5$'],
           [r'Une distance est en mètres, l\'autre en kilomètres : $6\times10^{11}$ m'
            r' $=6\times10^{8}$ km.',
            r'Alors $\dfrac{6\times10^{8}}{3\times10^{5}}=2\times10^{3}$ : le signal met'
            r' $2\,000$ s.'], H_M8),
     choix(r'Une clé USB a une capacité de $6{,}4\times10^{1}$ Go. Une vidéo occupe'
           r' $8\times10^{2}$ Mo. On cherche le nombre de vidéos qu\'on peut y mettre. Avant de'
           r' calculer, que faut-il faire ?',
           r'écrire les deux capacités dans la même unité',
           [r'diviser tout de suite $6{,}4\times10^{1}$ par $8\times10^{2}$',
            r'arrondir les deux nombres', r'soustraire les exposants $2$ et $1$'],
           [r'Une capacité est en gigaoctets, l\'autre en mégaoctets : $1$ Go $=10^{3}$ Mo, donc'
            r' $6{,}4\times10^{1}$ Go $=6{,}4\times10^{4}$ Mo.',
            r'Alors $\dfrac{6{,}4\times10^{4}}{8\times10^{2}}=0{,}8\times10^{2}=80$ vidéos.'],
           H_M8)],
    specs_choix(0, 'même unité', ['diviser tout de suite', 'arrondir', 'ajouter'])
    + specs_choix(1, 'même unité', ['diviser tout de suite', 'arrondir', 'soustraire']),
    'Avant de calculer : écrire les grandeurs dans la même unité (m et km, Go et Mo)', cours=True,
    delay=45))


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_barre(m)
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    # Garder l'id écrit en tête par create-questions --publier, s'il existe
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)

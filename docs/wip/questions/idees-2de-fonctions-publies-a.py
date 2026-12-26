"""Ajoute les variations validées (fiches V1 à V8 de la phase 0) à neuf modèles publiés, exportés de
prod dans scripts/questions/idees-2de-fonctions-publies/ (chantier idees-2de-fonctions).

Phase 0 du 2026-11-29 (validée par David) :
- V1 → 9723b1e4 « Ensemble de définition d'un quotient » : k/(x² − a²), (ax + b)/(x² + c),
  polynôme de degré 2 ou 3.
- V2 → 345beb60 « Lire l'ensemble de définition sur une courbe » : courbe qui part d'un disque plein
  et file au bord droit (`sur [a ; 50]` : la borne hors fenêtre n'a pas de disque) ; deux branches de
  1/(x − a) + c, asymptote x = a en pointillés (`asymptotes:`).
- V3 → 37f39db3 « Antécédents par la fonction carré » : x² + c = k, ∅ / {0} / {−r ; r} tirés à
  égalité (genre t construit, pas filtré) ; x² = k, k pas carré parfait (√8 = 2√2 accepté, l2-7).
- V4 → ddc60d24 « Coordonnées d'un point de la courbe » : a/x + b, ordonnée d'un point d'abscisse
  ±p/q ; abscisse d'un point d'ordonnée y (y = b une fois sur quatre : ∅).
- V5 → bcfbf5f8 « Un point est-il sur la courbe ? » : ax² + c ou a/x + c, abscisse ±p/q ; ordonnée
  juste une fois sur deux, décalée de ±1/q sinon (Oui / Non comme les variations d'origine).
- V6 → 08c059b8 « Résoudre graphiquement x² < k » : k ∈ {2, 3, 5, 6, 7}, quatre sens, bornes ±√k.
- V7 → 17809937 « Déterminer graphiquement des antécédents » : courbe qui monte, descend, remonte
  (f = m + 2·g((x − o)/2), g(t) = t³ − 3t sur [−1,5 ; 2,1] : valeurs m + 2,25, max m + 4,
  min m − 4, m + 5,92) ; nombre de solutions de f(x) = k, 0 à 3 tirés à égalité, k à 0,75 au
  moins de chaque extremum et des bouts ; puis k hors de [min ; max] : S = ∅.
- V8 → 406fd9a8 « Résoudre graphiquement f(x) = g(x) » : deux droites sécantes ; parabole et droite
  horizontale (∅, 1 ou 2 solutions, tirés à égalité). → 7efd2e76 « … f(x) < g(x) » : deux droites
  sécantes, quatre sens.

Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ;
la migration de contenu est générée par scripts/questions/migration-contenu.ts. Seuls `variations`
et `testSpecs` changent. Une case choix ne porte pas d'erreurs prévues ; une erreur prévue qui ne
concerne qu'un genre de tirage vaut la bonne réponse sur les autres (ignorée là).

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) : le
relancer réécrit l'ajout sans le doubler.

Usage : python3 docs/wip/questions/idees-2de-fonctions-publies-a.py scripts/questions/idees-2de-fonctions-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'9723b1e4': (3, 10), '345beb60': (3, 10), '37f39db3': (3, 10), 'ddc60d24': (3, 9),
           'bcfbf5f8': (3, 8), '08c059b8': (2, 7), '17809937': (3, 11), '406fd9a8': (1, 4),
           '7efd2e76': (2, 7)}


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    expected = {'status': status}
    if violations:
        expected['constraintViolations'] = violations
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, kind=None):
    c = {'expectedAnswer': attendue}
    if kind:
        c['answerKind'] = kind
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None, defauts=None):
    v = {'statement': statement, 'variables': variables}
    if conditions:
        v['conditions'] = conditions
    if defauts is not None:
        v['blankDefaults'] = defauts
    v['blanks'] = blanks
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def coef(v):
    """Coefficient devant x : rien pour 1, « - » pour −1 (cleanCoefficients ne nettoie pas tout)."""
    return '{{if:' + v + '==1||{{if:' + v + '==-1|-|{{' + v + '}}}}}}'


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def selon(v, textes, k=0):
    """`{{if:v==0|…|{{if:v==1|…|…}}}}` : le texte numéro v."""
    if k == len(textes) - 1:
        return textes[k]
    return '{{if:' + v + '==' + str(k) + '|' + textes[k] + '|' + selon(v, textes, k + 1) + '}}'


def sel(v, valeurs):
    """Expression qui vaut valeurs[k] quand v == k (pour une variable `eval:`)."""
    return '(' + '+'.join(f'({x})*(1-min(abs(({v})-({k})),1))' for k, x in enumerate(valeurs)) + ')'


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def ajouter(court, variations, specs):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for s in specs:
        s['variationIndex'] += nv
    m['variations'] += variations
    m['testSpecs'] += specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{court} : {nv} + {len(variations)} variations, {ns} + {len(specs)} specs')


INTERDITES = 'Un quotient n\'existe que si son **dénominateur n\'est pas nul** : on cherche les valeurs interdites.'
DEF = 'On considère la fonction $f$ définie par $f(x)={F}$.\n\nDétermine l\'ensemble de définition de $f$.\n\n$\\mathcal{{D}}_f=?$'
R = '\\mathbb{R}'

# =============================================================================================
# V1 — 9723b1e4 (3 variations d'origine : indices 3, 4, 5)
# =============================================================================================

E_V1A = [
    erreur(R + '\\setminus\\{ {{a}} \\}',
           'N\'oublie pas $-{{a}}$ : $(-{{a}})^2={{eval:(a)^2}}$ aussi, il y a deux valeurs interdites.',
           'Valeur interdite négative oubliée'),
    erreur(R + '\\setminus\\{ {{eval:(a)^2}} \\}',
           '$x^2={{eval:(a)^2}}$ donne $x=-{{a}}$ ou $x={{a}}$ : il faut prendre la racine carrée.',
           'Racine carrée oubliée'),
    erreur('\\{ {{eval:-(a)}} ; {{a}} \\}',
           'Ce sont les valeurs interdites : l\'ensemble de définition est $\\mathbb{R}$ privé de ces valeurs.',
           'Valeurs interdites à la place de l\'ensemble'),
]
V1A = variation(
    DEF.format(F='\\dfrac{ {{k}} }{x^2-{{eval:(a)^2}}}'),
    [var('k', '1..9;±'), var('a', '1..9')],
    [case(R + '\\setminus\\{ {{eval:-(a)}} ; {{a}} \\}', E_V1A, 'intervalles')],
    [INTERDITES,
     '$$x^2-{{eval:(a)^2}}=0\\iff x^2={{eval:(a)^2}}\\iff x=-{{a}}\\ \\text{ou}\\ x={{a}}$$',
     'On peut aussi factoriser : $x^2-{{eval:(a)^2}}=(x-{{a}})(x+{{a}})$, nul si l\'un des facteurs est nul.',
     '$\\mathcal{D}_f=' + couleur(R + '\\setminus\\{ -{{a}} ; {{a}} \\}') + '$.'],
    'Cherche les valeurs de $x$ qui annulent le dénominateur : combien de nombres ont pour carré ${{eval:(a)^2}}$ ?',
)
S_V1A = {'k': 5, 'a': 3}
S_V1A1 = {'k': -2, 'a': 1}
SPECS_V1A = [
    spec('5/(x² − 9) → ℝ \\ {−3 ; 3}', 0, S_V1A, 'correct', ['\\mathbb{R}\\setminus\\{-3;3\\}']),
    spec('Réunion de trois intervalles', 0, S_V1A, 'correct',
         [']-\\infty;-3[\\cup]-3;3[\\cup]3;+\\infty[']),
    spec('Dans l\'autre ordre', 0, S_V1A, 'correct', ['\\mathbb{R}\\setminus\\{3;-3\\}']),
    spec('Erreur : −3 oublié', 0, S_V1A, 'incorrect', ['\\mathbb{R}\\setminus\\{3\\}'],
         'N\'oublie pas $-3$ : $\\left( -3 \\right)^2 = 9$ aussi, il y a deux valeurs interdites.'),
    spec('Erreur : ℝ \\ {9}', 0, S_V1A, 'incorrect', ['\\mathbb{R}\\setminus\\{9\\}'],
         '$x^2 = 9$ donne $x = -3$ ou $x = 3$ : il faut prendre la racine carrée.'),
    spec('Erreur : les valeurs interdites seules', 0, S_V1A, 'incorrect', ['\\{-3;3\\}'],
         'Ce sont les valeurs interdites : l\'ensemble de définition est $\\mathbb{R}$ privé de ces valeurs.'),
    spec('−2/(x² − 1) → ℝ \\ {−1 ; 1}', 0, S_V1A1, 'correct', ['\\mathbb{R}\\setminus\\{-1;1\\}']),
]

E_V1B = [
    erreur(R + '\\setminus\\{ {{eval:-(c)}} \\}',
           '$x^2+{{c}}=0$ donne $x^2=-{{c}}$, pas $x=-{{c}}$ : et un carré n\'est jamais négatif.',
           'x² = −c lu comme x = −c'),
    erreur(R + '\\setminus\\{ {{eval:-(b)/(a)}} \\}',
           'C\'est le numérateur qui s\'annule en ${{eval:-(b)/(a)}}$ ; seul le dénominateur crée des valeurs interdites.',
           'Valeur qui annule le numérateur'),
    erreur('\\varnothing',
           'Aucune valeur n\'est interdite : $f$ est définie pour tous les réels, son ensemble de définition est $\\mathbb{R}$.',
           '∅ au lieu de ℝ'),
]
V1B = variation(
    DEF.format(F='\\dfrac{ ' + coef('a') + 'x{{b;+}} }{x^2+{{c}}}'),
    [var('a', '1..5;±'), var('b', '1..9;±'), var('c', '1..9')],
    [case(R, E_V1B, 'intervalles')],
    [INTERDITES,
     'Pour tout réel $x$, $x^2\\geqslant0$, donc $x^2+{{c}}\\geqslant{{c}}>0$ : le dénominateur n\'est **jamais nul**.',
     'Il n\'y a aucune valeur interdite : $\\mathcal{D}_f=' + couleur(R) + '$.'],
    'Le dénominateur peut-il valoir $0$ ? Pense au signe d\'un carré.',
    conditions=['(b) != (a)*(c)'],
)
S_V1B = {'a': 2, 'b': -3, 'c': 4}
SPECS_V1B = [
    spec('(2x − 3)/(x² + 4) → ℝ', 1, S_V1B, 'correct', ['\\mathbb{R}']),
    spec('Intervalle ]−∞ ; +∞[', 1, S_V1B, 'correct', [']-\\infty;+\\infty[']),
    spec('Erreur : ℝ \\ {−4}', 1, S_V1B, 'incorrect', ['\\mathbb{R}\\setminus\\{-4\\}'],
         '$x^2 + 4 = 0$ donne $x^2 = -4$, pas $x = -4$ : et un carré n\'est jamais négatif.'),
    spec('Erreur : valeur du numérateur', 1, S_V1B, 'incorrect', ['\\mathbb{R}\\setminus\\{\\frac{3}{2}\\}'],
         'C\'est le numérateur qui s\'annule en $\\dfrac{3}{2}$ ; seul le dénominateur crée des valeurs interdites.'),
    spec('Erreur : ∅', 1, S_V1B, 'incorrect', ['\\varnothing'],
         'Aucune valeur n\'est interdite : $f$ est définie pour tous les réels, son ensemble de définition est $\\mathbb{R}$.'),
]

E_V1C = [
    erreur('[0;+\\infty[',
           'Il n\'y a pas de racine carrée ici : $f\\left( x \\right)$ se calcule aussi pour $x$ négatif.',
           'Confusion avec la racine carrée'),
    erreur(R + '\\setminus\\{0\\}',
           'Il n\'y a pas de quotient : $x=0$ n\'est pas interdit, $f(0)={{c}}$.',
           'Confusion avec l\'inverse'),
]
V1C = variation(
    DEF.format(F='{{if:g==0|{{a}}x^2{{b;+}}x{{c;+}}|{{a}}x^3{{b;+}}x^2{{c;+}}}}'),
    [var('g', '0|1'), var('a', '1..5;±'), var('b', '1..9;±'), var('c', '1..9;±')],
    [case(R, E_V1C, 'intervalles')],
    ['$f(x)$ est un **polynôme** : ni quotient, ni racine carrée. On peut calculer $f(x)$ pour '
     'n\'importe quel réel $x$.',
     '$\\mathcal{D}_f=' + couleur(R) + '$.'],
    'Existe-t-il une valeur de $x$ pour laquelle on ne peut pas calculer $f(x)$ ? Cherche un quotient ou une racine.',
)
S_V1C = {'g': 0, 'a': 2, 'b': -3, 'c': 5}
S_V1C3 = {'g': 1, 'a': -1, 'b': 4, 'c': -2}
SPECS_V1C = [
    spec('2x² − 3x + 5 → ℝ', 2, S_V1C, 'correct', ['\\mathbb{R}']),
    spec('Erreur : [0 ; +∞[', 2, S_V1C, 'incorrect', ['[0;+\\infty['],
         'Il n\'y a pas de racine carrée ici : $f\\left( x \\right)$ se calcule aussi pour $x$ négatif.'),
    spec('Erreur : ℝ \\ {0}', 2, S_V1C, 'incorrect', ['\\mathbb{R}\\setminus\\{0\\}'],
         'Il n\'y a pas de quotient : $x = 0$ n\'est pas interdit, $f\\left( 0 \\right) = 5$.'),
    spec('−x³ + 4x² − 2 → ℝ', 2, S_V1C3, 'correct', [']-\\infty;+\\infty[']),
]
ajouter('9723b1e4', [V1A, V1B, V1C], SPECS_V1A + SPECS_V1B + SPECS_V1C)

# =============================================================================================
# V2 — 345beb60 (3 variations d'origine : indices 3, 4)
# =============================================================================================

LIRE = ('$f$ est définie pour les abscisses des points de la courbe : on lit les abscisses de ses '
        'extrémités. Disque plein : la borne est **comprise** (crochet tourné vers le nombre) ; disque '
        'vide : elle est **exclue**.')
DISQUES = 'Un disque plein est un point de la courbe ; un disque vide est un point exclu.'

COURBE_V2A = bloc(
    'courbe',
    'x: {{eval:(a)-2}} ; 6',
    'y: {{eval:min(-1,(m)-1)}} ; {{eval:max(1,(m)+5)}}',
    'grille: 1 ; 1',
    'f(x) = {{m}}+sqrt(x-({{a}})) sur [{{a}} ; 50]   bleu',
    'taille: moyenne',
    'description: Courbe d\'une fonction f qui part d\'un disque plein d\'abscisse {{a}} et continue '
    'vers la droite au-delà du bord du repère.')
E_V2A = [
    erreur('[{{m}};+\\infty[',
           'Tu as lu les ordonnées : l\'ensemble de définition se lit sur l\'axe des abscisses.',
           'Ordonnées au lieu des abscisses'),
    erreur(']{{a}};+\\infty[',
           'Le disque en ${{a}}$ est plein : ${{a}}$ est compris, le crochet est tourné vers lui.',
           'Borne comprise exclue'),
    erreur('[{{a}};6]',
           'La courbe ne s\'arrête pas au bord du repère : elle continue sans fin, la borne de droite est $+\\infty$.',
           'Bord du repère pris pour une borne'),
]
V2A = variation(
    'La courbe $\\mathcal{C}_f$ ci-dessous représente une fonction $f$.\n\n' + COURBE_V2A
    + '\n\nLa courbe continue sans fin vers la droite, au-delà du bord du repère.\n\nSur quel ensemble '
    'la fonction $f$ est-elle définie ?\n\n' + DISQUES + '\n\n$\\mathcal{D}_f=?$',
    [var('a', '-5..2'), var('m', '-3..1')],
    [case('[{{a}};+\\infty[', E_V2A, 'intervalles')],
    [LIRE,
     'À gauche, la courbe part d\'un disque plein d\'abscisse ${{a}}$ : ${{a}}$ est compris. À droite, '
     'elle continue sans fin : la borne est $+\\infty$, toujours exclue.',
     '$\\mathcal{D}_f=' + couleur('\\left[{{a}}\\,;+\\infty\\right[') + '$.'],
    'Lis les abscisses des points de la courbe, de gauche à droite : où commence-t-elle, et '
    's\'arrête-t-elle vraiment ?',
    conditions=['m != a'],
)
S_V2A = {'a': -2, 'm': 1}
SPECS_V2A = [
    spec('Départ en −2 → [−2 ; +∞[', 0, S_V2A, 'correct', ['[-2;+\\infty[']),
    spec('Erreur : ordonnées [1 ; +∞[', 0, S_V2A, 'incorrect', ['[1;+\\infty['],
         'Tu as lu les ordonnées : l\'ensemble de définition se lit sur l\'axe des abscisses.'),
    spec('Erreur : ]−2 ; +∞[', 0, S_V2A, 'incorrect', [']-2;+\\infty['],
         'Le disque en $-2$ est plein : $-2$ est compris, le crochet est tourné vers lui.'),
    spec('Erreur : bord du repère [−2 ; 6]', 0, S_V2A, 'incorrect', ['[-2;6]'],
         'La courbe ne s\'arrête pas au bord du repère : elle continue sans fin, la borne de droite est $+\\infty$.'),
]

COURBE_V2B = bloc(
    'courbe',
    'x: {{eval:(a)-5}} ; {{eval:(a)+5}}',
    'y: {{eval:(c)-5}} ; {{eval:(c)+5}}',
    'grille: 1 ; 1',
    'f(x) = 1/(x-({{a}}))+({{c}})   bleu   nom=C_f',
    'asymptotes: x={{a}}',
    'taille: moyenne',
    'description: Courbe d\'une fonction f en deux branches, de part et d\'autre de la droite '
    'd\'équation x = {{a}} tracée en pointillés, qu\'elles ne coupent pas.')
E_V2B = [
    erreur(R,
           'La courbe n\'a aucun point d\'abscisse ${{a}}$ : ${{a}}$ n\'appartient pas à l\'ensemble de définition.',
           'Valeur exclue oubliée'),
    erreur(R + '\\setminus\\{ {{c}} \\}',
           'Tu as lu les ordonnées : l\'ensemble de définition se lit sur l\'axe des abscisses.',
           'Ordonnées au lieu des abscisses'),
    erreur(']{{a}};+\\infty[',
           'La branche de gauche compte aussi : $f$ est définie de part et d\'autre de la droite en pointillés.',
           'Une seule branche'),
]
V2B = variation(
    'La courbe $\\mathcal{C}_f$ ci-dessous représente une fonction $f$.\n\n' + COURBE_V2B
    + '\n\nLa courbe ne coupe jamais la droite en pointillés, d\'équation $x={{a}}$ ; ses deux branches '
    'continuent sans fin.\n\nSur quel ensemble la fonction $f$ est-elle définie ?\n\n$\\mathcal{D}_f=?$',
    [var('a', '-3..3'), var('c', '-3..3')],
    [case(']-\\infty;{{a}}[\\cup]{{a}};+\\infty[', E_V2B, 'intervalles')],
    ['$f$ est définie pour les abscisses des points de la courbe.',
     'La courbe a deux branches, de part et d\'autre de la droite en pointillés d\'équation $x={{a}}$, '
     'qu\'aucune ne coupe : ${{a}}$ est **exclu**. Vers la gauche et vers la droite, les branches '
     'continuent sans fin.',
     '$\\mathcal{D}_f=' + couleur('\\left]-\\infty\\,;{{a}}\\right[\\cup\\left]{{a}}\\,;+\\infty\\right[')
     + '$, c\'est-à-dire $\\mathbb{R}\\setminus\\{ {{a}} \\}$.'],
    'Quelles abscisses ont un point sur la courbe ? Regarde ce qui se passe le long de la droite en pointillés.',
    conditions=['c != a'],
)
S_V2B = {'a': 2, 'c': -1}
SPECS_V2B = [
    spec('Asymptote x = 2 → ]−∞ ; 2[ ∪ ]2 ; +∞[', 1, S_V2B, 'correct', [']-\\infty;2[\\cup]2;+\\infty[']),
    spec('Écrit ℝ \\ {2}', 1, S_V2B, 'correct', ['\\mathbb{R}\\setminus\\{2\\}']),
    spec('Erreur : ℝ', 1, S_V2B, 'incorrect', ['\\mathbb{R}'],
         'La courbe n\'a aucun point d\'abscisse $2$ : $2$ n\'appartient pas à l\'ensemble de définition.'),
    spec('Erreur : ℝ \\ {−1}', 1, S_V2B, 'incorrect', ['\\mathbb{R}\\setminus\\{-1\\}'],
         'Tu as lu les ordonnées : l\'ensemble de définition se lit sur l\'axe des abscisses.'),
    spec('Erreur : une seule branche', 1, S_V2B, 'incorrect', [']2;+\\infty['],
         'La branche de gauche compte aussi : $f$ est définie de part et d\'autre de la droite en pointillés.'),
    spec('Erreur : 2 compris', 1, S_V2B, 'incorrect', [']-\\infty;2]\\cup]2;+\\infty[']),
]
ajouter('345beb60', [V2A, V2B], SPECS_V2A + SPECS_V2B)

# =============================================================================================
# V3 — 37f39db3 (3 variations d'origine : indices 3, 4)
# =============================================================================================

SYMETRIE = ('La parabole de la fonction carré est **symétrique** par rapport à l\'axe des ordonnées : '
            '$(-a)^2=a^2$, donc si $a$ est un antécédent, $-a$ aussi. La droite $y=k$ (avec $k>0$) coupe '
            'la parabole en **deux** points symétriques.')

# genre t : 0 = ∅ (k = c − u), 1 = {0} (k = c), 2 = {−r ; r} (k = c + r²)
ANS_V3A = selon('t', ['\\varnothing', '\\{0\\}', '\\{ {{eval:-(r)}} ; {{r}} \\}'])


def sauf_v3a(t, reponse):
    """Erreur prévue du genre t ; la bonne réponse sur les autres genres (ignorée)."""
    textes = ['\\varnothing', '\\{0\\}', '\\{ {{eval:-(r)}} ; {{r}} \\}']
    textes[t] = reponse
    return selon('t', textes)


E_V3A = [
    erreur(sauf_v3a(0, '\\{ -\\sqrt{ {{u}} } ; \\sqrt{ {{u}} } \\}'),
           '$x^2={{eval:(k)-(c)}}$ n\'a pas de solution : un carré n\'est jamais négatif.',
           'Racine d\'un nombre négatif'),
    erreur(sauf_v3a(2, '\\{ {{r}} \\}'),
           '$-{{r}}$ est aussi une solution : $(-{{r}})^2={{eval:(r)^2}}$.',
           'Solution négative oubliée'),
    erreur(sauf_v3a(2, '\\{ {{eval:-(r)^2/2}} ; {{eval:(r)^2/2}} \\}'),
           'Pour résoudre $x^2={{eval:(r)^2}}$, on prend la racine carrée, on ne divise pas par $2$.',
           'Divisé par 2 au lieu de la racine'),
    erreur(sauf_v3a(1, '\\varnothing'),
           '$x^2 = 0$ a une solution : $x = 0$.',
           '∅ pour x² = 0'),
]
COURBE_V3A = bloc(
    'courbe',
    'x: -4 ; 4',
    'y: {{eval:min(0,(k),(c))-2}} ; {{eval:max(0,(k),(c))+5}}',
    'f(x) = x^2+({{c}})   bleu   nom=C_f',
    'g(x) = {{k}}   rouge   pointillé',
    'points: ' + selon('t', [' ', 'T(0 ; {{k}})', 'A({{eval:-(r)}} ; {{k}}), B({{r}} ; {{k}})']),
    'taille: moyenne',
    'description: Parabole de f et droite horizontale y = {{k}} en pointillé, ' + selon(
        't', ['qui passe sous la parabole sans la toucher.', 'qui touche la parabole en son sommet T.',
              'qui la coupe en deux points A et B symétriques par rapport à l\'axe des ordonnées.']))
V3A = variation(
    'On considère la fonction $f$ définie sur $\\mathbb{R}$ par $f(x)=x^2{{c;+}}$.\n\nDétermine les '
    'antécédents de ${{k}}$ par $f$, c\'est-à-dire résous dans $\\mathbb{R}$ l\'équation $f(x)={{k}}$. '
    'S\'il n\'y en a aucun, écris $\\varnothing$.\n\nL\'ensemble des solutions est $S=?$.',
    [var('c', '1..4;±'), var('t', '0..2'), var('u', '1..9'), var('r', '1..3'),
     var('k', 'eval:(c)+' + sel('t', ['-(u)', '0', '(r)^2']))],
    [case(ANS_V3A, E_V3A, 'intervalles')],
    ['On se ramène à la fonction carré :',
     '$$x^2{{c;+}}={{k}}\\iff x^2={{eval:(k)-(c)}}$$',
     selon('t', ['Un carré n\'est jamais négatif : $x^2={{eval:(k)-(c)}}$ n\'a **aucune solution** ; la '
                 'droite $y={{k}}$ passe sous la parabole.',
                 '$x^2=0$ a une seule solution, $x=0$ : la droite $y={{k}}$ touche la parabole en son sommet.',
                 'Les antécédents de ${{eval:(r)^2}}$ par la fonction carré sont ${{r}}$ et $-{{r}}$ (la '
                 'parabole est symétrique par rapport à l\'axe des ordonnées).']),
     COURBE_V3A,
     '$S=' + couleur(selon('t', ['\\varnothing', '\\{0\\}', '\\{ -{{r}}\\,;{{r}} \\}'])) + '$.'],
    'Ramène-toi à une équation $x^2=\\ldots$, puis regarde le signe du nombre obtenu.',
)
S_V3A0 = {'c': 2, 't': 0, 'u': 5, 'r': 1, 'k': -3}
S_V3A1 = {'c': -3, 't': 1, 'u': 1, 'r': 1, 'k': -3}
S_V3A2 = {'c': -1, 't': 2, 'u': 1, 'r': 3, 'k': 8}
SPECS_V3A = [
    spec('x² + 2 = −3 : S = ∅', 0, S_V3A0, 'correct', ['\\varnothing']),
    spec('Erreur : ±√5', 0, S_V3A0, 'incorrect', ['\\{-\\sqrt{5};\\sqrt{5}\\}'],
         '$x^2 = -5$ n\'a pas de solution : un carré n\'est jamais négatif.'),
    spec('Erreur : {0} pour ∅', 0, S_V3A0, 'incorrect', ['\\{0\\}']),
    spec('x² − 3 = −3 : S = {0}', 0, S_V3A1, 'correct', ['\\{0\\}']),
    spec('Erreur : ∅ pour x² = 0', 0, S_V3A1, 'incorrect', ['\\varnothing'], '$x^2 = 0$ a une solution : $x = 0$.'),
    spec('x² − 1 = 8 : S = {−3 ; 3}', 0, S_V3A2, 'correct', ['\\{-3;3\\}']),
    spec('Dans l\'autre ordre', 0, S_V3A2, 'correct', ['\\{3;-3\\}']),
    spec('Erreur : {3}', 0, S_V3A2, 'incorrect', ['\\{3\\}'], '$-3$ est aussi une solution : $\\left( -3 \\right)^2 = 9$.'),
    spec('Erreur : ±9/2', 0, S_V3A2, 'incorrect', ['\\{-\\frac{9}{2};\\frac{9}{2}\\}'],
         'Pour résoudre $x^2 = 9$, on prend la racine carrée, on ne divise pas par $2$.'),
]

RK = '\\sqrt{ {{k}} }'
# forme simplifiée (l2-7) : √8 = 2√2, √12 = 2√3
RKS = '{{if:k==8|2\\sqrt{2}|{{if:k==12|2\\sqrt{3}|\\sqrt{ {{k}} }}}}}'
COURBE_V3B = bloc(
    'courbe',
    'x: -4 ; 4',
    'y: -1 ; 14',
    'f(x) = x^2   bleu   nom=C_f',
    'g(x) = {{k}}   rouge   pointillé',
    'points: A(-sqrt({{k}}) ; {{k}}), B(sqrt({{k}}) ; {{k}})',
    'taille: moyenne',
    'description: Parabole de la fonction carré et droite horizontale y = {{k}} en pointillé, qui la '
    'coupe en deux points A et B symétriques par rapport à l\'axe des ordonnées.')
E_V3B = [
    erreur('\\{ ' + RK + ' \\}',
           '$-' + RK + '$ est aussi une solution : $\\left(-' + RK + '\\right)^2={{k}}$.',
           'Solution négative oubliée'),
    erreur('\\{ {{eval:-(k)/2}} ; {{eval:(k)/2}} \\}',
           'Pour résoudre $x^2={{k}}$, on prend la racine carrée, on ne divise pas par $2$.',
           'Divisé par 2 au lieu de la racine'),
    erreur('\\varnothing',
           '${{k}}$ n\'est pas le carré d\'un entier, mais il est positif : l\'équation a deux solutions.',
           '∅ quand k n\'est pas un carré parfait'),
]
V3B = variation(
    'On note $f$ la fonction carré : $f(x)=x^2$.\n\nDétermine les antécédents de ${{k}}$ par $f$, '
    'c\'est-à-dire résous dans $\\mathbb{R}$ l\'équation $x^2={{k}}$. Donne les valeurs exactes.\n\n'
    'L\'ensemble des solutions est $S=?$.',
    [var('k', '2|3|5|6|7|8|12')],
    [case('\\{ -' + RKS + ' ; ' + RKS + ' \\}', E_V3B, 'intervalles')],
    [SYMETRIE,
     '${{k}}$ n\'est pas le carré d\'un entier, mais il a une racine carrée : $\\left(' + RK
     + '\\right)^2={{k}}$. Donc $' + RK + '$ est un antécédent, et son opposé $-' + RK + '$ aussi.'
     '{{if:k==8| On peut simplifier : $\\sqrt{8}=\\sqrt{4\\times2}=2\\sqrt{2}$.|}}'
     '{{if:k==12| On peut simplifier : $\\sqrt{12}=\\sqrt{4\\times3}=2\\sqrt{3}$.|}}',
     COURBE_V3B,
     '$S=' + couleur('\\left\\{ -' + RKS + '\\,;' + RKS + ' \\right\\}') + '$.'],
    'Quels nombres ont pour carré ${{k}}$ ? Pense à la racine carrée, et à la symétrie de la parabole.',
)
SPECS_V3B = [
    spec('x² = 5 : S = {−√5 ; √5}', 1, {'k': 5}, 'correct', ['\\{-\\sqrt{5};\\sqrt{5}\\}']),
    spec('Dans l\'autre ordre', 1, {'k': 5}, 'correct', ['\\{\\sqrt{5};-\\sqrt{5}\\}']),
    spec('Erreur : {√5}', 1, {'k': 5}, 'incorrect', ['\\{\\sqrt{5}\\}'],
         '$-\\sqrt{5}$ est aussi une solution : $\\left(-\\sqrt{ 5 }\\right)^2=5$.'),
    spec('Erreur : ±5/2', 1, {'k': 5}, 'incorrect', ['\\{-\\frac{5}{2};\\frac{5}{2}\\}'],
         'Pour résoudre $x^2 = 5$, on prend la racine carrée, on ne divise pas par $2$.'),
    spec('Erreur : ∅', 1, {'k': 5}, 'incorrect', ['\\varnothing'],
         '$5$ n\'est pas le carré d\'un entier, mais il est positif : l\'équation a deux solutions.'),
    spec('Erreur : valeurs approchées', 1, {'k': 5}, 'incorrect', ['\\{-2{,}24;2{,}24\\}']),
    spec('x² = 8 : S = {−2√2 ; 2√2}', 1, {'k': 8}, 'correct', ['\\{-2\\sqrt{2};2\\sqrt{2}\\}']),
    spec('x² = 8 : {−√8 ; √8} pas simplifié', 1, {'k': 8}, 'unoptimal_form', ['\\{-\\sqrt{8};\\sqrt{8}\\}'],
         violations=['intervalForm']),
    spec('x² = 12 : {−2√3 ; 2√3}', 1, {'k': 12}, 'correct', ['\\{-2\\sqrt{3};2\\sqrt{3}\\}']),
]
ajouter('37f39db3', [V3A, V3B], SPECS_V3A + SPECS_V3B)

# =============================================================================================
# V4 — ddc60d24 (3 variations d'origine : indices 3, 4)
# =============================================================================================

# abscisse e·p/q, e = 1 − 2s (s = 1 : abscisse négative)
XA = '{{if:s==1|-|}}\\dfrac{ {{p}} }{ {{q}} }'
INVERSE_A = '\\dfrac{ {{a}} }{x}{{b;+}}'
DEF_INVERSE = ('On considère la fonction $f$ définie sur $\\mathbb{R}\\setminus\\{0\\}$ par $f(x)='
               + INVERSE_A + '$, et sa courbe représentative $\\mathcal{C}_f$.')
YA = '{{eval:(a)*(q)/((sg)*(p))+(b)}}'
E_V4A = [
    erreur('{{eval:(a)/((sg)*(p)/(q)+(b))}}',
           'Le quotient porte sur $x$ seulement : calcule $\\dfrac{ {{a}} }{x}$, puis ajoute ${{b}}$.',
           'a/(x + b) au lieu de a/x + b'),
    erreur('{{eval:-(a)*(sg)*(p)/(q)+(b)}}',
           '$\\dfrac{1}{x}$ est l\'inverse de $x$, pas son opposé $-x$.',
           'Inverse pris pour l\'opposé'),
    erreur('{{eval:(a)*(sg)*(p)/(q)+(b)}}',
           'Diviser par $x$, ce n\'est pas multiplier par $x$ : divise par la fraction en multipliant par son inverse.',
           'Multiplié par x au lieu de diviser'),
]
V4A = variation(
    DEF_INVERSE + '\n\nLe point $A$ de $\\mathcal{C}_f$ a pour abscisse $' + XA + '$. Calcule son '
    'ordonnée, en valeur exacte.\n\n$y_A=?$',
    [var('a', '1..6;±'), var('b', '1..5;±'), var('s', '0|1'), var('sg', 'eval:1-2*(s)'),
     var('p', '1..3'), var('q', '2..5')],
    [case(YA, E_V4A)],
    ['$A$ est sur $\\mathcal{C}_f$ : son ordonnée est l\'image de son abscisse, $y_A=f\\left(' + XA + '\\right)$.',
     'Diviser par une fraction, c\'est multiplier par son inverse : $\\dfrac{ {{a}} }{' + XA + '}={{a}}\\times'
     '{{eval:(sg)*(q)/(p);()}}={{eval:(a)*(q)/((sg)*(p))}}$.',
     '$$y_A={{eval:(a)*(q)/((sg)*(p))}}{{b;+}}=' + couleur(YA) + '$$'],
    'Remplace $x$ par l\'abscisse de $A$. Pour diviser par une fraction, multiplie par son inverse.',
    conditions=['gcd(p, q) == 1'],
)
S_V4A = {'a': 3, 'b': -2, 's': 0, 'sg': 1, 'p': 2, 'q': 5}   # 3/(2/5) − 2 = 15/2 − 2 = 11/2
S_V4A2 = {'a': -4, 'b': 1, 's': 1, 'sg': -1, 'p': 1, 'q': 3}  # −4/(−1/3) + 1 = 13
SPECS_V4A = [
    spec('3/x − 2 en 2/5 → 11/2', 0, S_V4A, 'correct', ['\\frac{11}{2}']),
    spec('En décimal 5,5', 0, S_V4A, 'correct', ['5{,}5']),
    spec('Erreur : 3/(2/5 − 2)', 0, S_V4A, 'incorrect', ['-\\frac{15}{8}'],
         'Le quotient porte sur $x$ seulement : calcule $\\dfrac{ 3 }{x}$, puis ajoute $-2$.'),
    spec('Erreur : −3 × 2/5 − 2', 0, S_V4A, 'incorrect', ['-\\frac{16}{5}'],
         '$\\dfrac{1}{x}$ est l\'inverse de $x$, pas son opposé $-x$.'),
    spec('Erreur : 3 × 2/5 − 2', 0, S_V4A, 'incorrect', ['-\\frac{4}{5}'],
         'Diviser par $x$, ce n\'est pas multiplier par $x$ : divise par la fraction en multipliant par son inverse.'),
    spec('−4/x + 1 en −1/3 → 13', 0, S_V4A2, 'correct', ['13']),
    spec('Erreur : signe (−11)', 0, S_V4A2, 'incorrect', ['-11']),
]

# genre t : 3 = ordonnée b (aucun point), sinon y = b + d, abscisse a/d
ANS_V4B = '{{if:t==3|\\varnothing|\\{ {{eval:(a)/(d)}} \\}}}'
E_V4B = [
    erreur('\\{ {{eval:(a)/(y)+(b)}} \\}',
           'Tu as calculé l\'image de ${{y}}$ ; on cherche l\'abscisse $x$ telle que $f(x)={{y}}$.',
           'Image au lieu de l\'antécédent'),
    erreur('{{if:t==3|\\varnothing|\\{ {{eval:-(d)/(a)}} \\}}}',
           '$\\dfrac{1}{x}$ est l\'inverse de $x$, pas son opposé : multiplie les deux membres par $x$.',
           'Inverse pris pour l\'opposé'),
    erreur('\\{ {{eval:(a)/((y)+(b))}} \\}',
           'Attention au signe : pour isoler $\\dfrac{ {{a}} }{x}$, retranche ${{b}}$ aux deux membres.',
           'Signe de b'),
    erreur('{{if:t==3|\\{0\\}|\\{ {{eval:(a)/(d)}} \\}}}',
           'Un quotient $\\dfrac{ {{a}} }{x}$ n\'est jamais nul : aucune abscisse ne convient.',
           '{0} au lieu de ∅'),
]
V4B = variation(
    DEF_INVERSE + '\n\nDétermine l\'ensemble des abscisses des points de $\\mathcal{C}_f$ d\'ordonnée '
    '${{y}}$. S\'il n\'y en a aucun, écris $\\varnothing$.\n\nL\'ensemble de ces abscisses est $?$',
    [var('a', '1..6;±'), var('b', '1..5;±'), var('d', '1..6;±'), var('t', '0..3'),
     var('y', 'eval:(b)+min(abs((t)-3),1)*(d)')],
    [case(ANS_V4B, E_V4B, 'intervalles')],
    ['Les abscisses cherchées sont les solutions de $f(x)={{y}}$, avec $x\\neq0$ :',
     '$$' + INVERSE_A + '={{y}}\\iff\\dfrac{ {{a}} }{x}={{eval:(y)-(b)}}$$',
     '{{if:t==3|Un quotient $\\dfrac{ {{a}} }{x}$ n\'est jamais nul (son numérateur ne l\'est pas) : '
     'l\'équation n\'a **aucune solution**, aucun point de $\\mathcal{C}_f$ n\'a pour ordonnée ${{y}}$.'
     '|On multiplie les deux membres par $x$, non nul : $${{d}}x={{a}}\\iff x={{eval:(a)/(d)}}$$}}',
     'L\'ensemble des abscisses est $' + couleur('{{if:t==3|\\varnothing|\\{ {{eval:(a)/(d)}} \\}}}') + '$.'],
    'Résous l\'équation $f(x)={{y}}$ : isole d\'abord $\\dfrac{ {{a}} }{x}$.',
    conditions=['y != 0', '(y)+(b) != 0'],
)
S_V4B = {'a': 3, 'b': 1, 'd': -4, 't': 0, 'y': -3}     # 3/x = −4 → x = −3/4
S_V4B3 = {'a': -5, 'b': -1, 'd': 2, 't': 3, 'y': -1}   # −5/x = 0 : ∅
SPECS_V4B = [
    spec('3/x + 1 = −3 → {−3/4}', 1, S_V4B, 'correct', ['\\{-\\frac{3}{4}\\}']),
    spec('En décimal {−0,75}', 1, S_V4B, 'correct', ['\\{-0{,}75\\}']),
    spec('Erreur : f(−3)', 1, S_V4B, 'incorrect', ['\\{0\\}'],
         'Tu as calculé l\'image de $-3$ ; on cherche l\'abscisse $x$ telle que $f\\left( x \\right) = -3$.'),
    spec('Erreur : inverse pris pour l\'opposé', 1, S_V4B, 'incorrect', ['\\{\\frac{4}{3}\\}'],
         '$\\dfrac{1}{x}$ est l\'inverse de $x$, pas son opposé : multiplie les deux membres par $x$.'),
    spec('Erreur : signe de b', 1, S_V4B, 'incorrect', ['\\{-\\frac{3}{2}\\}'],
         'Attention au signe : pour isoler $\\dfrac{ 3 }{x}$, retranche $1$ aux deux membres.'),
    spec('−5/x − 1 = −1 → ∅', 1, S_V4B3, 'correct', ['\\varnothing']),
    spec('Erreur : {0}', 1, S_V4B3, 'incorrect', ['\\{0\\}'],
         'Un quotient $\\dfrac{ -5 }{x}$ n\'est jamais nul : aucune abscisse ne convient.'),
]
ajouter('ddc60d24', [V4A, V4B], SPECS_V4A + SPECS_V4B)

# =============================================================================================
# V5 — bcfbf5f8 (3 variations d'origine : indice 3)
# =============================================================================================

FX = '(1-(g))*((a)*(p)^2/(q)^2+(c))+(g)*((a)*(q)/((sg)*(p))+(c))'


def sauf_g(g, reponse, s=None):
    """Erreur du genre g (et du signe s) ; la bonne réponse ailleurs (ignorée)."""
    juste = '{{fx}}'
    if s is not None:
        reponse = '{{if:s==' + str(s) + '|' + reponse + '|' + juste + '}}'
    return '{{if:g==' + str(g) + '|' + reponse + '|' + juste + '}}'


CARRE_FRACTION = ('$\\left(\\dfrac{ {{p}} }{ {{q}} }\\right)^2=\\dfrac{ {{eval:(p)^2}} }{ {{eval:(q)^2}} }$')
E_V5 = [
    erreur(sauf_g(0, '{{eval:(a)*(sg)*(p)/(q)+(c)}}'),
           'Le carré porte sur toute la fraction : ' + CARRE_FRACTION + '.', 'Carré oublié'),
    erreur(sauf_g(0, '{{eval:(a)*(p)^2/(q)+(c)}}'),
           'Le dénominateur aussi est au carré : ' + CARRE_FRACTION + '.', 'Dénominateur pas au carré'),
    erreur(sauf_g(0, '{{eval:-(a)*(p)^2/(q)^2+(c)}}', 1),
           'Le carré d\'un nombre négatif est positif.', 'Signe du carré'),
    erreur(sauf_g(1, '{{eval:(a)*(sg)*(p)/(q)+(c)}}'),
           'Diviser par $\\dfrac{ {{p}} }{ {{q}} }$, c\'est multiplier par son inverse $\\dfrac{ {{q}} }{ {{p}} }$.',
           'Multiplié au lieu de divisé'),
    erreur(sauf_g(1, '{{eval:(a)*(q)/(p)+(c)}}', 1),
           'L\'inverse d\'un nombre négatif est négatif : attention au signe.', 'Signe de l\'inverse'),
]
FONCTION_V5 = '{{if:g==0|' + coef('a') + 'x^2{{c;+}}|\\dfrac{ {{a}} }{x}{{c;+}}}}'
V5 = variation(
    'On considère la fonction $f$ définie sur ${{if:g==0|\\mathbb{R}|\\mathbb{R}\\setminus\\{0\\}}}$ par '
    '$f(x)=' + FONCTION_V5 + '$, et sa courbe représentative $\\mathcal{C}_f$.\n\nCalcule $f\\left(' + XA
    + '\\right)$ en valeur exacte.\n\n$f\\left(' + XA + '\\right)=?$\n\nLe point $A\\left(' + XA
    + '\\,;\\,{{ya}}\\right)$ appartient-il à $\\mathcal{C}_f$ ?\n\n```choix\nmelanger: non\n- Oui\n- Non\n```',
    [var('g', '0|1'), var('a', '1..4;±'), var('c', '1..5;±'), var('s', '0|1'), var('sg', 'eval:1-2*(s)'),
     var('p', '1..3'), var('q', '2..5'), var('w', '0|1'), var('h', '1|-1'),
     var('fx', 'eval:' + FX), var('ya', 'eval:(fx)+(1-(w))*(h)/(q)')],
    [case('{{fx}}', E_V5), case('{{eval:1-(w)}}')],
    ['$A$ appartient à $\\mathcal{C}_f$ si et seulement si son ordonnée est l\'image de son abscisse : '
     '$y_A=f(x_A)$.',
     '{{if:g==0|$$f\\left(' + XA + '\\right)={{a}}\\times\\left(' + XA + '\\right)^2{{c;+}}={{a}}\\times'
     '\\dfrac{ {{eval:(p)^2}} }{ {{eval:(q)^2}} }{{c;+}}=' + couleur('{{fx}}') + '$$|Diviser par une '
     'fraction, c\'est multiplier par son inverse : $$f\\left(' + XA + '\\right)={{a}}\\times'
     '{{eval:(sg)*(q)/(p);()}}{{c;+}}=' + couleur('{{fx}}') + '$$}}',
     '{{if:w==1|$f(x_A)={{ya}}$, l\'ordonnée de $A$ : **$A$ appartient à $\\mathcal{C}_f$**.|'
     '$f(x_A)={{fx}}\\neq{{ya}}$ : **$A$ n\'appartient pas à $\\mathcal{C}_f$**.}}'],
    'Remplace $x$ par l\'abscisse de $A$ et calcule avec les fractions, puis compare le résultat à '
    'l\'ordonnée de $A$.',
    conditions=['gcd(p, q) == 1'],
)
# 2x² − 3 en −1/2 : 2 × 1/4 − 3 = −5/2 ; A(−1/2 ; −5/2) sur la courbe
S_V5A = {'g': 0, 'a': 2, 'c': -3, 's': 1, 'sg': -1, 'p': 1, 'q': 2, 'w': 1, 'h': 1,
         }
# 3/x + 1 en 3/4 : 3 × 4/3 + 1 = 5 ; A(3/4 ; 5 − 1/4) pas sur la courbe
S_V5B = {'g': 1, 'a': 3, 'c': 1, 's': 0, 'sg': 1, 'p': 3, 'q': 4, 'w': 0, 'h': -1,
         }
# −2/x + 4 en −2/3 : −2 × (−3/2) + 4 = 7 ; sur la courbe
S_V5C = {'g': 1, 'a': -2, 'c': 4, 's': 1, 'sg': -1, 'p': 2, 'q': 3, 'w': 1, 'h': 1}
SPECS_V5 = [
    spec('2x² − 3 en −1/2 → −5/2, « Oui »', 0, S_V5A, 'correct', ['-\\frac{5}{2}', '0']),
    spec('En décimal −2,5', 0, S_V5A, 'correct', ['-2{,}5', '0']),
    spec('Erreur : carré oublié (−4)', 0, S_V5A, 'incorrect', ['-4', '1'],
         'Le carré porte sur toute la fraction : $\\left(\\dfrac{ 1 }{ 2 }\\right)^2=\\dfrac{ 1 }{ 4 }$.'),
    spec('Erreur : dénominateur pas au carré (−2)', 0, S_V5A, 'incorrect', ['-2', '1'],
         'Le dénominateur aussi est au carré : $\\left(\\dfrac{ 1 }{ 2 }\\right)^2=\\dfrac{ 1 }{ 4 }$.'),
    spec('Erreur : (−1/2)² = −1/4 (−7/2)', 0, S_V5A, 'incorrect', ['-\\frac{7}{2}', '1'],
         'Le carré d\'un nombre négatif est positif.'),
    spec('3/x + 1 en 3/4 → 5, « Non »', 0, S_V5B, 'correct', ['5', '1']),
    spec('Erreur : « Oui »', 0, S_V5B, 'incorrect', ['5', '0']),
    spec('Erreur : multiplié (13/4)', 0, S_V5B, 'incorrect', ['\\frac{13}{4}', '1'],
         'Diviser par $\\dfrac{3}{4}$, c\'est multiplier par son inverse $\\dfrac{4}{3}$.'),
    spec('−2/x + 4 en −2/3 → 7, « Oui »', 0, S_V5C, 'correct', ['7', '0']),
    spec('Erreur : signe de l\'inverse (1)', 0, S_V5C, 'incorrect', ['1', '1'],
         'L\'inverse d\'un nombre négatif est négatif : attention au signe.'),
]
ajouter('bcfbf5f8', [V5], SPECS_V5)

# =============================================================================================
# V6 — 08c059b8 (2 variations d'origine : indice 2)
# =============================================================================================

INF = '\\infty'


def formes_carre(b, z='0'):
    """Les quatre ensembles (sens s = 0..3) de x² < k, de borne b (z : borne gauche des positifs)."""
    return selon('s', [']-' + b + ';' + b + '[', '[-' + b + ';' + b + ']',
                       ']-' + INF + ';-' + b + '[\\cup]' + b + ';+' + INF + '[',
                       ']-' + INF + ';-' + b + ']\\cup[' + b + ';+' + INF + '['])


ANS_V6 = formes_carre(RK)
POSITIFS_V6 = selon('s', [']0;' + RK + '[', '[0;' + RK + ']', ']' + RK + ';+' + INF + '[',
                          '[' + RK + ';+' + INF + '['])
CROCHETS_V6 = selon('s', ['[-' + RK + ';' + RK + ']', ']-' + RK + ';' + RK + '[',
                          ']-' + INF + ';-' + RK + ']\\cup[' + RK + ';+' + INF + '[',
                          ']-' + INF + ';-' + RK + '[\\cup]' + RK + ';+' + INF + '['])
APPROX_V6 = ('{{if:k==2|1{,}4|{{if:k==3|1{,}7|{{if:k==5|2{,}2|{{if:k==6|2{,}4|2{,}6}}}}}}}}')
REL = '{{if:s==0|<|{{if:s==1|\\leqslant |{{if:s==2|>|\\geqslant }}}}}}'
COURBE_CARRE = bloc('courbe', 'x: -4 ; 4', 'y: -2 ; 10', 'grille: 1 ; 1', 'f(x) = x^2   bleu   nom=C_f',
                    'taille: moyenne', 'description: Courbe de la fonction carré.')
SR = 'sqrt({{k}})'


def ligne_verte(nom, fonction, gauche):
    """`nom(x) = fonction sur …   vert` : partie cherchée (gauche : morceau de gauche si dehors)."""
    if gauche:
        dehors = ['[-10 ; -' + SR + '[', '[-10 ; -' + SR + ']']
    else:
        dehors = [']' + SR + ' ; 10]', '[' + SR + ' ; 10]']
    morceaux = [']-' + SR + ' ; ' + SR + '[', '[-' + SR + ' ; ' + SR + ']'] + dehors
    return selon('s', [nom + '(x) = ' + fonction + ' sur ' + mo + '   vert' for mo in morceaux])


E_V6 = [
    erreur(formes_carre('{{k}}'),
           'Les bornes sont les abscisses de $A$ et $B$, les nombres dont le carré vaut ${{k}}$ : '
           '$-' + RK + '$ et $' + RK + '$.',
           'k au lieu de √k'),
    erreur(POSITIFS_V6,
           'N\'oublie pas les abscisses négatives : la courbe est symétrique par rapport à l\'axe des ordonnées.',
           'Seulement les solutions positives'),
    erreur(CROCHETS_V6,
           '{{if:s==0|L\'inégalité est stricte : les bornes sont exclues.|{{if:s==1|L\'inégalité est large : '
           'les bornes sont comprises.|{{if:s==2|L\'inégalité est stricte : les bornes sont exclues.|'
           'L\'inégalité est large : les bornes sont comprises.}}}}}}',
           'Crochets inversés'),
]
V6 = variation(
    'On a tracé ci-dessous la courbe $\\mathcal{C}_f$ de la fonction carré $f : x\\mapsto x^2$.\n\n'
    + COURBE_CARRE + '\n\nRésous graphiquement l\'inéquation $x^2' + REL + '{{k}}$, puis écris les bornes '
    'en valeur exacte.\n\nL\'ensemble des solutions est $S=?$.',
    [var('k', '2|3|5|6|7'), var('s', '0..3')],
    [case(ANS_V6, E_V6)],
    ['On trace la droite horizontale d\'équation $y={{k}}$ ; elle coupe la courbe en $A$ et $B$. Leurs '
     'abscisses ne tombent pas sur la grille : ce sont les deux nombres dont le carré vaut ${{k}}$, '
     '$-' + RK + '$ et $' + RK + '$ (environ $\\pm' + APPROX_V6 + '$).',
     'On cherche les abscisses des points de la courbe situés '
     '{{if:s==0|**strictement sous**|{{if:s==1|**sous ou sur**|{{if:s==2|**strictement au-dessus de**|'
     '**au-dessus ou sur**}}}}}} cette droite ; les abscisses de $A$ et $B$ sont '
     '{{if:s==0|**exclues**|{{if:s==1|**comprises**|{{if:s==2|**exclues**|**comprises**}}}}}}.',
     bloc('courbe', 'x: -4 ; 4', 'y: -2 ; 10', 'grille: 1 ; 1', 'f(x) = x^2   bleu   nom=C_f',
          'g(x) = {{k}}   rouge   pointillé',
          ligne_verte('h', 'x^2', True), ligne_verte('j', 'x^2', False),
          ligne_verte('t', '0', True), ligne_verte('u', '0', False),
          'points: A(-' + SR + ' ; {{k}}), B(' + SR + ' ; {{k}})', 'taille: moyenne',
          'description: Courbe de la fonction carré, droite y = {{k}} en pointillé, partie cherchée en vert. '
          'L\'ensemble des solutions est repassé en vert sur l\'axe des abscisses.'),
     '$S=' + couleur(selon('s', ['\\left]-' + RK + '\\,;' + RK + '\\right[', '\\left[-' + RK + '\\,;' + RK + '\\right]',
                                 '\\left]-\\infty\\,;-' + RK + '\\right[\\cup\\left]' + RK + '\\,;+\\infty\\right[',
                                 '\\left]-\\infty\\,;-' + RK + '\\right]\\cup\\left[' + RK + '\\,;+\\infty\\right[']))
     + '$.'],
    'Trace la droite $y={{k}}$ : où coupe-t-elle la courbe ? Quel nombre positif a pour carré ${{k}}$ ?',
)
SPECS_V6 = [
    spec('x² < 3 : ]−√3 ; √3[', 0, {'k': 3, 's': 0}, 'correct', [']-\\sqrt{3};\\sqrt{3}[']),
    spec('Erreur : ]−3 ; 3[', 0, {'k': 3, 's': 0}, 'incorrect', [']-3;3['],
         'Les bornes sont les abscisses de $A$ et $B$, les nombres dont le carré vaut $3$ : $-\\sqrt{3}$ et $\\sqrt{3}$.'),
    spec('Erreur : ]0 ; √3[', 0, {'k': 3, 's': 0}, 'incorrect', [']0;\\sqrt{3}['],
         'N\'oublie pas les abscisses négatives : la courbe est symétrique par rapport à l\'axe des ordonnées.'),
    spec('Erreur : crochets fermés', 0, {'k': 3, 's': 0}, 'incorrect', ['[-\\sqrt{3};\\sqrt{3}]'],
         'L\'inégalité est stricte : les bornes sont exclues.'),
    spec('Erreur : valeurs approchées', 0, {'k': 3, 's': 0}, 'incorrect', [']-1{,}7;1{,}7[']),
    spec('x² ⩾ 5 : ]−∞ ; −√5] ∪ [√5 ; +∞[', 0, {'k': 5, 's': 3}, 'correct',
         [']-\\infty;-\\sqrt{5}]\\cup[\\sqrt{5};+\\infty[']),
    spec('Erreur : [√5 ; +∞[ seulement', 0, {'k': 5, 's': 3}, 'incorrect', ['[\\sqrt{5};+\\infty['],
         'N\'oublie pas les abscisses négatives : la courbe est symétrique par rapport à l\'axe des ordonnées.'),
    spec('Erreur : crochets ouverts', 0, {'k': 5, 's': 3}, 'incorrect',
         [']-\\infty;-\\sqrt{5}[\\cup]\\sqrt{5};+\\infty['], 'L\'inégalité est large : les bornes sont comprises.'),
    spec('x² ⩽ 7 : [−√7 ; √7]', 0, {'k': 7, 's': 1}, 'correct', ['[-\\sqrt{7};\\sqrt{7}]']),
]
ajouter('08c059b8', [V6], SPECS_V6)

# =============================================================================================
# V7 — 17809937 (3 variations d'origine : indices 3, 4)
# =============================================================================================

# f = m + 2·g((x − o)/2), g(t) = t³ − 3t, t de −1,5 à 2,1 : f(o − 3) = m + 2,25, maximum local
# m + 4 en o − 2, minimum m − 4 en o + 2, f(o + 4,2) ≈ m + 5,92.
# Nombre de solutions de f(x) = k selon k − m : 3 pour 3 ; 2 pour −3..1 ; 1 pour 5 ; 0 pour
# −6, −5, 7, 8 (au moins 0,75 de chaque extremum et des bouts).
F_V7 = '{{m}}+2*(((x-({{o}}))/2)^3-3*((x-({{o}}))/2))'
SUR_V7 = 'sur [{{eval:(o)-3}} ; {{eval:(o)+4.2}}]'
DOMAINE_V7 = '$\\left[{{eval:(o)-3}}\\,;{{eval:(o)+4}}{,}2\\right]$'
FENETRE_V7 = ['x: {{eval:(o)-4}} ; {{eval:(o)+5}}', 'y: {{eval:(m)-7}} ; {{eval:(m)+9}}', 'grille: 1 ; 1']
HORS = '(w)'


def courbe_v7(avec_droite):
    lignes = FENETRE_V7 + ['f(x) = ' + F_V7 + ' ' + SUR_V7 + '   bleu   nom=C_f']
    if avec_droite:
        lignes.append('g(x) = {{k}}   rouge   pointillé')
    lignes += ['taille: moyenne',
               'description: Courbe d\'une fonction f qui monte, descend puis remonte'
               + (', et droite horizontale y = {{k}} en pointillé.' if avec_droite else '.')]
    return bloc('courbe', *lignes)


ENONCE_V7 = ('La courbe $\\mathcal{C}_f$ ci-dessous représente une fonction $f$ définie sur ' + DOMAINE_V7
             + '.\n\n' + courbe_v7(False) + '\n\n')
TRACER_V7 = ('On trace la droite horizontale d\'équation $y={{k}}$ : chaque point où elle coupe '
             '$\\mathcal{C}_f$ donne une solution, son abscisse.')
E_V7A = [
    erreur('{{eval:1-min(1,max(0,(o)-3-(k))+max(0,ceil((k)-(o)-4.2)))}}',
           'On ne cherche pas les points d\'abscisse ${{k}}$, mais ceux d\'ordonnée ${{k}}$ : trace la '
           'droite horizontale $y={{k}}$.',
           'Abscisse k au lieu de l\'ordonnée'),
    erreur('{{eval:max(0,(n)-1)}}',
           'Un point d\'intersection t\'a échappé : suis la droite $y={{k}}$ sur toute la largeur de la courbe.',
           'Un point oublié'),
]
V7A = variation(
    ENONCE_V7 + 'Combien de solutions l\'équation $f(x)={{k}}$ a-t-elle ?\n\nNombre de solutions : $?$',
    [var('o', '-1..1'), var('m', '-1..1'), var('n', '0..3'), var('r', '0..4'), var('w', '-6|-5|7|8'),
     var('k', 'eval:(m)+' + sel('n', [HORS, '5', '(r)-3', '3']))],
    [case('{{n}}', E_V7A)],
    [TRACER_V7 + ' On compte ces points.',
     courbe_v7(True),
     selon('n', ['La droite ne coupe pas $\\mathcal{C}_f$ : elle passe {{if:k>m|au-dessus de|sous}} la '
                 'courbe. L\'équation a $' + couleur('0') + '$ solution.',
                 'La droite coupe $\\mathcal{C}_f$ en un seul point, sur la dernière montée : l\'équation a $'
                 + couleur('1') + '$ solution.',
                 'La droite coupe $\\mathcal{C}_f$ en deux points : l\'équation a $' + couleur('2') + '$ solutions.',
                 'La droite coupe $\\mathcal{C}_f$ en trois points, un sur chaque montée ou descente : '
                 'l\'équation a $' + couleur('3') + '$ solutions.'])],
    'Trace la droite horizontale d\'équation $y={{k}}$ et compte ses points communs avec la courbe.',
    defauts={'acceptDecimal': True},
)


def v7(o, m, n, i, j):
    hors = j
    k = m + [hors, 5, i - 3, 3][n]
    return {'o': o, 'm': m, 'n': n, 'r': i, 'w': j, 'k': k}


SPECS_V7A = [
    spec('k = m + 3 : 3 solutions', 0, v7(0, 0, 3, 0, 7), 'correct', ['3']),
    spec('Erreur : un point oublié (2)', 0, v7(0, 0, 3, 0, 7), 'incorrect', ['2'],
         'Un point d\'intersection t\'a échappé : suis la droite $y = 3$ sur toute la largeur de la courbe.'),
    spec('k = −2 : 2 solutions', 0, v7(1, 0, 2, 1, 7), 'correct', ['2']),
    spec('Erreur : abscisse −2 (1)', 0, v7(1, 0, 2, 1, 7), 'incorrect', ['1'],
         'On ne cherche pas les points d\'abscisse $-2$, mais ceux d\'ordonnée $-2$ : trace la droite horizontale $y = -2$.'),
    spec('k = m + 5 : 1 solution', 0, v7(1, -1, 1, 0, 7), 'correct', ['1']),
    spec('Erreur : 0 (point oublié)', 0, v7(1, -1, 1, 0, 7), 'incorrect', ['0'],
         'Un point d\'intersection t\'a échappé : suis la droite $y = 4$ sur toute la largeur de la courbe.'),
    spec('k = m + 7 : 0 solution', 0, v7(0, -1, 0, 0, 7), 'correct', ['0']),
    spec('Erreur : 1 pour 0', 0, v7(0, -1, 0, 0, 7), 'incorrect', ['1']),
]

E_V7B = [
    erreur('\\{ {{k}} \\}',
           '${{k}}$ est l\'ordonnée de la droite tracée ; les solutions seraient des abscisses, et ici la '
           'droite ne coupe pas la courbe.',
           'k recopié'),
    erreur('\\{0\\}',
           '« Aucune solution » s\'écrit $\\varnothing$ : $\\{0\\}$ voudrait dire que $0$ est une solution.',
           '{0} pour ∅'),
]
V7B = variation(
    ENONCE_V7 + 'Détermine graphiquement les solutions de l\'équation $f(x)={{k}}$. S\'il n\'y en a aucune, '
    'écris $\\varnothing$.\n\nL\'ensemble des solutions est $S=?$.',
    [var('o', '-1..1'), var('m', '-1..1'), var('w', '-6|-5|7|8'), var('k', 'eval:(m)+' + HORS)],
    [case('\\varnothing', E_V7B)],
    [TRACER_V7,
     courbe_v7(True),
     '{{if:k>m|La droite passe au-dessus du point le plus haut de la courbe|La droite passe sous le point '
     'le plus bas de la courbe}} : elle ne coupe pas $\\mathcal{C}_f$, l\'équation n\'a aucune solution. '
     '$S=' + couleur('\\varnothing') + '$.'],
    'Trace la droite $y={{k}}$ : coupe-t-elle la courbe ?',
)
S_V7B = {'o': 0, 'm': 1, 'w': 7, 'k': 8}
S_V7B2 = {'o': 1, 'm': -1, 'w': -6, 'k': -7}
SPECS_V7B = [
    spec('k = 8 au-dessus : S = ∅', 1, S_V7B, 'correct', ['\\varnothing']),
    spec('Erreur : {8}', 1, S_V7B, 'incorrect', ['\\{8\\}'],
         '$8$ est l\'ordonnée de la droite tracée ; les solutions seraient des abscisses, et ici la droite ne coupe pas la courbe.'),
    spec('Erreur : {0}', 1, S_V7B, 'incorrect', ['\\{0\\}'],
         '« Aucune solution » s\'écrit $\\varnothing$ : $\\{0\\}$ voudrait dire que $0$ est une solution.'),
    spec('k = −7 en dessous : S = ∅', 1, S_V7B2, 'correct', ['\\varnothing']),
]
ajouter('17809937', [V7A, V7B], SPECS_V7A + SPECS_V7B)

# =============================================================================================
# V8 — 406fd9a8 (1 variation d'origine : indices 1, 2) et 7efd2e76 (2 : indice 2)
# =============================================================================================

DROITE_F = '({{a1}})*(x-({{p}}))+({{v}})'
DROITE_G = '({{a2}})*(x-({{p}}))+({{v}})'
SUR_P3 = 'sur [{{eval:(p)-3}} ; {{eval:(p)+3}}]'
DOMAINE_P3 = '$\\left[{{eval:(p)-3}}\\,;{{eval:(p)+3}}\\right]$'


def courbe_droites(*extra):
    return bloc('courbe', 'x: {{eval:(p)-4}} ; {{eval:(p)+4}}', 'y: {{eval:(v)-7}} ; {{eval:(v)+7}}',
                'grille: 1 ; 1',
                'f(x) = ' + DROITE_F + ' ' + SUR_P3 + '   bleu   nom=C_f',
                'g(x) = ' + DROITE_G + ' ' + SUR_P3 + '   rouge   nom=C_g', *extra,
                'taille: moyenne',
                'description: Deux droites C_f et C_g qui se coupent en un point.')


DEUX_DROITES = ('Les droites $\\mathcal{C}_f$ et $\\mathcal{C}_g$ ci-dessous représentent deux fonctions affines '
                '$f$ et $g$ définies sur ' + DOMAINE_P3 + '.\n\n' + courbe_droites() + '\n\n')
VARS_DROITES = [var('p', '-2..2'), var('v', '-3..3'), var('a1', '1..2;±'), var('a2', '1..2;±')]
E_V8A = [
    erreur('\\{ {{v}} \\}',
           'Tu as donné l\'ordonnée du point d\'intersection ; les solutions sont des abscisses.',
           'Ordonnée au lieu de l\'abscisse'),
    erreur('\\{ {{p}} ; {{v}} \\}',
           'Le point d\'intersection a deux coordonnées, mais il donne une seule solution : son abscisse.',
           'Les deux coordonnées'),
]
V8A = variation(
    DEUX_DROITES + 'Résous graphiquement l\'équation $f(x)=g(x)$.\n\nL\'ensemble des solutions est $S=?$.',
    VARS_DROITES,
    [case('\\{ {{p}} \\}', E_V8A)],
    ['Les solutions de $f(x)=g(x)$ sont les **abscisses** des points d\'intersection de $\\mathcal{C}_f$ et '
     '$\\mathcal{C}_g$.',
     courbe_droites('points: A({{p}} ; {{v}}){{if:v==0| |, A\'({{p}} ; 0)}}'),
     'Les deux droites se coupent en un seul point, $A({{p}}\\,;{{v}})$ : $S=' + couleur('\\{ {{p}} \\}') + '$.'],
    'Cherche le point commun aux deux droites et lis son abscisse.',
    conditions=['a1 != a2', 'v != p'],
)
S_V8A = {'p': 1, 'v': -2, 'a1': 2, 'a2': -1}
SPECS_V8A = [
    spec('Intersection en (1 ; −2) : S = {1}', 0, S_V8A, 'correct', ['\\{1\\}']),
    spec('Erreur : {−2}', 0, S_V8A, 'incorrect', ['\\{-2\\}'],
         'Tu as donné l\'ordonnée du point d\'intersection ; les solutions sont des abscisses.'),
    spec('Erreur : {1 ; −2}', 0, S_V8A, 'incorrect', ['\\{1;-2\\}'],
         'Le point d\'intersection a deux coordonnées, mais il donne une seule solution : son abscisse.'),
    spec('Erreur : sans accolades', 0, S_V8A, 'incorrect', ['1']),
]

# parabole m + c(x − a)² et droite y = k ; genre t : 0 = ∅, 1 = sommet, 2 = deux points (a ± r)
ANS_V8B = selon('t', ['\\varnothing', '\\{ {{a}} \\}', '\\{ {{eval:(a)-(r)}} ; {{eval:(a)+(r)}} \\}'])


def sauf_v8b(t, reponse):
    textes = ['\\varnothing', '\\{ {{a}} \\}', '\\{ {{eval:(a)-(r)}} ; {{eval:(a)+(r)}} \\}']
    textes[t] = reponse
    return selon('t', textes)


SUR_A3 = 'sur [{{eval:(a)-3}} ; {{eval:(a)+3}}]'


def courbe_v8b(*extra):
    return bloc('courbe', 'x: {{eval:min(-1,(a)-4)}} ; {{eval:max(1,(a)+4)}}',
                'y: {{eval:min(0,(m),(m)+9*(c),(k))-1}} ; {{eval:max(0,(m),(m)+9*(c),(k))+1}}',
                'grille: 1 ; 1',
                'f(x) = {{m}}+({{c}})*(x-({{a}}))^2 ' + SUR_A3 + '   bleu   nom=C_f',
                'g(x) = {{k}} ' + SUR_A3 + '   rouge   nom=C_g', *extra,
                'taille: moyenne',
                'description: Une parabole C_f et une droite horizontale C_g.')


E_V8B = [
    erreur('{{if:t==0|\\varnothing|\\{ {{k}} \\}}}',
           'Tu as donné l\'ordonnée des points d\'intersection ; les solutions sont des abscisses.',
           'Ordonnée au lieu de l\'abscisse'),
    erreur(sauf_v8b(2, '\\{ {{eval:(a)+(r)}} \\}'),
           'Les courbes se coupent en deux points : il y a deux solutions.',
           'Un point oublié'),
    erreur(sauf_v8b(0, '\\{ {{a}} \\}'),
           'Les courbes ne se coupent pas : ${{a}}$, l\'abscisse du sommet, n\'est pas une solution.',
           'Abscisse du sommet pour ∅'),
]
V8B = variation(
    'Les courbes $\\mathcal{C}_f$ et $\\mathcal{C}_g$ ci-dessous représentent deux fonctions $f$ et $g$ '
    'définies sur $\\left[{{eval:(a)-3}}\\,;{{eval:(a)+3}}\\right]$ ; $g$ est constante.\n\n' + courbe_v8b()
    + '\n\nRésous graphiquement l\'équation $f(x)=g(x)$. S\'il n\'y a aucune solution, écris $\\varnothing$.'
    '\n\nL\'ensemble des solutions est $S=?$.',
    [var('a', '-2..2'), var('m', '-2..2'), var('c', '1|-1'), var('t', '0..2'), var('u', '1..3'),
     var('r', '1..2'), var('k', 'eval:(m)+(c)*' + sel('t', ['-(u)', '0', '(r)^2']))],
    [case(ANS_V8B, E_V8B)],
    ['Les solutions de $f(x)=g(x)$ sont les **abscisses** des points d\'intersection de $\\mathcal{C}_f$ et '
     '$\\mathcal{C}_g$.',
     courbe_v8b('points: ' + selon('t', [' ', 'T({{a}} ; {{k}})',
                                         'A({{eval:(a)-(r)}} ; {{k}}), B({{eval:(a)+(r)}} ; {{k}})'])),
     selon('t', ['La droite $\\mathcal{C}_g$ ne coupe pas $\\mathcal{C}_f$ : l\'équation n\'a aucune solution. '
                 '$S=' + couleur('\\varnothing') + '$.',
                 'La droite touche $\\mathcal{C}_f$ en un seul point, son sommet $T({{a}}\\,;{{k}})$ : $S='
                 + couleur('\\{ {{a}} \\}') + '$.',
                 'Les courbes se coupent en deux points, $A$ et $B$, d\'abscisses ${{eval:(a)-(r)}}$ et '
                 '${{eval:(a)+(r)}}$ : $S=' + couleur('\\{ {{eval:(a)-(r)}} ; {{eval:(a)+(r)}} \\}') + '$.'])],
    'Cherche les points communs aux deux courbes : combien y en a-t-il ? Lis leurs abscisses.',
)


def v8b(a, m, c, t, u, r):
    k = m + c * [-u, 0, r * r][t]
    return {'a': a, 'm': m, 'c': c, 't': t, 'u': u, 'r': r, 'k': k}


S_V8B0 = v8b(1, -1, 1, 0, 2, 1)    # k = −3 sous la parabole
S_V8B1 = v8b(-1, 2, -1, 1, 1, 1)   # k = 2 au sommet (−1 ; 2)
S_V8B2 = v8b(0, -2, 1, 2, 1, 2)    # k = 2, x = ±2
SPECS_V8B = [
    spec('Aucun point commun : S = ∅', 1, S_V8B0, 'correct', ['\\varnothing']),
    spec('Erreur : l\'abscisse du sommet', 1, S_V8B0, 'incorrect', ['\\{1\\}'],
         'Les courbes ne se coupent pas : $1$, l\'abscisse du sommet, n\'est pas une solution.'),
    spec('Erreur : {−3}', 1, S_V8B0, 'incorrect', ['\\{-3\\}']),
    spec('Au sommet : S = {−1}', 1, S_V8B1, 'correct', ['\\{-1\\}']),
    spec('Erreur : {2} (ordonnée)', 1, S_V8B1, 'incorrect', ['\\{2\\}'],
         'Tu as donné l\'ordonnée des points d\'intersection ; les solutions sont des abscisses.'),
    spec('Deux points : S = {−2 ; 2}', 1, S_V8B2, 'correct', ['\\{-2;2\\}']),
    spec('Erreur : {2} (un point oublié… et c\'est aussi l\'ordonnée)', 1, S_V8B2, 'incorrect', ['\\{2\\}'],
         'Tu as donné l\'ordonnée des points d\'intersection ; les solutions sont des abscisses.'),
]
ajouter('406fd9a8', [V8A, V8B], SPECS_V8A + SPECS_V8B)

# 7efd2e76 : deux droites sécantes en (p ; v), quatre sens s.
#   u = 1 si a1 > a2 (C_f sous C_g à gauche de p) ; b = 1 pour f > g ou f ⩾ g ;
#   e = 0 si les solutions sont à gauche de p, 1 à droite ; z = 1 pour une inégalité stricte.
G3 = '{{eval:(p)-3}}'
D3 = '{{eval:(p)+3}}'


def cote(e_test, z_test, infini=False):
    """Ensemble des solutions : à gauche si `e_test` est vrai, crochet en p ouvert si `z_test`."""
    g = ']-\\infty' if infini else '[' + G3
    d = '+\\infty[' if infini else D3 + ']'
    gauche = '{{if:' + z_test + '|' + g + ';{{p}}[|' + g + ';{{p}}]}}'
    droite = '{{if:' + z_test + '|]{{p}};' + d + '|[{{p}};' + d + '}}'
    return '{{if:' + e_test + '|' + gauche + '|' + droite + '}}'


ANS_V8C = cote('lr==0', 'z==1')
E_V8C = [
    erreur(cote('lr==1', 'z==1'),
           'Tu as pris le mauvais côté du point d\'intersection : regarde de quel côté $\\mathcal{C}_f$ est '
           '{{if:b==0|sous|au-dessus de}} $\\mathcal{C}_g$.',
           'Mauvais côté'),
    erreur(cote('lr==0', 'z==0'),
           '{{if:z==1|L\'inégalité est stricte : ${{p}}$ est exclu.|L\'inégalité est large : ${{p}}$ est compris.}}',
           'Crochet en p'),
    erreur(cote('lr==0', 'z==1', infini=True),
           '$f$ et $g$ ne sont définies que sur $\\left[' + G3 + '\\,;' + D3 + '\\right]$ : les solutions sont dans '
           'cet intervalle.',
           'Domaine oublié'),
]


def vert_v8c(nom, fonction):
    morceau = ('{{if:lr==0|{{if:z==1|[' + G3 + ' ; {{p}}[|[' + G3 + ' ; {{p}}]}}|'
               '{{if:z==1|]{{p}} ; ' + D3 + ']|[{{p}} ; ' + D3 + ']}}}}')
    return nom + '(x) = ' + fonction + ' sur ' + morceau + '   vert'


def affiche_v8c():
    return ('{{if:lr==0|{{if:z==1|\\left[' + G3 + '\\,;{{p}}\\right[|\\left[' + G3 + '\\,;{{p}}\\right]}}|'
            '{{if:z==1|\\left]{{p}}\\,;' + D3 + '\\right]|\\left[{{p}}\\,;' + D3 + '\\right]}}}}')


V8C = variation(
    DEUX_DROITES + 'Résous graphiquement l\'inéquation $f(x)' + REL + 'g(x)$.\n\nL\'ensemble des solutions est $S=?$.',
    VARS_DROITES + [var('s', '0..3'), var('u', 'eval:max(0,min(1,(a1)-(a2)))'), var('b', 'eval:floor((s)/2)'),
                    var('lr', 'eval:1-abs((u)-(b))'), var('z', 'eval:1-((s)-2*floor((s)/2))')],
    [case(ANS_V8C, E_V8C)],
    ['On cherche les abscisses des points de $\\mathcal{C}_f$ situés '
     '{{if:s==0|**strictement sous**|{{if:s==1|**sous ou sur**|{{if:s==2|**strictement au-dessus de**|'
     '**au-dessus ou sur**}}}}}} $\\mathcal{C}_g$ ; l\'abscisse du point d\'intersection est '
     '{{if:z==1|**exclue**|**comprise**}}.',
     courbe_droites(vert_v8c('h', DROITE_F), vert_v8c('t', '0'), 'points: A({{p}} ; {{v}})'),
     'Les droites se coupent en $x={{p}}$ ; {{if:lr==0|à gauche|à droite}} de ce point, $\\mathcal{C}_f$ est '
     '{{if:b==0|sous|au-dessus de}} $\\mathcal{C}_g$. $f$ et $g$ sont définies sur ' + DOMAINE_P3 + '. $S='
     + couleur(affiche_v8c()) + '$.'],
    'Repère le point d\'intersection des deux droites, puis le côté de ce point où l\'inégalité est vraie.',
    conditions=['a1 != a2'],
)


def v8c(p, v, a1, a2, s):
    u = 1 if a1 > a2 else 0
    b = s // 2
    return {'p': p, 'v': v, 'a1': a1, 'a2': a2, 's': s, 'u': u, 'b': b, 'lr': 1 - abs(u - b), 'z': 1 - s % 2}


S_V8C0 = v8c(1, 2, 2, -1, 0)   # f < g : à gauche de 1, [−2 ; 1[
S_V8C3 = v8c(-1, 0, -2, 1, 3)  # f ⩾ g : f décroît plus vite, à gauche de −1, [−4 ; −1]
S_V8C1 = v8c(0, -1, -1, 1, 1)  # f ⩽ g : à droite de 0, [0 ; 3]
SPECS_V8C = [
    spec('f < g : S = [−2 ; 1[', 0, S_V8C0, 'correct', ['[-2;1[']),
    spec('Erreur : mauvais côté', 0, S_V8C0, 'incorrect', [']1;4]'],
         'Tu as pris le mauvais côté du point d\'intersection : regarde de quel côté $\\mathcal{C}_f$ est sous $\\mathcal{C}_g$.'),
    spec('Erreur : 1 compris', 0, S_V8C0, 'incorrect', ['[-2;1]'],
         'L\'inégalité est stricte : $1$ est exclu.'),
    spec('Erreur : domaine oublié', 0, S_V8C0, 'incorrect', [']-\\infty;1['],
         '$f$ et $g$ ne sont définies que sur $\\left[-2\\,;4\\right]$ : les solutions sont dans cet intervalle.'),
    spec('f ⩾ g : S = [−4 ; −1]', 0, S_V8C3, 'correct', ['[-4;-1]']),
    spec('Erreur : −1 exclu', 0, S_V8C3, 'incorrect', ['[-4;-1['],
         'L\'inégalité est large : $-1$ est compris.'),
    spec('f ⩽ g : S = [0 ; 3]', 0, S_V8C1, 'correct', ['[0;3]']),
    spec('Erreur : à gauche', 0, S_V8C1, 'incorrect', ['[-3;0]']),
]
ajouter('7efd2e76', [V8C], SPECS_V8C)

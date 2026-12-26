"""Écrit le modèle neuf du chantier idees-6e-probabilites dans
scripts/questions/idees-6e-probabilites-neufs/.

Phase 0 du 2026-11-29 (« je valide », journal docs/archive/wip/idees-6e-probabilites/idees-6e-probabilites-progress.md) :
- F3 → « Tirer au hasard : une sorte, ne pas, ou » (6-187, niveau 2, nœud de 101cd4bd
  « Probabilités > Expériences aléatoires > équiprobabilité ») : quatre sortes, de 1 à 8 chacune (2 au moins pour la
  sorte demandée : accords au pluriel),
  24 au plus ; la probabilité d'une sorte, de « ne pas » tirer une sorte, de tirer une sorte « ou »
  une autre. Réponse en fraction (non réduite acceptée), décimal exact accepté.

Le vocabulaire (évènement contraire, réunion) n'est pas attendu en 6e (BO) : la consigne dit
« ne pas » et « ou », et le corrigé compte les objets qui conviennent.

Usage : python3 docs/wip/questions/idees-6e-probabilites-neufs.py scripts/questions/idees-6e-probabilites-neufs
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'


def spec(desc, vi, variables_, status, answers, message=None):
    attendu = {'status': status}
    if message:
        attendu['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': attendu, 'answers': [str(a) for a in answers]}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def case(attendue, erreurs):
    return {'expectedAnswer': attendue,
            'expectedErrors': [{'answer': a, 'message': m, 'label': l} for a, m, l in erreurs]}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def selon(v, textes, k=0):
    if k == len(textes) - 1:
        return textes[k]
    return '{{if:' + v + '==' + str(k) + '|' + textes[k] + '|' + selon(v, textes, k + 1) + '}}'


# Deux décors (q) : un paquet de bonbons (masculin), un sac de billes (féminin).
# Effectifs a, b, c, d ; total t. Chaque texte est écrit pour les deux décors (`deux`), et les
# specs citent le message résolu du décor 0.
SORTES = [['à la fraise', 'au citron', 'à la menthe', 'à l\'orange'],
          ['rouges', 'bleues', 'vertes', 'jaunes']]
D = [dict(obj='bonbons', un='un bonbon', contenant='Un paquet contient',
          prendre='On prend un bonbon au hasard dans le paquet.', chacun='chacun', eux='eux',
          autre='un des autres', ceux='ceux', s=SORTES[0]),
     dict(obj='billes', un='une bille', contenant='Un sac contient',
          prendre='On tire une bille au hasard dans le sac.', chacun='chacune', eux='elles',
          autre='une des autres', ceux='celles', s=SORTES[1])]


def deux(f):
    """Le texte f(décor) pour les deux décors, choisi par q."""
    return selon('q', [f(D[0]), f(D[1])])


ENONCE = deux(lambda d: d['contenant'] + ' ${{a}}$ ' + d['obj'] + ' ' + d['s'][0] + ', ${{b}}$ '
              + d['s'][1] + ', ${{c}}$ ' + d['s'][2] + ' et ${{d}}$ ' + d['s'][3] + '. ' + d['prendre']) + '\n\n'
VARS = [var('q', '0..1'), var('a', '2..8'), var('b', '1..8'), var('c', '1..8'), var('d', '1..8'),
        var('t', 'eval:a+b+c+d')]
COND = ['a+b+c+d <= 24', 'a != b']
TOTAL = deux(lambda d: 'Il y a ${{a}} + {{b}} + {{c}} + {{d}} = {{t}}$ ' + d['obj'] + ', et '
             + d['chacun'] + ' a la même chance d\'être pris' + ('e' if d['eux'] == 'elles' else '') + '.')


def m_autres(d):
    return 'Tu as divisé par le nombre des **autres** ' + d['obj'] + ' : il faut diviser par le nombre **total**.'


def m_quart(d):
    return ('Il y a $4$ sortes, mais elles n\'ont pas le même nombre de ' + d['obj']
            + ' : chaque sorte n\'a pas une chance sur $4$.')


def m_compte(d):
    return 'Tu as donné un nombre de ' + d['obj'] + ', pas une probabilité.'


def m_sorte(d):
    return ('C\'est la probabilité de prendre ' + d['un'] + ' ' + d['s'][0]
            + ' : on demande de **ne pas** en prendre.')


def m_trois(d):
    return ('Il y a $3$ autres sortes sur $4$, mais elles n\'ont pas le même nombre de ' + d['obj']
            + ' : compte les ' + d['obj'] + '.')


def m_une(d):
    return ('Tu n\'as compté que les ' + d['obj'] + ' ' + d['s'][0] + ' : il faut aussi compter les '
            + d['obj'] + ' ' + d['s'][1] + '.')


def m_autre(d):
    return ('Tu n\'as compté que les ' + d['obj'] + ' ' + d['s'][1] + ' : il faut aussi compter les '
            + d['obj'] + ' ' + d['s'][0] + '.')


def m_denom(d):
    return ('Tu as aussi additionné les dénominateurs : le nombre total de ' + d['obj']
            + ' ne change pas, il est toujours ${{t}}$.')


# --- (a) une sorte ---------------------------------------------------------------------------
F3_A = variation(
    ENONCE + deux(lambda d: 'Quelle est la probabilité de prendre ' + d['un'] + ' ' + d['s'][0] + ' ?')
    + '\n\n$?$',
    VARS,
    [case('\\dfrac{{{a}}}{{{t}}}',
          [('\\dfrac{{{a}}}{{{eval:t-a}}}', deux(m_autres), 'Divisé par les autres'),
           ('\\dfrac{1}{4}', deux(m_quart), 'Une chance sur quatre sortes'),
           ('{{a}}', deux(m_compte), 'Nombre au lieu d\'une probabilité')])],
    [TOTAL,
     deux(lambda d: '${{a}}$ d\'entre ' + d['eux'] + ' sont ' + d['s'][0] + ' : ${{a}}$ chances sur ${{t}}$.')
     + ' La probabilité est $' + couleur('\\dfrac{{{a}}}{{{t}}}') + '$.'],
    deux(lambda d: 'Compte tous les ' + d['obj'] + ' : ' + d['chacun'] + ' a la même chance d\'être pris'
         + ('e' if d['eux'] == 'elles' else '') + '.'),
    COND + ['4*a != t'],
)

# --- (b) ne pas ------------------------------------------------------------------------------
F3_B = variation(
    ENONCE + deux(lambda d: 'Quelle est la probabilité de **ne pas** prendre ' + d['un'] + ' '
                  + d['s'][0] + ' ?') + '\n\n$?$',
    VARS,
    [case('\\dfrac{{{eval:t-a}}}{{{t}}}',
          [('\\dfrac{{{a}}}{{{t}}}', deux(m_sorte), 'Probabilité de la sorte elle-même'),
           ('\\dfrac{3}{4}', deux(m_trois), 'Trois sortes sur quatre'),
           ('{{eval:t-a}}', deux(m_compte), 'Nombre au lieu d\'une probabilité')])],
    [TOTAL,
     deux(lambda d: 'Ne pas prendre ' + d['un'] + ' ' + d['s'][0] + ', c\'est prendre ' + d['autre']
          + ' : il y en a ${{t}} - {{a}} = {{eval:t-a}}$.')
     + ' La probabilité est $' + couleur('\\dfrac{{{eval:t-a}}}{{{t}}}') + '$.'],
    deux(lambda d: 'Ne pas prendre ' + d['un'] + ' ' + d['s'][0] + ', c\'est prendre ' + d['autre']
         + ' : combien y en a-t-il ?'),
    COND + ['4*a != t'],
)

# --- (c) ou ----------------------------------------------------------------------------------
F3_C = variation(
    ENONCE + deux(lambda d: 'Quelle est la probabilité de prendre ' + d['un'] + ' ' + d['s'][0]
                  + ' **ou** ' + d['s'][1] + ' ?') + '\n\n$?$',
    VARS,
    [case('\\dfrac{{{eval:a+b}}}{{{t}}}',
          [('\\dfrac{{{a}}}{{{t}}}', deux(m_une), 'Une seule sorte comptée'),
           ('\\dfrac{{{b}}}{{{t}}}', deux(m_autre), 'L\'autre sorte seule'),
           ('\\dfrac{{{eval:a+b}}}{{{eval:2*t}}}', deux(m_denom), 'Dénominateurs additionnés')])],
    [TOTAL,
     deux(lambda d: 'Les ' + d['obj'] + ' qui conviennent sont ' + d['ceux'] + ' ' + d['s'][0] + ' et '
          + d['ceux'] + ' ' + d['s'][1])
     + ' : il y en a ${{a}} + {{b}} = {{eval:a+b}}$. La probabilité est $'
     + couleur('\\dfrac{{{eval:a+b}}}{{{t}}}') + '$.'],
    deux(lambda d: 'Compte les ' + d['obj'] + ' qui conviennent : ' + d['ceux'] + ' ' + d['s'][0]
         + ' et ' + d['ceux'] + ' ' + d['s'][1] + '.'),
    COND,
)

V1 = {'q': 0, 'a': 3, 'b': 5, 'c': 2, 'd': 6, 't': 16}
V2 = {'q': 1, 'a': 4, 'b': 2, 'c': 7, 'd': 5, 't': 18}
B0 = D[0]
SPECS = [
    # (a)
    spec('3 fraises sur 16', 0, V1, 'correct', ['\\frac{3}{16}']),
    spec('Décimal exact 0,1875 accepté', 0, V1, 'correct', ['0{,}1875']),
    spec('4 billes rouges sur 18 : 2/9 réduite acceptée', 0, V2, 'correct', ['\\frac{2}{9}']),
    spec('Erreur prévue : 3/13', 0, V1, 'incorrect', ['\\frac{3}{13}'], m_autres(B0)),
    spec('Erreur prévue : 1/4', 0, V1, 'incorrect', ['\\frac{1}{4}'], m_quart(B0)),
    spec('Erreur prévue : 3', 0, V1, 'incorrect', ['3'], m_compte(B0)),
    # (b)
    spec('Ne pas fraise : 13/16', 1, V1, 'correct', ['\\frac{13}{16}']),
    spec('Ne pas rouge : 14/18 non réduite', 1, V2, 'correct', ['\\frac{14}{18}']),
    spec('Erreur prévue : 3/16 (la sorte elle-même)', 1, V1, 'incorrect', ['\\frac{3}{16}'], m_sorte(B0)),
    spec('Erreur prévue : 3/4', 1, V1, 'incorrect', ['\\frac{3}{4}'], m_trois(B0)),
    spec('Erreur prévue : 13', 1, V1, 'incorrect', ['13'], m_compte(B0)),
    # (c)
    spec('Fraise ou citron : 8/16', 2, V1, 'correct', ['\\frac{8}{16}']),
    spec('Fraise ou citron : 1/2 réduite', 2, V1, 'correct', ['\\frac{1}{2}']),
    spec('Rouge ou bleue : 6/18', 2, V2, 'correct', ['\\frac{6}{18}']),
    spec('Erreur prévue : 3/16 (une seule sorte)', 2, V1, 'incorrect', ['\\frac{3}{16}'], m_une(B0)),
    spec('Erreur prévue : 5/16 (l\'autre sorte)', 2, V1, 'incorrect', ['\\frac{5}{16}'], m_autre(B0)),
    spec('Erreur prévue : 8/32 (dénominateurs additionnés)', 2, V1, 'incorrect', ['\\frac{8}{32}'],
         m_denom(B0).replace('{{t}}', '16')),
]

MODELE = {
    'rangement': {'noeud': 'Probabilités > Expériences aléatoires > équiprobabilité', 'point': '6-187'},
    'title': 'Tirer au hasard : une sorte, ne pas, ou',
    'description': ('Quatre sortes d\'effectifs différents : probabilité de tirer une sorte, de ne pas '
                    'la tirer, de tirer une sorte ou une autre ; pièges : diviser par les autres, une '
                    'chance sur quatre sortes, additionner les dénominateurs'),
    'grades': ['6'],
    'level': 2,
    'delay': 60,
    'status': 'draft',
    'shared': {'blankDefaults': {'acceptDecimal': True}},
    'options': {'constraints': {'reducedFractions': 'off'}},
    'variations': [F3_A, F3_B, F3_C],
    'testSpecs': SPECS,
}

os.makedirs(DOSSIER, exist_ok=True)
chemin = os.path.join(DOSSIER, 'tirer-au-hasard-une-sorte-ne-pas-ou.json')
ancien = {}
if os.path.exists(chemin):
    with open(chemin, encoding='utf-8') as f:
        ancien = json.load(f)
if 'id' in ancien:
    MODELE = {'id': ancien['id'], **MODELE}
with open(chemin, 'w', encoding='utf-8') as f:
    json.dump(MODELE, f, ensure_ascii=False, indent=2)
    f.write('\n')
print('1 modèle écrit dans', chemin)

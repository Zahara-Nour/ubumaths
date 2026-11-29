"""Modèle neuf du chantier idees-2de-statistiques : N1 « Vocabulaire statistique ».

Phase 0 du 2026-11-29 (validée en bloc par David, journal docs/wip/idees-2de-statistiques-progress.md) :
population étudiée, caractère étudié, nature du caractère (qualitatif, quantitatif discret,
quantitatif continu). Idée reprise de 2S20-7 (listes déroulantes sur une feuille de tableur) ; chez
nous, une enquête décrite en une phrase et une case choix.

Ce vocabulaire n'a pas de point au BO, ni au collège ni en Seconde : le modèle est rangé SANS POINT,
niveau 2de (David l'a voulu pour la Seconde le 2026-11-20). Sous-notion « effectifs et fréquences »
(niveaux 1, 2, 5 et 6 pris en prod le 2026-11-29 : niveau 7).

Les erreurs typiques sont dans les specs (refusées) et dans le corrigé : une case choix ne porte pas
d'erreurs prévues (questions.md).

Usage : python3 docs/wip/questions/idees-2de-statistiques-neufs.py scripts/questions/idees-2de-statistiques-neufs
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
NOEUD = 'Statistiques > Représenter des données > effectifs et fréquences'


def modele(title, description, grades, level, delay, variations, specs, rangement):
    return {'rangement': rangement, 'title': title, 'description': description,
            'grades': grades, 'level': level, 'delay': delay, 'status': 'draft',
            'variations': variations, 'testSpecs': specs}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def case(attendue):
    return {'expectedAnswer': attendue}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    v = {'statement': statement, 'variables': variables, 'conditions': conditions or []}
    v['blanks'] = blanks
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi, 'variables': variables_,
            'expected': {'status': status}, 'answers': answers}


def texte_couleur(contenu):
    return '$' + PRIMAIRE + '{\\text{' + contenu + '}}$'


def selon(v, textes, k=0):
    if k == len(textes) - 1:
        return textes[k]
    return '{{if:' + v + '==' + str(k) + '|' + textes[k] + '|' + selon(v, textes, k + 1) + '}}'


def sel(v, valeurs):
    return '+'.join(f'({x})*(1-min(abs({v}-{k}),1))' for k, x in enumerate(valeurs))


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def choix(options, melanger=True):
    tete = [] if melanger else ['melanger: non']
    return bloc('choix', *tete, *['- ' + o for o in options])


def ecrire(nom, m):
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


# Une enquête par ligne : phrase, population, caractère, une valeur prise, une population trop
# large (ou voisine), un autre caractère des mêmes individus, nature (0 qualitatif, 1 quantitatif
# discret, 2 quantitatif continu), et pourquoi.
ENQUETES = [
    ('On a demandé leur pointure aux $28$ élèves d\'une classe de 2de.',
     'les $28$ élèves de la classe', 'la pointure', '$38$', 'tous les élèves du lycée',
     'l\'âge des élèves', 1, 'une pointure est un nombre, et elle ne prend que des valeurs isolées '
     '($37$, $37{,}5$, $38$… mais jamais $37{,}2$)'),
    ('Une médiathèque note le genre de chacun des livres empruntés ce samedi : roman, BD, documentaire…',
     'les livres empruntés ce samedi', 'le genre du livre', 'BD', 'tous les livres de la médiathèque',
     'le nombre de pages', 0, 'un genre est un mot, pas un nombre'),
    ('Une boulangerie pèse chacune des baguettes sorties du four ce matin.',
     'les baguettes sorties du four ce matin', 'la masse d\'une baguette', '$251$ g',
     'toutes les baguettes vendues en France', 'le prix d\'une baguette', 2,
     'une masse est un nombre qui peut prendre toutes les valeurs d\'un intervalle ($250{,}3$ g, '
     '$250{,}35$ g…)'),
    ('On a demandé à $500$ habitants d\'une ville comment ils vont au travail.',
     'les $500$ habitants interrogés', 'le moyen de transport', 'le bus', 'tous les habitants du pays',
     'la durée du trajet', 0, 'un moyen de transport est un mot, pas un nombre'),
    ('Un club de football compte les buts marqués à chacun de ses matchs de la saison.',
     'les matchs de la saison', 'le nombre de buts marqués', '$2$ buts', 'les joueurs du club',
     'le nombre de spectateurs', 1, 'un nombre de buts est un nombre entier : $0$, $1$, $2$…'),
    ('L\'infirmière du lycée mesure la taille de chaque élève de 2de.',
     'les élèves de 2de du lycée', 'la taille', '$1{,}68$ m', 'tous les adolescents de France',
     'la masse des élèves', 2, 'une taille est un nombre qui peut prendre toutes les valeurs d\'un '
     'intervalle ($1{,}681$ m, $1{,}6815$ m…)'),
]
NATURES = ['qualitatif', 'quantitatif discret', 'quantitatif continu']
N_ENQ = len(ENQUETES)
PHRASE = selon('q', [e[0] for e in ENQUETES])
POP, CAR, VAL, LARGE, AUTRE = (selon('q', [e[i] for e in ENQUETES]) for i in range(1, 6))
NAT = selon('q', [NATURES[e[6]] for e in ENQUETES])
POURQUOI = selon('q', [e[7] for e in ENQUETES])
DEF_POP = ('La **population** est l\'ensemble des individus sur lesquels porte l\'étude : ici, '
           'chaque individu est l\'un de ' + POP + '.')
DEF_CAR = ('Le **caractère** est ce que l\'on observe ou mesure sur chaque individu : ici, ' + CAR + '.')

# (0) la population étudiée
V0 = variation(
    PHRASE + '\n\nQuelle est la population étudiée ?\n\n' + choix([POP, CAR, VAL, LARGE]),
    [var('q', f'0..{N_ENQ - 1}')],
    [case('0')],
    [DEF_POP,
     '« ' + CAR + ' » est le caractère, « ' + VAL + ' » une valeur qu\'il peut prendre, et « ' + LARGE
     + ' » ne sont pas ceux sur qui porte l\'étude.',
     'La population étudiée : ' + POP + '.'],
    'La population, ce sont les individus sur lesquels porte l\'étude : qui, ou quoi, a-t-on interrogé, '
    'pesé ou compté ?',
)
# (1) le caractère étudié
V1 = variation(
    PHRASE + '\n\nQuel est le caractère étudié ?\n\n' + choix([CAR, POP, VAL, AUTRE]),
    [var('q', f'0..{N_ENQ - 1}')],
    [case('0')],
    [DEF_CAR,
     '« ' + POP + ' » est la population, « ' + VAL + ' » une valeur du caractère, et « ' + AUTRE
     + ' » n\'est pas relevé dans cette enquête.',
     'Le caractère étudié : ' + CAR + '.'],
    'Le caractère, c\'est ce que l\'on relève sur chaque individu, pas les individus eux-mêmes ni une '
    'des réponses.',
)
# (2) la nature du caractère
V2 = variation(
    PHRASE + '\n\nLe caractère étudié, ' + CAR + ', est :\n\n' + choix(NATURES, melanger=False),
    [var('q', f'0..{N_ENQ - 1}'), var('z', 'eval:' + sel('q', [str(e[6]) for e in ENQUETES]))],
    [case('{{z}}')],
    ['Un caractère est **qualitatif** quand ses valeurs sont des mots (une couleur, un genre…), '
     '**quantitatif** quand ce sont des nombres. Un caractère quantitatif est **discret** s\'il ne prend '
     'que des valeurs isolées, **continu** s\'il peut prendre toutes les valeurs d\'un intervalle.',
     'Ici, ' + POURQUOI + ' : le caractère est ' + texte_couleur(NAT) + '.'],
    'Ses valeurs sont-elles des mots ou des nombres ? Si ce sont des nombres, peut-on en trouver un '
    'entre deux valeurs aussi proches qu\'on veut ?',
)

SPECS = [
    spec('Pointure : les 28 élèves', 0, {'q': '0'}, 'correct', ['0']),
    spec('Erreur : le caractère pris pour la population', 0, {'q': '0'}, 'incorrect', ['1']),
    spec('Erreur : une valeur (38) prise pour la population', 0, {'q': '0'}, 'incorrect', ['2']),
    spec('Erreur : tous les élèves du lycée (trop large)', 0, {'q': '0'}, 'incorrect', ['3']),
    spec('Baguettes : celles du matin', 0, {'q': '2'}, 'correct', ['0']),
    spec('Livres : le genre', 1, {'q': '1'}, 'correct', ['0']),
    spec('Erreur : la population prise pour le caractère', 1, {'q': '1'}, 'incorrect', ['1']),
    spec('Erreur : BD (une valeur) prise pour le caractère', 1, {'q': '1'}, 'incorrect', ['2']),
    spec('Erreur : un autre caractère (nombre de pages)', 1, {'q': '1'}, 'incorrect', ['3']),
    spec('Buts : le nombre de buts', 1, {'q': '4'}, 'correct', ['0']),
    spec('Genre : qualitatif', 2, {'q': '1'}, 'correct', ['0']),
    spec('Erreur : genre dit quantitatif', 2, {'q': '1'}, 'incorrect', ['1']),
    spec('Pointure : quantitatif discret', 2, {'q': '0'}, 'correct', ['1']),
    spec('Erreur : pointure dite continue', 2, {'q': '0'}, 'incorrect', ['2']),
    spec('Masse : quantitatif continu', 2, {'q': '2'}, 'correct', ['2']),
    spec('Erreur : masse dite discrète', 2, {'q': '2'}, 'incorrect', ['1']),
    spec('Transport : qualitatif', 2, {'q': '3'}, 'correct', ['0']),
    spec('Buts : quantitatif discret', 2, {'q': '4'}, 'correct', ['1']),
    spec('Taille : quantitatif continu', 2, {'q': '5'}, 'correct', ['2']),
]

ecrire('n1-vocabulaire-statistique', modele(
    'Vocabulaire statistique : population, caractère',
    'Dans une enquête décrite en une phrase, choisir la population étudiée, le caractère étudié, puis '
    'dire si le caractère est qualitatif, quantitatif discret ou quantitatif continu ; pièges : le '
    'caractère pris pour la population, une valeur prise pour le caractère, une pointure dite continue',
    ['2'], 7, 45, [V0, V1, V2], SPECS, {'noeud': NOEUD, 'point': None}))
print('Modèle neuf écrit : n1-vocabulaire-statistique (3 variations, 19 specs)')

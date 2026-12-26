"""Écrit les 20 modèles neufs du chantier series-6e-decimaux (6e, « Écrire plus précis que l'unité :
les nombres décimaux ») dans scripts/questions/6e-series-decimaux/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-6e-decimaux-progress.md, section
« Lot des modèles : phase 0 », groupes A à J.

Formes (comme le lot series-tspe-vecteurs) :
- Cours : cartes à retourner (C1, C2, C5, C7, C9 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C3, C6, C8, C10 : `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans calcul (case choix mélangée, la bonne proposition écrite
  en premier, index 0), ou étapes à ranger (M2, M8 : `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
- Problème (P1) : choix ou rangement en contexte.
Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune case à saisie : pas d'erreur
prévue à écrire (cases choix et ranger), les pièges sont les propositions fausses.

Rangement : chaque modèle sous le nœud de son point (relevé en prod le 2026-12-13).
Décimaux écrits avec un point dans `$…$` (rendus avec la virgule), espaces fines `\\,` dès 4 chiffres.

Usage : python3 docs/wip/questions/series-6e-decimaux.py scripts/questions/6e-series-decimaux
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-tspe-vecteurs)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['6'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def tirage(v, variables, conditions):
    if variables:
        v['variables'] = [{'name': n, 'expression': e} for n, e in variables]
    if conditions:
        v['conditions'] = conditions
    return v


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def ranger(enonce, etapes, steps, hint, variables=None, conditions=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect',
                variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


N_NC = 'Nombres et calculs'
N_ENT_DEC = N_NC + ' > Entiers : numération > décomposition'
N_ENT_ECR = N_NC + ' > Entiers : numération > écritures'
N_DEC = N_NC + ' > Décimaux : numération'
N_DEC_DEC = N_DEC + ' > décomposition'
N_DROITE = N_DEC + ' > droite graduée'
N_ORDRE = N_DEC + ' > ordre'
N_ARR = N_DEC + ' > arrondis et ordres de grandeur'
N_ENC = N_DEC + ' > encadrement'

PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('3.47') → \\textcolor{…}{3.47}."""
    return PRIM + '{' + x + '}'


# Ordre affiché des étapes à ranger (ranger-attendus.ts, specs à variables fixées), relevé
# le 2026-12-13.
ORDRE_M2 = ['3', '0', '1', '2']
ORDRE_M8 = ['3', '0', '1', '2']
ORDRE_P1 = ['2', '0', '1']


# =============================================================================================
# A. Chiffres et rangs · Cours
# =============================================================================================

# C1 — carte, 6-102
VERSO_C1 = [
    r'Le **tableau des rangs** : … milliers, centaines, dizaines, **unités** | **dixièmes**,'
    r' **centièmes**, **millièmes**. La virgule se place juste après le chiffre des unités.',
    r'$1$ unité $= 10$ dixièmes $= 100$ centièmes $= 1\,000$ millièmes ; $1$ dixième'
    r' $= 10$ centièmes ; $1$ centième $= 10$ millièmes.',
    r'**Chaque rang vaut $10$ fois celui qui est juste à sa droite.** Dans $3.47$ : $3$ unités,'
    r' $4$ dixièmes, $7$ centièmes.']
ajouter('C1-cours-carte-les-rangs', modele(
    'Cours : les rangs d\'un nombre décimal, du millier au millième', N_DEC_DEC, '6-102', 1,
    [carte_v('Quels sont les rangs d\'un nombre décimal, du millier au millième ? Que vaut un rang'
             ' par rapport à celui de droite ?', VERSO_C1,
             'Pense au tableau de numération, de part et d\'autre de la virgule.'),
     carte_v('Combien de dixièmes, de centièmes, de millièmes dans une unité ?', VERSO_C1,
             'Chaque rang vaut $10$ fois celui de droite.')],
    [], 'Carte de cours : tableau des rangs du millier au millième, liens entre unités, dixièmes,'
    ' centièmes et millièmes', cours=True, carte=True))

# C2 — carte, 6-104
VERSO_C2 = [
    r'Un **nombre décimal** peut s\'écrire avec une **fraction décimale** (dénominateur $10$,'
    r' $100$, $1\,000$…) ou avec une **virgule** : $\dfrac{347}{100}=3.47$.',
    r'Dans $3.47$, la **partie entière** est $3$ et la **partie décimale** est $0.47$ ($47$'
    r' centièmes).',
    r'Un **entier** est aussi un nombre décimal : $5=\dfrac{50}{10}=5.0$.']
ajouter('C2-cours-carte-nombre-decimal', modele(
    'Cours : écriture fractionnaire et écriture à virgule d\'un nombre décimal', N_DEC, '6-104', 1,
    [carte_v('Qu\'est-ce qu\'un nombre décimal ? Quelles sont ses deux écritures ?', VERSO_C2,
             'Pense aux fractions de dénominateur $10$, $100$, $1\\,000$.'),
     carte_v('Dans $3.47$, quelle est la partie entière ? la partie décimale ? Un entier est-il un'
             ' nombre décimal ?', VERSO_C2, 'La virgule sépare les deux parties.')],
    [], 'Carte de cours : fraction décimale et écriture à virgule, partie entière et partie décimale,'
    ' un entier est un décimal', cours=True, carte=True))

# C3 — vrai ou faux, 6-101
H_C3 = 'Écris le nombre dans le tableau des rangs : unités, dixièmes, centièmes.'
ajouter('C3-cours-vrai-faux-chiffres-et-rangs', modele(
    'Cours : vrai ou faux sur les chiffres et les rangs d\'un décimal', N_ENT_DEC, '6-101', 1,
    [vrai_faux('Dans le nombre ${{a}}.{{b}}{{c}}$, le chiffre des centièmes est ${{b}}$.', False,
               [r'Dans ${{a}}.{{b}}{{c}}$ : ${{a}}$ unités, ${{b}}$ dixièmes et $' + P('{{c}}')
                + r'$ centièmes. ${{b}}$ est le chiffre des **dixièmes**.'], H_C3,
               [('a', '1..9'), ('b', '2..9'), ('c', '2..9')], ['b!=c']),
     vrai_faux('${{a}}.{{b}}0={{a}}.{{b}}$', True,
               [r'${{a}}.{{b}}0$, c\'est ${{a}}$ unités, ${{b}}$ dixièmes et $0$ centième : le zéro'
                r' à droite de la partie décimale ne change rien.'], H_C3,
               [('a', '1..9'), ('b', '2..9')]),
     vrai_faux('$0.{{b}}=\\dfrac{ {{b}} }{100}$', False,
               [r'$0.{{b}}$, c\'est ${{b}}$ **dixièmes** : $0.{{b}}=' + P(r'\dfrac{ {{b}} }{10}')
                + r'$. $\dfrac{ {{b}} }{100}=0.0{{b}}$.'], H_C3, [('b', '2..9')]),
     vrai_faux('${{a}}.0{{b}}={{a}}.{{b}}$', False,
               [r'${{a}}.0{{b}}$ a $0$ dixième et ${{b}}$ centièmes ; ${{a}}.{{b}}$ a ${{b}}$'
                r' dixièmes. Le zéro **entre** la virgule et ${{b}}$ compte : $' + P('{{a}}.0{{b}}<{{a}}.{{b}}')
                + '$.'], H_C3, [('a', '1..9'), ('b', '2..9')])],
    specs_vf(0, False, {'a': 3, 'b': 5, 'c': 2}) + specs_vf(1, True, {'a': 4, 'b': 7})
    + specs_vf(2, False, {'b': 3}) + specs_vf(3, False, {'a': 4, 'b': 7}),
    'Vrai ou faux : chiffre des centièmes, zéro à droite, dixièmes et fraction décimale, zéro'
    ' intercalé (nombres tirés)', cours=True, delay=30))


# =============================================================================================
# B. Chiffres et rangs · Méthodes
# =============================================================================================

# M1 — choix, 6-101
H_M1 = ('« Le chiffre des … » est un seul chiffre ; « le nombre de … » compte tout ce qu\'il y a'
        ' jusqu\'à ce rang.')
ajouter('M1-methode-nombre-de-ou-chiffre-des', modele(
    'Méthode : trouver le nombre de dizaines, de centaines ou de dixièmes', N_ENT_DEC, '6-101', 1,
    [choix('Pour trouver le **nombre de {{if:r==0|dizaines|centaines}}** dans $4\\,567.8$, que'
           ' faire ?', 'Garder tous les chiffres jusqu\'à celui des {{if:r==0|dizaines|centaines}}',
           ['Lire seulement le chiffre des {{if:r==0|dizaines|centaines}}',
            'Compter les chiffres du nombre',
            'Arrondir le nombre {{if:r==0|à la dizaine|à la centaine}}'],
           [r'Dans $4\,567.8$, le chiffre des {{if:r==0|dizaines est $6$|centaines est $5$}} : c\'est'
            r' **un seul** chiffre.',
            r'Le **nombre** de {{if:r==0|dizaines|centaines}} compte aussi celles que contiennent'
            r' les rangs plus à gauche ({{if:r==0|centaines et milliers|milliers}}) : on garde tous'
            r' les chiffres jusqu\'à ce rang, $' + P('{{if:r==0|456|45}}') + r'$.'], H_M1,
           [('r', '0|1')]),
     choix('Pour trouver le **nombre de dixièmes** dans $3.47$, que faire ?',
           'Garder tous les chiffres jusqu\'à celui des dixièmes, sans la virgule',
           ['Lire seulement le chiffre des dixièmes', 'Compter les chiffres après la virgule',
            'Arrondir le nombre au dixième'],
           [r'Le chiffre des dixièmes de $3.47$ est $4$ : c\'est un seul chiffre.',
            r'Une unité vaut $10$ dixièmes : $3$ unités et $4$ dixièmes font $' + P('34')
            + r'$ dixièmes. On garde tous les chiffres jusqu\'aux dixièmes.'], H_M1)],
    specs_choix(0, 'tous les chiffres jusqu\'au rang',
                ['seul chiffre du rang', 'compter les chiffres', 'arrondir'], {'r': 0})
    + specs_choix(0, 'centaines : tous les chiffres', ['seul chiffre', 'compter', 'arrondir'],
                  {'r': 1})
    + specs_choix(1, 'dixièmes : tous les chiffres', ['seul chiffre', 'compter', 'arrondir']),
    'Choix de la démarche : nombre de dizaines ou de centaines d\'un nombre, nombre de dixièmes d\'un'
    ' décimal (pièges : le seul chiffre du rang, compter les chiffres, arrondir)', delay=45))

# M3 — choix, 6-104
H_M3 = 'Un nombre décimal s\'écrit avec une fraction de dénominateur $10$, $100$, $1\\,000$…'
ajouter('M3-methode-fraction-decimale', modele(
    'Méthode : reconnaître qu\'une fraction est un nombre décimal', N_DEC, '6-104', 2,
    [choix('Pour savoir si $\\dfrac{7}{20}$ est un nombre décimal, que chercher ?',
           'Une fraction égale de dénominateur $10$, $100$ ou $1\\,000$',
           ['Si le numérateur $7$ est pair', 'Si $20$ est un multiple de $10$',
            'Si $7$ divisé par $20$ donne un nombre entier'],
           [r'On cherche une **fraction décimale** égale : $20\times5=100$.',
            r'$\dfrac{7}{20}=\dfrac{35}{100}=' + P('0.35') + r'$ : c\'est un nombre décimal.'], H_M3),
     choix('Pour savoir si $\\dfrac{3}{25}$ est un nombre décimal, que chercher ?',
           'Une fraction égale de dénominateur $10$, $100$ ou $1\\,000$',
           ['Si le numérateur $3$ est pair', 'Si $25$ est un multiple de $10$',
            'Si $3$ divisé par $25$ donne un nombre entier'],
           [r'On cherche une **fraction décimale** égale : $25\times4=100$.',
            r'$\dfrac{3}{25}=\dfrac{12}{100}=' + P('0.12') + r'$ : c\'est un nombre décimal.'], H_M3)],
    specs_choix(0, 'fraction décimale égale', ['numérateur pair', 'multiple de 10', 'division entière'])
    + specs_choix(1, 'fraction décimale égale',
                  ['numérateur pair', 'multiple de 10', 'division entière']),
    'Choix de la démarche : une fraction est décimale si elle est égale à une fraction de dénominateur'
    ' 10, 100 ou 1 000 (7/20, 3/25)', delay=45))


# =============================================================================================
# C. Lire et écrire les nombres · Méthodes
# =============================================================================================

# M2 — étapes à ranger, 6-101
ajouter('M2-methode-ecrire-en-chiffres', modele(
    'Méthode : écrire en chiffres un nombre décimal donné en lettres', N_ENT_DEC, '6-101', 2,
    [ranger('Pour écrire en chiffres « trois mille quarante et une unités et cinq centièmes », range'
            ' les étapes dans l\'ordre.',
            ['Couper au mot « mille » : « trois mille » | « quarante et une unités » | « cinq'
             ' centièmes ».',
             'Écrire la classe des mille : $3$.',
             'Écrire la classe des unités sur trois chiffres : $041$.',
             'Écrire la partie décimale au bon rang, cinq centièmes : $05$.'],
            [r'On découpe d\'abord le nombre en classes, au mot « mille ».',
             r'Classe des mille : $3$ ; classe des unités sur **trois** chiffres : $041$ (le zéro des'
             r' centaines ne s\'oublie pas).',
             r'Cinq **centièmes** : $0$ dixième, $5$ centièmes. Le nombre s\'écrit $'
             + P(r'3\,041.05') + '$.'],
            'Commence par repérer le mot « mille », puis écris chaque classe sur trois chiffres.')],
    specs_ranger(0, ORDRE_M2),
    'Étapes à ranger : écrire en chiffres « trois mille quarante et une unités et cinq centièmes »'
    ' (classes, zéro des centaines, rang des centièmes)', delay=60))

# M5 — choix, 6-103
H_M5 = 'Chaque classe (milliards, millions, mille, unités) s\'écrit avec trois chiffres.'
ajouter('M5-methode-classe-vide', modele(
    'Méthode : une classe vide dans l\'écriture d\'un grand nombre', N_ENT_ECR, '6-103', 2,
    [choix('Pour écrire en chiffres « trois milliards quarante millions », que faire de la classe des'
           ' mille, qui est vide ?', 'L\'écrire avec trois zéros : $000$',
           ['La sauter', 'L\'écrire avec un seul zéro : $0$', 'L\'écrire avec deux zéros : $00$'],
           [r'Toutes les classes s\'écrivent sur trois chiffres, même vides.',
            r'Milliards : $3$ ; millions : $040$ ; mille : $' + P('000') + r'$ ; unités : $000$.'
            r' Le nombre s\'écrit $3\,040\,000\,000$.'], H_M5),
     choix('Pour écrire en chiffres « cinq milliards deux cent mille », que faire de la classe des'
           ' millions, qui est vide ?', 'L\'écrire avec trois zéros : $000$',
           ['La sauter', 'L\'écrire avec un seul zéro : $0$', 'L\'écrire avec deux zéros : $00$'],
           [r'Toutes les classes s\'écrivent sur trois chiffres, même vides.',
            r'Milliards : $5$ ; millions : $' + P('000') + r'$ ; mille : $200$ ; unités : $000$.'
            r' Le nombre s\'écrit $5\,000\,200\,000$.'], H_M5)],
    specs_choix(0, 'trois zéros', ['sauter', 'un zéro', 'deux zéros'])
    + specs_choix(1, 'trois zéros', ['sauter', 'un zéro', 'deux zéros']),
    'Choix de la démarche : écrire une classe vide (mille, millions) avec trois zéros dans un grand'
    ' nombre (pièges : la sauter, un ou deux zéros)', delay=45))


# =============================================================================================
# D. Demi-droite graduée · Cours
# =============================================================================================

# C5 — carte, 6-108
VERSO_C5 = [
    r'Une **demi-droite graduée** a une **origine**, notée $0$, et une **unité** reportée'
    r' régulièrement.',
    r'Chaque point est repéré par un nombre, son **abscisse**. On lit ce que vaut un petit'
    r' intervalle avant de lire une abscisse.',
    r'**Plus un point est à droite, plus son abscisse est grande.**']
ajouter('C5-cours-carte-demi-droite-graduee', modele(
    'Cours : origine, unité et abscisse sur une demi-droite graduée', N_DROITE, '6-108', 1,
    [carte_v('Qu\'est-ce qu\'une demi-droite graduée ? Qu\'est-ce que l\'abscisse d\'un point ?',
             VERSO_C5, 'Une origine, une unité reportée régulièrement.'),
     carte_v('Sur une demi-droite graduée, comment se rangent les abscisses des points ?', VERSO_C5,
             'Regarde de gauche à droite.')],
    [], 'Carte de cours : origine, unité, abscisse ; plus un point est à droite, plus son abscisse est'
    ' grande', cours=True, carte=True))

# C6 — vrai ou faux, 6-108
H_C6 = 'Regarde comment l\'unité est partagée avant de dire ce que vaut un petit intervalle.'
ajouter('C6-cours-vrai-faux-demi-droite-graduee', modele(
    'Cours : vrai ou faux sur la demi-droite graduée', N_DROITE, '6-108', 1,
    [vrai_faux('Sur une demi-droite graduée, plus un point est à droite, plus son abscisse est'
               ' grande.', True,
               [r'Les abscisses augmentent en allant vers la droite, à partir de l\'origine $0$.'],
               H_C6),
     vrai_faux('Sur une demi-droite graduée, un petit intervalle vaut toujours $0.1$.', False,
               [r'Cela dépend de la graduation : si l\'unité est partagée en $5$, un petit intervalle'
                r' vaut $1\div5=' + P('0.2') + r'$ ; en $100$, il vaut $0.01$.'], H_C6),
     vrai_faux('Si l\'unité est partagée en $10$ petits intervalles égaux, chacun vaut $0.1$.', True,
               [r'$1\div10=0.1$ : chaque petit intervalle vaut un dixième.'], H_C6)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : sens de la demi-droite, valeur d\'un petit intervalle (pas toujours 0,1), unité'
    ' partagée en 10', cours=True, delay=30))


# =============================================================================================
# E. Demi-droite graduée · Méthodes
# =============================================================================================

# M6 — choix, 6-108
H_M6 = 'Compte les petits intervalles, pas les traits, entre deux nombres écrits.'
DROITE_M6_0 = '```line\nstart: 2\nend: 3.4\nstep: 0.2\nmajor: 5\nlabels: 2, 3\n```\n\n'
DROITE_M6_1 = '```line\nstart: 0.3\nend: 0.42\nstep: 0.01\nmajor: 10\nlabels: 0.3, 0.4\n```\n\n'
AUTRES_M6 = ['Diviser l\'écart entre deux nombres écrits par le nombre de traits entre eux',
             'Un petit intervalle vaut toujours $0.1$',
             'Prendre l\'écart entre deux nombres écrits']
ajouter('M6-methode-valeur-d-un-petit-intervalle', modele(
    'Méthode : trouver ce que vaut un petit intervalle d\'une graduation', N_DROITE, '6-108', 2,
    [choix(DROITE_M6_0 + 'Sur cette demi-droite graduée, comment trouver ce que vaut un petit'
           ' intervalle ?',
           'Diviser l\'écart entre deux nombres écrits par le nombre de petits intervalles entre eux',
           AUTRES_M6,
           [r'Entre $2$ et $3$, l\'écart est $1$ et il y a $5$ petits intervalles (mais $6$ traits).',
            r'Un petit intervalle vaut $1\div5=' + P('0.2') + '$.'], H_M6),
     choix(DROITE_M6_1 + 'Sur cette demi-droite graduée, comment trouver ce que vaut un petit'
           ' intervalle ?',
           'Diviser l\'écart entre deux nombres écrits par le nombre de petits intervalles entre eux',
           AUTRES_M6,
           [r'Entre $0.3$ et $0.4$, l\'écart est $0.1$ et il y a $10$ petits intervalles.',
            r'Un petit intervalle vaut $0.1\div10=' + P('0.01') + '$.'], H_M6)],
    specs_choix(0, 'écart ÷ intervalles', ['écart ÷ traits', 'toujours 0,1', 'l\'écart'])
    + specs_choix(1, 'écart ÷ intervalles', ['écart ÷ traits', 'toujours 0,1', 'l\'écart']),
    'Choix de la démarche, droite dessinée : valeur d\'un petit intervalle = écart ÷ nombre'
    ' d\'intervalles (unité en 5, dixième en 10)', delay=45))

# M7 — choix, 6-107
ajouter('M7-methode-placer-au-centieme', modele(
    'Méthode : placer un nombre au centième sur une droite graduée en dixièmes', N_DROITE, '6-107', 2,
    [choix('```line\nstart: 3\nend: 4\nstep: 0.1\nmajor: 10\nlabels: 3, 4\n```\n\n'
           'Pour placer $3.47$ sur cette demi-droite graduée en dixièmes, que faire ?',
           'Agrandir l\'intervalle entre $3.4$ et $3.5$ et le partager en $10$',
           ['Le placer sur la graduation $3.4$', 'Le placer sur la graduation $3.5$',
            'Le placer au milieu de $3$ et de $4$'],
           [r'$3.4<3.47<3.5$ : le point est entre deux graduations, au centième près.',
            r'On **agrandit** (zoom) l\'intervalle de $3.4$ à $3.5$ et on le partage en $10$ : chaque'
            r' petit intervalle vaut $0.01$, et $3.47$ est à $' + P('7') + r'$ petits intervalles'
            r' de $3.4$.'],
           'Entre quelles graduations de dixième se trouve $3.47$ ?')],
    specs_choix(0, 'zoom entre 3,4 et 3,5', ['sur 3,4', 'sur 3,5', 'milieu de 3 et 4']),
    'Choix de la démarche : placer 3,47 sur une droite graduée en dixièmes par un zoom entre 3,4 et'
    ' 3,5', delay=45))


# =============================================================================================
# F. Comparer et ranger · Cours
# =============================================================================================

# C7 — carte, 6-109
VERSO_C7 = [
    r'On compare d\'abord les **parties entières**. Si elles sont égales, on compare les chiffres'
    r' **rang par rang** : dixièmes, puis centièmes, puis millièmes.',
    r'Des **zéros ajoutés à droite** de la partie décimale ne changent pas le nombre :'
    r' $2.5=2.50$. Cela permet de comparer $4.7=4.70$ et $4.25$.',
    r'⚠️ On ne compare pas les parties décimales comme des entiers : $3.9>3.15$, même si $15>9$.']
ajouter('C7-cours-carte-comparer-deux-decimaux', modele(
    'Cours : comparer deux nombres décimaux rang par rang', N_ORDRE, '6-109', 1,
    [carte_v('Comment comparer deux nombres décimaux ?', VERSO_C7,
             'Commence par les parties entières.'),
     carte_v('Peut-on ajouter des zéros à droite d\'un décimal ? À quoi cela sert-il pour'
             ' comparer ?', VERSO_C7, 'Pense à $2.5$ et $2.50$.')],
    [], 'Carte de cours : parties entières puis rang par rang, zéros à droite, piège de la partie'
    ' décimale lue comme un entier', cours=True, carte=True))

# C8 — vrai ou faux, 6-109
H_C8 = 'Compare les parties entières, puis les dixièmes, puis les centièmes.'
ajouter('C8-cours-vrai-faux-comparer', modele(
    'Cours : vrai ou faux sur la comparaison des décimaux', N_ORDRE, '6-109', 1,
    [vrai_faux('$3.15>3.9$ car $15>9$.', False,
               [r'Parties entières égales ; dixièmes : $1<9$. Donc $' + P('3.15<3.9')
                + r'$ : on ne compare pas les parties décimales comme des entiers.'], H_C8),
     vrai_faux('$2.5=2.50$', True,
               [r'$2.50$, c\'est $2$ unités, $5$ dixièmes et $0$ centième : le même nombre que'
                r' $2.5$.'], H_C8),
     vrai_faux('De deux nombres décimaux, celui qui s\'écrit avec le plus de chiffres est le plus'
               ' grand.', False,
               [r'Contre-exemple : ${{a}}.{{b}}{{c}}$ a plus de chiffres que ${{a}}.{{eval:b+1}}$,'
                r' mais ses dixièmes sont plus petits ($' + '{{b}}<{{eval:b+1}}' + r'$) : $'
                + P('{{a}}.{{b}}{{c}}<{{a}}.{{eval:b+1}}') + '$.'], H_C8,
               [('a', '1..9'), ('b', '1..8'), ('c', '1..9')])],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False, {'a': 4, 'b': 2, 'c': 5}),
    'Vrai ou faux : partie décimale lue comme un entier, zéro à droite, nombre de chiffres'
    ' (contre-exemple tiré)', cours=True, delay=30))


# =============================================================================================
# G. Comparer et ranger · Méthodes
# =============================================================================================

# M8 — étapes à ranger, 6-109 ; nombres tirés : x = a,dcm et y = a,d(c+1)
X_M8 = '{{a}}.{{d}}{{c}}{{m}}'
Y_M8 = '{{a}}.{{d}}{{eval:c+1}}'
ajouter('M8-methode-comparer-en-etapes', modele(
    'Méthode : comparer deux décimaux en étapes', N_ORDRE, '6-109', 2,
    [ranger('Pour comparer $' + X_M8 + '$ et $' + Y_M8 + '$, range les étapes dans l\'ordre.',
            ['Les parties entières sont égales : ${{a}}$.',
             'Les chiffres des dixièmes sont égaux : ${{d}}$.',
             'Chiffres des centièmes : ${{c}}<{{eval:c+1}}$.',
             'Donc $' + X_M8 + '<' + Y_M8 + '$.'],
            [r'Parties entières égales, puis dixièmes égaux : on passe aux centièmes.',
             r'${{c}}<{{eval:c+1}}$, donc $' + P(X_M8 + '<' + Y_M8) + r'$, même si $' + X_M8
             + r'$ a plus de chiffres.'],
            'Compare d\'abord les parties entières, puis les chiffres rang par rang.',
            [('a', '2..30'), ('d', '0..9'), ('c', '0..3'), ('m', '1..9')])],
    specs_ranger(0, ORDRE_M8, {'a': 12, 'd': 3, 'c': 0, 'm': 7}),
    'Étapes à ranger : comparer a,dcm et a,d(c+1) (parties entières, dixièmes, centièmes, conclusion),'
    ' nombres tirés', delay=60))

# M9 — choix, 6-109
H_M9 = 'Compare les chiffres rang par rang, en commençant par les dixièmes.'
ajouter('M9-methode-quel-raisonnement-pour-comparer', modele(
    'Méthode : choisir le bon raisonnement pour comparer deux décimaux', N_ORDRE, '6-109', 2,
    [choix('On compare $4.7$ et $4.25$. Quel raisonnement est juste ?',
           '$7$ dixièmes $>$ $2$ dixièmes, donc $4.7>4.25$',
           ['$25>7$, donc $4.25>4.7$', '$4.25$ a plus de chiffres, donc $4.25>4.7$',
            'On ne peut pas comparer : ils n\'ont pas autant de chiffres après la virgule'],
           [r'Parties entières égales : $4$. Dixièmes : $7>2$.',
            r'Donc $' + P('4.7>4.25') + r'$. On peut écrire $4.7=4.70$ : $70$ centièmes $>25$'
            r' centièmes.'], H_M9),
     choix('On compare $8.3$ et $8.125$. Quel raisonnement est juste ?',
           '$3$ dixièmes $>$ $1$ dixième, donc $8.3>8.125$',
           ['$125>3$, donc $8.125>8.3$', '$8.125$ a plus de chiffres, donc $8.125>8.3$',
            'On ne peut pas comparer : ils n\'ont pas autant de chiffres après la virgule'],
           [r'Parties entières égales : $8$. Dixièmes : $3>1$.',
            r'Donc $' + P('8.3>8.125') + r'$. On peut écrire $8.3=8.300$ : $300$ millièmes $>125$'
            r' millièmes.'], H_M9)],
    specs_choix(0, 'dixièmes', ['25 > 7', 'plus de chiffres', 'impossible'])
    + specs_choix(1, 'dixièmes', ['125 > 3', 'plus de chiffres', 'impossible']),
    'Choix du bon raisonnement : 4,7 et 4,25 ; 8,3 et 8,125 (pièges : partie décimale lue comme un'
    ' entier, nombre de chiffres, « impossible »)', delay=45))


# =============================================================================================
# H. Comparer et ranger · Problèmes
# =============================================================================================

# P1 — en contexte, 6-110
ajouter('P1-probleme-classer-en-contexte', modele(
    'Problème : classer des sauts, des temps et des prix', N_ORDRE, '6-110', 2,
    [choix('Au saut en longueur, Léa a sauté $4.08$ m, Tom $4.8$ m et Inès $4.75$ m. Qui a sauté le'
           ' plus loin ?', 'Tom', ['Inès', 'Léa'],
           [r'Parties entières égales : $4$. Dixièmes : $0$ pour Léa, $8$ pour Tom, $7$ pour Inès.',
            r'$4.08<4.75<4.8$ : c\'est ' + P(r'\text{Tom}').join(['$', '$'])
            + r' qui a sauté le plus loin.'],
           'Compare les parties entières, puis les dixièmes.'),
     ranger('Au $100$ m, Noé a couru en $12.35$ s, Sam en $12.4$ s et Zoé en $12.305$ s. Range-les'
            ' du premier arrivé au dernier.',
            ['Zoé ($12.305$ s)', 'Noé ($12.35$ s)', 'Sam ($12.4$ s)'],
            [r'Le premier arrivé a le temps **le plus petit**.',
             r'Parties entières égales ; dixièmes : $3$, $3$ et $4$ ; centièmes de $12.305$ et'
             r' $12.35$ : $0<5$.',
             r'$' + P(r'12.305<12.35<12.4') + r'$ : Zoé, puis Noé, puis Sam.'],
            'Qui arrive le premier : le temps le plus grand ou le plus petit ?'),
     choix('Au marché, les pommes coûtent $2.9$ € le kilo, les poires $2.85$ € et les prunes $2.58$ €.'
           ' Quel fruit est le moins cher au kilo ?', 'Les prunes', ['Les pommes', 'Les poires'],
           [r'Parties entières égales : $2$. Dixièmes : $9$, $8$ et $5$.',
            r'$2.58<2.85<2.9$ : ' + P(r'\text{les prunes}').join(['$', '$'])
            + r' sont les moins chères.'],
           'Compare les prix rang par rang, en commençant par les unités.')],
    specs_choix(0, 'Tom', ['Inès (75 > 8)', 'Léa']) + specs_ranger(1, ORDRE_P1)
    + specs_choix(2, 'prunes', ['pommes (9 < 85)', 'poires']),
    'Comparer et ranger en contexte : saut en longueur (le plus loin), temps d\'une course (du premier'
    ' au dernier), prix au kilo (le moins cher)', delay=60))


# =============================================================================================
# I. Arrondir et encadrer · Cours
# =============================================================================================

# C9 — carte, 6-111
VERSO_C9 = [
    r'**Encadrer au dixième** : $3.4<3.47<3.5$, deux dixièmes qui se suivent.',
    r'L\'**arrondi** au dixième est la borne **la plus proche** : on regarde le chiffre suivant'
    r' (les centièmes). S\'il vaut $5$ ou plus, on prend la borne du dessus : l\'arrondi de $3.47$'
    r' au dixième est $3.5$.',
    r'Entre deux décimaux différents, on peut toujours en **intercaler** un autre : entre $3.4=3.40$'
    r' et $3.5=3.50$, il y a $3.41$, $3.45$…']
ajouter('C9-cours-carte-arrondir-et-encadrer', modele(
    'Cours : encadrer, arrondir et intercaler un nombre décimal', N_ARR, '6-111', 1,
    [carte_v('Comment encadrer un décimal au dixième ? Comment l\'arrondir au dixième ?', VERSO_C9,
             'Deux dixièmes qui se suivent, puis le plus proche.'),
     carte_v('Peut-on toujours trouver un nombre entre deux décimaux différents ?', VERSO_C9,
             'Ajoute des zéros à droite.')],
    [], 'Carte de cours : encadrement au dixième, arrondi (chiffre suivant, 5 ou plus), intercaler',
    cours=True, carte=True))

# C10 — vrai ou faux, 6-111
H_C10 = 'L\'arrondi est la borne de l\'encadrement la plus proche du nombre.'
ajouter('C10-cours-vrai-faux-arrondir-encadrer', modele(
    'Cours : vrai ou faux sur les arrondis et les encadrements', N_ARR, '6-111', 1,
    [vrai_faux('L\'arrondi au dixième de $5.96$ est $5.10$.', False,
               [r'$5.9<5.96<6.0$ ; le chiffre des centièmes est $6$, donc on prend la borne du'
                r' dessus : l\'arrondi est $' + P('6.0') + r'$, soit $6$.'], H_C10),
     vrai_faux('Entre $3.4$ et $3.5$, il n\'y a aucun nombre.', False,
               [r'$3.4=3.40$ et $3.5=3.50$ : $' + P('3.45') + r'$, $3.41$, $3.499$… sont entre'
                r' les deux.'], H_C10),
     vrai_faux('$3.4<3.47<3.5$ est un encadrement de $3.47$ au dixième.', True,
               [r'$3.4$ et $3.5$ sont deux dixièmes qui se suivent, et $3.47$ est entre eux.'],
               H_C10)],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : arrondi de 5,96 au dixième, intercaler entre 3,4 et 3,5, encadrement au dixième',
    cours=True, delay=30))


# =============================================================================================
# J. Arrondir et encadrer · Méthodes
# =============================================================================================

# M10 — choix, 6-111
H_M10 = 'Pour arrondir à un rang, on regarde le chiffre du rang juste à droite.'
ajouter('M10-methode-quel-chiffre-regarder', modele(
    'Méthode : quel chiffre regarder pour arrondir', N_ARR, '6-111', 2,
    [choix('Pour arrondir $12.347$ **à l\'unité**, quel chiffre faut-il regarder ?',
           'Le chiffre des dixièmes : $3$',
           ['Le chiffre des unités : $2$', 'Le dernier chiffre : $7$', 'Le chiffre des dizaines : $1$'],
           [r'On encadre à l\'unité : $12<12.347<13$. Pour choisir la borne, on regarde le rang'
            r' juste après les unités : les **dixièmes**, $' + P('3') + '$.',
            r'$3<5$ : l\'arrondi à l\'unité est $12$.'], H_M10),
     choix('Pour arrondir $12.347$ **au dixième**, quel chiffre faut-il regarder ?',
           'Le chiffre des centièmes : $4$',
           ['Le chiffre des dixièmes : $3$', 'Le dernier chiffre : $7$', 'Le chiffre des unités : $2$'],
           [r'On encadre au dixième : $12.3<12.347<12.4$. On regarde le rang juste après les'
            r' dixièmes : les **centièmes**, $' + P('4') + '$.',
            r'$4<5$ : l\'arrondi au dixième est $12.3$.'], H_M10),
     choix('Pour arrondir $12.347$ **au centième**, quel chiffre faut-il regarder ?',
           'Le chiffre des millièmes : $7$',
           ['Le chiffre des centièmes : $4$', 'Le chiffre des dixièmes : $3$',
            'Le chiffre des unités : $2$'],
           [r'On encadre au centième : $12.34<12.347<12.35$. On regarde le rang juste après les'
            r' centièmes : les **millièmes**, $' + P('7') + '$.',
            r'$7\geqslant5$ : l\'arrondi au centième est $12.35$.'], H_M10)],
    specs_choix(0, 'dixièmes', ['unités', 'dernier chiffre', 'dizaines'])
    + specs_choix(1, 'centièmes', ['dixièmes', 'dernier chiffre', 'unités'])
    + specs_choix(2, 'millièmes', ['centièmes', 'dixièmes', 'unités']),
    'Choix du chiffre à regarder pour arrondir 12,347 à l\'unité, au dixième, au centième (pièges :'
    ' le chiffre du rang demandé, le dernier chiffre)', delay=45))

# M11 — choix, 6-202
H_M11 = 'Écris les deux nombres avec un chiffre de plus après la virgule.'
ajouter('M11-methode-intercaler', modele(
    'Méthode : intercaler un nombre entre deux décimaux', N_ENC, '6-202', 2,
    [choix('Pour trouver un nombre compris entre $3.4$ et $3.5$, que faire ?',
           'Les écrire $3.40$ et $3.50$, puis prendre un nombre entre les deux',
           ['C\'est impossible : $3.4$ et $3.5$ se suivent',
            'Ajouter $1$ au dernier chiffre de $3.4$'],
           [r'$3.4=3.40$ et $3.5=3.50$ : entre $40$ et $50$ centièmes, il y a $41$, $42$…',
            r'Par exemple $3.40<' + P('3.45') + r'<3.50$. Ajouter $1$ au dernier chiffre donne'
            r' $3.5$, qui n\'est pas **entre** les deux.'], H_M11),
     choix('Pour trouver un nombre compris entre $7.25$ et $7.26$, que faire ?',
           'Les écrire $7.250$ et $7.260$, puis prendre un nombre entre les deux',
           ['C\'est impossible : $7.25$ et $7.26$ se suivent',
            'Ajouter $1$ au dernier chiffre de $7.25$'],
           [r'$7.25=7.250$ et $7.26=7.260$ : entre $250$ et $260$ millièmes, il y a $251$, $252$…',
            r'Par exemple $7.250<' + P('7.253') + r'<7.260$. Ajouter $1$ au dernier chiffre donne'
            r' $7.26$, qui n\'est pas **entre** les deux.'], H_M11)],
    specs_choix(0, 'zéros ajoutés', ['impossible', '+1 au dernier chiffre'])
    + specs_choix(1, 'zéros ajoutés', ['impossible', '+1 au dernier chiffre']),
    'Choix de la démarche : intercaler entre 3,4 et 3,5, entre 7,25 et 7,26 (pièges : « ils se'
    ' suivent », ajouter 1 au dernier chiffre)', delay=45))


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

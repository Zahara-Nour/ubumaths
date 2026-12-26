"""Écrit les 18 modèles neufs du chantier series-6e-proportionnalite (6e, « Passer d'une quantité à
l'autre : la proportionnalité ») dans scripts/questions/6e-series-proportionnalite/.

Phase 0 validée par David le 2026-12-14 : docs/archive/wip/series-6e-proportionnalite-progress.md, section
« Lot des modèles : phase 0 », groupes A à I.

Formes (comme le lot series-6e-angles) :
- Cours : cartes à retourner (C1, C2, C4, C6, C7, C9, C11 : `courseCard`, modèles à part, non évaluables)
  et vrai/faux (C3, C5, C8, C10, C12 : `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans calcul (case choix mélangée, la bonne proposition écrite
  en premier, index 0), ou étapes à ranger (M4 : `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune case à saisie : pas d'erreur
prévue à écrire (cases choix et ranger), le piège de chaque proposition fausse est dit dans la correction.
Le « produit en croix » n'apparaît nulle part (le BO ne l'enseigne pas).

Rangement : chaque modèle sous le nœud de son groupe (caractérisation, triple et tiers, Situations de
proportionnalité, Échelle d'une carte).

Usage : python3 docs/wip/questions/series-6e-proportionnalite.py scripts/questions/6e-series-proportionnalite
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'



# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-6e-cercle)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, noeud, point, variations, specs, description, cours=False, carte=False,
           delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['6'], 'level': 1, 'delay': delay,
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


PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('35') → \\textcolor{…}{35}."""
    return PRIM + '{' + x + '}'

N_CARAC = 'Proportionnalité > Situations de proportionnalité > caractérisation'
N_SITU = 'Proportionnalité > Situations de proportionnalité'
N_TIERS = 'Nombres et calculs > Entiers : multiplication > triple et tiers'
N_ECHELLE = "Proportionnalité > Échelle d'une carte"

EUR = r'~\unit{€}'

TAB_CAHIERS = '''

| Nombre de cahiers | $1$ | $3$ | $6$ |
|---|---|---|---|
| Prix (€) | $2$ | $6$ | $12$ |'''

FIG_ECHELLE = '''

```figure
fenetre: -0.5 ; 1.5 ; -0.4 ; 0.6
taille: petite
description: Échelle graphique : un segment de 1 cm marqué 500 m.
---
A = point(0, 0, visible=faux)
B = point(1, 0, visible=faux)
segment(A, B, epaisseur=3)
A1 = point(0, -0.1, visible=faux)
A2 = point(0, 0.1, visible=faux)
segment(A1, A2, epaisseur=3)
B1 = point(1, -0.1, visible=faux)
B2 = point(1, 0.1, visible=faux)
segment(B1, B2, epaisseur=3)
texte(0.5, 0.35, "500 m")
```'''

# Ordre affiché des étapes à ranger (ranger-attendus.ts, specs à variables fixées) : rempli après le
# premier passage du script.
ORDRE_M4 = ['2', '0', '1']


# =============================================================================================
# A. Définition de la proportionnalité · Cours (6-189)
# =============================================================================================

VERSO_C1 = [
    r'Deux grandeurs sont **proportionnelles** quand, si l\'une est **multipliée** (ou divisée) par un'
    r' nombre, l\'autre est multipliée (ou divisée) **par le même nombre**.',
    r'On passe alors de l\'une à l\'autre en multipliant **toujours par le même nombre** : ici, le prix'
    r' est le nombre de cahiers $' + P(r'\times 2') + '$.',
    r'$3$ cahiers coûtent $6~\text{€}$ ; $2$ fois plus de cahiers ($6$) coûtent $2$ fois plus cher'
    r' ($12~\text{€}$).']
ajouter('C1-cours-carte-grandeurs-proportionnelles', modele(
    'Cours : deux grandeurs proportionnelles', N_CARAC, '6-189',
    [carte_v('Tous les cahiers ont le même prix. Que veut dire « le prix est proportionnel au nombre de'
             ' cahiers » ?' + TAB_CAHIERS, VERSO_C1,
             'Regarde ce qui arrive au prix quand le nombre de cahiers est multiplié par $2$.')],
    [], 'Carte de cours : définition de deux grandeurs proportionnelles (multiplier l\'une multiplie'
    ' l\'autre par le même nombre), exemple des cahiers', cours=True, carte=True))

VERSO_C2 = [
    r'« $3~\text{€}$ **le kilo** » veut dire : $1~\text{kg}$ coûte $3~\text{€}$. C\'est la valeur'
    r' **pour 1**.',
    r'Pour $2~\text{kg}$, on paie $2 \times 3~\text{€} = ' + P(r'6~\text{€}') + '$ : le prix est la masse'
    r' multipliée par $3$.',
    r'De même, « $70$ battements **par minute** » : en $2$ minutes, $2 \times 70 = 140$ battements ;'
    r' « $50~\text{g}$ de farine **par personne** » : pour $4$ personnes, $4 \times 50~\text{g}$.']
ajouter('C2-cours-carte-prix-au-kilo', modele(
    'Cours : « prix au kilo », « par minute », « par personne »', N_CARAC, '6-189',
    [carte_v('Les pommes coûtent $3~\\unit{€}$ le kilo. Que veut dire « le kilo » ? Combien coûtent'
             ' $2~\\unit{kg}$ ?', VERSO_C2,
             'Le kilo, c\'est combien de kilogrammes ?')],
    [], 'Carte de cours : « le kilo », « par minute », « par personne » = la valeur pour 1, le nombre par'
    ' lequel on multiplie', cours=True, carte=True))

ajouter('C3-cours-vrai-faux-proportionnalite', modele(
    'Vrai ou faux : la définition de la proportionnalité', N_CARAC, '6-189',
    [vrai_faux('Les pommes coûtent ${{p}}' + EUR + '$ le kilo. Cela veut dire que $1~\\unit{kg}$ de pommes'
               ' coûte ${{p}}' + EUR + '$.', True,
               [r'« Le kilo » veut dire « pour $1~\text{kg}$ » : $1~\text{kg}$ coûte $' + P(r'{{p}}~\text{€}')
                + '$.'],
               'Le kilo, c\'est combien de kilogrammes ?', [('p', '2..6')]),
     vrai_faux('Le prix des pommes est proportionnel à leur masse. Si on achète $2~\\unit{kg}$ de plus,'
               ' on paie $2' + EUR + '$ de plus.', False,
               [r'Quand on achète $2~\text{kg}$ de plus, on paie le prix de $2~\text{kg}$ de plus : $2$'
                r' fois le prix d\'un kilo, pas $2~\text{€}$.',
                r'La proportionnalité marche avec la **multiplication** : on n\'ajoute pas le même nombre aux'
                r' deux grandeurs.'],
               'Que coûtent $2~\\unit{kg}$ de pommes ?'),
     vrai_faux('Le prix des pommes est proportionnel à leur masse. Quand la masse est multipliée par $3$,'
               ' le prix est multiplié par $3$.', True,
               [r'C\'est la définition : quand l\'une des grandeurs est multipliée par $3$, l\'autre est'
                r' multipliée par ' + '$' + P('3') + '$.'],
               'Relis la définition de deux grandeurs proportionnelles.')],
    specs_vf(0, True, {'p': 4}) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : « p € le kilo » (prix tiré), 2 kg de plus ne coûtent pas 2 € de plus, masse × 3 donne'
    ' prix × 3', cours=True))


# =============================================================================================
# B. Proportionnel ou pas ? · Cours (6-190)
# =============================================================================================

VERSO_C4 = [
    r'On se demande : si l\'une des grandeurs est multipliée par un nombre, l\'autre est-elle multipliée'
    r' **par le même nombre** ? Si oui, elles sont proportionnelles.',
    r'**Ne sont pas proportionnels** : l\'âge et la taille d\'un enfant ; le prix d\'un taxi avec une'
    r' prise en charge, ou d\'une piscine avec un abonnement ; le prix d\'un lot en promotion.',
    r'Pour dire « **non** », **un seul contre-exemple suffit** : à $10$ ans on ne mesure pas deux fois sa'
    r' taille de $5$ ans.']
ajouter('C4-cours-carte-reconnaitre', modele(
    'Cours : reconnaître une situation de proportionnalité', N_CARAC, '6-190',
    [carte_v('Comment savoir si deux grandeurs sont proportionnelles ? Donne des exemples de grandeurs qui'
             ' ne le sont pas.', VERSO_C4,
             'Pense à un enfant de $5$ ans et au même enfant à $10$ ans.')],
    [], 'Carte de cours : reconnaître la proportionnalité ; contre-exemples (âge et taille, prise en charge,'
    ' abonnement, promotion) ; un contre-exemple suffit', cours=True, carte=True))

ajouter('C5-cours-vrai-faux-reconnaitre', modele(
    'Vrai ou faux : reconnaître une situation de proportionnalité', N_CARAC, '6-190',
    [vrai_faux('Quand l\'une de deux grandeurs augmente et que l\'autre augmente aussi, elles sont'
               ' proportionnelles.', False,
               [r'La taille d\'un enfant augmente avec son âge, mais elle n\'est pas proportionnelle à son'
                r' âge : à $10$ ans, on ne mesure pas deux fois sa taille de $5$ ans.',
                r'Il faut que l\'autre grandeur soit **multipliée par le même nombre**.'],
               'Pense à l\'âge et à la taille d\'un enfant.'),
     vrai_faux('Un taxi fait payer $3' + EUR + '$ de prise en charge, puis $2' + EUR + '$ par kilomètre. Le'
               ' prix de la course est proportionnel à la distance parcourue.', False,
               [r'Pour $1~\text{km}$ on paie $5~\text{€}$, pour $2~\text{km}$ on paie $7~\text{€}$ : la'
                r' distance est multipliée par $2$, mais pas le prix.',
                r'La prise en charge de $3~\text{€}$ est payée quelle que soit la distance.'],
               'Calcule le prix pour $1~\\unit{km}$ puis pour $2~\\unit{km}$.'),
     vrai_faux('Dans un tableau de proportionnalité, on passe d\'une ligne à l\'autre en multipliant'
               ' toujours par le même nombre.', True,
               [r'C\'est ce qui fait un tableau de proportionnalité : chaque nombre de la première ligne,'
                r' multiplié par ' + '$' + P(r'\text{le même nombre}') + '$, donne celui du dessous.'],
               'Relis la définition de deux grandeurs proportionnelles.')],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : « les deux augmentent » ne suffit pas, taxi avec prise en charge, le même nombre dans'
    ' un tableau', cours=True))


# =============================================================================================
# C. Proportionnel ou pas ? · Méthodes (6-190)
# =============================================================================================

ajouter('M1-methode-tableau-proportionnel-ou-pas', modele(
    'Méthode : savoir si un tableau est un tableau de proportionnalité', N_CARAC, '6-190',
    [choix('Voici un tableau.\n\n| Masse (kg) | ${{a}}$ | ${{b}}$ | ${{c}}$ |\n|---|---|---|---|\n'
           '| Prix (€) | ${{eval:a*k}}$ | ${{eval:b*k}}$ | ${{eval:c*k+1}}$ |\n\nPour savoir si c\'est un'
           ' tableau de proportionnalité, que faut-il faire ?',
           'Chercher par quel nombre on multiplie chaque masse pour obtenir le prix du dessous, et vérifier'
           ' que c\'est toujours le même',
           ['Vérifier que les prix augmentent quand la masse augmente',
            'Vérifier que les écarts entre les prix sont égaux',
            'Regarder seulement la première colonne'],
           [r'Un tableau est de proportionnalité si on passe de chaque nombre du haut à celui du dessous'
            r' en multipliant **toujours par le même nombre** : il faut regarder **toutes** les colonnes.',
            r'Ici, ${{a}} \times {{k}} = {{eval:a*k}}$ et ${{b}} \times {{k}} = {{eval:b*k}}$, mais'
            r' ${{c}} \times {{k}} = {{eval:c*k}}$, pas ${{eval:c*k+1}}$ : ce n\'est ' + '$' + P(r'\text{pas}')
            + r'$ un tableau de proportionnalité.',
            r'Des prix qui augmentent ne suffisent pas ; les écarts égaux non plus.'],
           'Que veut dire « proportionnel » : multiplier ou ajouter ?',
           [('k', '2..5'), ('a', '2..3'), ('b', '4..5'), ('c', '7..9')])],
    specs_choix(0, 'le même nombre partout', ['ça augmente', 'écarts égaux', 'une seule colonne'],
                {'k': 3, 'a': 2, 'b': 5, 'c': 8}),
    'Choix de la démarche : vérifier que le même nombre multiplie toutes les colonnes (pièges : ça'
    ' augmente, écarts égaux, une seule colonne)', delay=45))

ajouter('M2-methode-un-contre-exemple-suffit', modele(
    'Méthode : montrer qu\'une situation n\'est pas de proportionnalité', N_CARAC, '6-190',
    [choix('Pour montrer que deux grandeurs **ne sont pas** proportionnelles, que suffit-il de faire ?',
           'Trouver un seul cas où l\'une est multipliée par un nombre et l\'autre ne l\'est pas',
           ['Montrer que ça marche pour deux cas',
            'Essayer tous les cas possibles',
            'Montrer que les deux grandeurs n\'augmentent pas'],
           [r'Proportionnelles veut dire : **toujours** multipliées par le même nombre. Un seul cas où ce'
            r' n\'est pas vrai suffit à dire « ' + '$' + P(r'\text{non}') + '$ » : c\'est un'
            r' **contre-exemple**.',
            r'Deux cas qui marchent ne prouvent rien ; essayer tous les cas est impossible ; et deux'
            r' grandeurs qui augmentent ensemble peuvent ne pas être proportionnelles.'],
           'Combien faut-il de cas qui ne marchent pas pour dire « non » ?')],
    specs_choix(0, 'un contre-exemple', ['deux cas', 'tous les cas', 'pas d\'augmentation']),
    'Choix de la démarche : un seul contre-exemple suffit (pièges : deux cas, tous les cas, « les deux'
    ' n\'augmentent pas »)', delay=45))


# =============================================================================================
# D. Double, moitié, tiers, quart · Cours (6-211)
# =============================================================================================

VERSO_C6 = [
    r'Le **double**, le **triple**, le **quadruple** d\'un nombre : on le multiplie par $2$, $3$, $4$.',
    r'La **moitié**, le **tiers**, le **quart** d\'un nombre : on le divise par $2$, $3$, $4$.',
    r'$36 \div 3 = 12$ : ' + '$' + P('12') + r'$ **est le tiers de** $36$, et $36$ **est le triple de**'
    r' $12$.',
    r'« $4$ fois **plus** » : on multiplie par $4$ ; « $4$ fois **moins** » : on divise par $4$.']
ajouter('C6-cours-carte-double-tiers-quart', modele(
    'Cours : double, triple, moitié, tiers, quart', N_TIERS, '6-211',
    [carte_v('Que veulent dire « le double », « le triple », « la moitié », « le tiers », « le quart »'
             ' d\'un nombre ? Que veut dire « $4$ fois moins » ?', VERSO_C6,
             'Le tiers : en combien de parts égales partage-t-on ?')],
    [], 'Carte de cours : double, triple, quadruple (×) ; moitié, tiers, quart (÷) ; « 12 est le tiers de'
    ' 36 » ; « fois plus », « fois moins »', cours=True, carte=True))


# =============================================================================================
# E. Tableau de proportionnalité · Cours (6-192)
# =============================================================================================

VERSO_C7 = [
    r'Une ligne par grandeur, avec **son nom et son unité** : « Masse (kg) », « Prix (€) ».',
    r'On passe d\'une ligne à l\'autre en multipliant toujours par le même nombre : ici ' + '$'
    + P(r'\times 3') + r'$ (le prix d\'un kilo est $3~\text{€}$).',
    r'Un nombre manquant se trouve par le sens : $4~\text{kg}$, c\'est $2$ fois plus que $2~\text{kg}$,'
    r' donc $2 \times 6 = 12~\text{€}$ ; ou par la valeur pour $1$.',
    r'On écrit aussi : prix$(2~\text{kg}) = 6~\text{€}$.']
ajouter('C7-cours-carte-tableau', modele(
    'Cours : le tableau de proportionnalité', N_SITU, '6-192',
    [carte_v('Comment présente-t-on une situation de proportionnalité dans un tableau ? Comment y trouve-t-on'
             ' un nombre manquant ?\n\n| Masse (kg) | $1$ | $2$ | $4$ |\n|---|---|---|---|\n'
             '| Prix (€) | $3$ | $6$ | $?$ |', VERSO_C7,
             'Par quel nombre multiplie-t-on chaque masse pour obtenir le prix ?')],
    [], 'Carte de cours : tableau avec noms et unités, le même nombre multiplie chaque colonne, nombre'
    ' manquant par « 2 fois plus » ou la valeur pour 1, notation prix(2 kg) = 6 €', cours=True,
    carte=True))

ajouter('C8-cours-vrai-faux-tableau', modele(
    'Vrai ou faux : le tableau de proportionnalité', N_SITU, '6-192',
    [vrai_faux('Dans un tableau de proportionnalité, on écrit le nom et l\'unité de chaque grandeur.', True,
               [r'Chaque ligne porte le **nom** de la grandeur et son **unité**, par exemple « Masse (kg) »'
                r' : on sait ainsi ce que dit chaque nombre.'],
               'Comment savoir ce que veut dire un nombre du tableau ?'),
     vrai_faux('Dans un tableau de proportionnalité, si on double un nombre de la première ligne, on double'
               ' celui du dessous.', True,
               [r'Les deux grandeurs sont proportionnelles : si l\'une est multipliée par $2$, l\'autre est'
                r' multipliée par ' + '$' + P('2') + '$.'],
               'Relis la définition de deux grandeurs proportionnelles.'),
     vrai_faux('Dans un tableau de proportionnalité, si on ajoute $2$ à un nombre de la première ligne, on'
               ' ajoute $2$ au nombre du dessous.', False,
               [r'On n\'ajoute pas le même nombre : $1~\text{kg}$ à $3~\text{€}$ coûte $3~\text{€}$ et'
                r' $3~\text{kg}$ coûtent $9~\text{€}$, pas $5~\text{€}$.',
                r'Ajouter $2~\text{kg}$, c\'est ajouter le prix de $2~\text{kg}$.'],
               'Essaie avec des pommes à $3~\\unit{€}$ le kilo.')],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False),
    'Vrai ou faux : nom et unité des grandeurs, doubler, ajouter 2 ne marche pas', cours=True))


# =============================================================================================
# F. Choisir une procédure · Cours (6-191)
# =============================================================================================

VERSO_C9 = [
    r'**Multiplier** : $12$ cahiers, c\'est $3$ fois plus que $4$ cahiers, donc $3$ fois plus cher.',
    r'**Additionner** : le prix de $7$ cahiers = le prix de $3$ cahiers + le prix de $4$ cahiers.',
    r'**Passer par la valeur pour 1** (retour à l\'unité) : on calcule d\'abord le prix d\'un cahier,'
    r' puis on le multiplie.',
    r'On choisit **d\'après les nombres** de l\'énoncé ; on garde les **unités** dans les calculs.']
ajouter('C9-cours-carte-trois-procedures', modele(
    'Cours : trois procédures pour la proportionnalité', N_SITU, '6-191',
    [carte_v('Tous les cahiers ont le même prix. Quelles procédures permettent de calculer le prix de'
             ' plusieurs cahiers ?', VERSO_C9,
             'Pense à « fois plus », à une somme et au prix d\'un seul cahier.')],
    [], 'Carte de cours : linéarité multiplicative, linéarité additive, retour à l\'unité ; choisir'
    ' d\'après les nombres, garder les unités', cours=True, carte=True))

ajouter('C10-cours-vrai-faux-procedures', modele(
    'Vrai ou faux : les procédures de la proportionnalité', N_SITU, '6-191',
    [vrai_faux('Tous les cahiers ont le même prix. Connaissant le prix de $2$ cahiers et celui de $3$'
               ' cahiers, on trouve le prix de $5$ cahiers en ajoutant les deux prix.', True,
               [r'$5$ cahiers, c\'est $2$ cahiers et $3$ cahiers : leur prix est la ' + '$'
                + P(r'\text{somme}') + '$ des deux prix.'],
               'Combien font $2$ cahiers et $3$ cahiers ?'),
     vrai_faux('Tous les cahiers ont le même prix. ${{n}}$ cahiers coûtent ${{eval:n*p}}' + EUR + '$, donc'
               ' ${{eval:n+2}}$ cahiers coûtent ${{eval:n*p+2}}' + EUR + '$.', False,
               [r'$2$ cahiers de plus coûtent le prix de $2$ cahiers, ici $2 \times {{p}} = {{eval:2*p}}~'
                r'\text{€}$, pas $2~\text{€}$.',
                r'${{eval:n+2}}$ cahiers coûtent $' + P(r'{{eval:(n+2)*p}}~\text{€}') + '$.'],
               'Combien coûte un cahier ?', [('n', '3..5'), ('p', '2..4')]),
     vrai_faux('Le « retour à l\'unité », c\'est calculer d\'abord la valeur pour $1$.', True,
               [r'On cherche d\'abord la valeur pour ' + '$' + P('1') + r'$ (le prix d\'un cahier), puis'
                r' on la multiplie par la quantité voulue.'],
               'Que veut dire « l\'unité » ici ?')],
    specs_vf(0, True) + specs_vf(1, False, {'n': 4, 'p': 3}) + specs_vf(2, True),
    'Vrai ou faux : additionner deux prix, 2 de plus ne coûte pas 2 € de plus (nombres tirés), le retour'
    ' à l\'unité', cours=True))


# =============================================================================================
# G. Choisir une procédure · Méthodes (6-191)
# =============================================================================================

AJOUTER = 'Ajouter au prix la différence entre les nombres de cahiers'
ajouter('M3-methode-quelle-procedure', modele(
    'Méthode : choisir une procédure de proportionnalité d\'après les nombres', N_SITU, '6-191',
    [choix('Tous les cahiers ont le même prix. ${{n}}$ cahiers coûtent ${{eval:n*p}}' + EUR + '$. Pour'
           ' trouver le prix de ${{eval:k*n}}$ cahiers, quelle procédure est la plus simple ?',
           'Multiplier le prix de ${{n}}$ cahiers par ${{k}}$',
           ['Additionner deux prix de l\'énoncé', AJOUTER,
            'On ne peut pas le calculer'],
           [r'${{eval:k*n}}$ cahiers, c\'est ${{k}}$ fois plus que ${{n}}$ cahiers : c\'est ${{k}}$ fois'
            r' plus cher. On ' + '$' + P(r'\text{multiplie par } {{k}}') + '$.',
            r'Passer par le prix d\'un cahier marcherait aussi, mais c\'est plus long ; ajouter la'
            r' différence des nombres de cahiers est faux.'],
           'Combien de fois plus de cahiers ?', [('n', '3..5'), ('k', '2..4'), ('p', '2..6')]),
     choix('Tous les cahiers ont le même prix. ${{a}}$ cahiers coûtent ${{eval:a*p}}' + EUR + '$ et ${{b}}$'
           ' cahiers coûtent ${{eval:b*p}}' + EUR + '$. Pour trouver le prix de ${{eval:a+b}}$ cahiers,'
           ' quelle procédure est la plus simple ?',
           'Additionner les deux prix de l\'énoncé',
           ['Multiplier un des deux prix par un nombre entier', AJOUTER,
            'On ne peut pas le calculer'],
           [r'${{eval:a+b}}$ cahiers, c\'est ${{a}}$ cahiers et ${{b}}$ cahiers : on ' + '$'
            + P(r'\text{additionne}') + r'$ leurs prix.',
            r'${{eval:a+b}}$ n\'est pas un nombre de fois ${{a}}$ ni de fois ${{b}}$ : multiplier un prix'
            r' par un entier ne marche pas.'],
           'Peux-tu écrire ${{eval:a+b}}$ avec les deux nombres de cahiers de l\'énoncé ?',
           [('a', '2..4'), ('b', '5..7'), ('p', '2..6')], ['mod(a+b,a)!=0', 'mod(a+b,b)!=0']),
     choix('Tous les cahiers ont le même prix. ${{n}}$ cahiers coûtent ${{eval:n*p/10;d}}' + EUR + '$. Pour'
           ' trouver le prix de ${{m}}$ cahiers, quelle procédure est la plus simple ?',
           'Calculer d\'abord le prix d\'un cahier',
           ['Multiplier le prix de ${{n}}$ cahiers par un nombre entier', AJOUTER,
            'On ne peut pas le calculer'],
           [r'${{m}}$ n\'est ni un nombre de fois ${{n}}$, ni une somme de nombres de l\'énoncé : on passe'
            r' par ' + '$' + P(r'\text{le prix d\'un cahier}') + r'$, ${{eval:n*p/10;d}} \div {{n}}$,'
            r' puis on le multiplie par ${{m}}$.',
            r'Ajouter la différence des nombres de cahiers au prix est faux.'],
           'Peut-on passer de ${{n}}$ à ${{m}}$ en multipliant par un nombre entier ?',
           [('n', '4..6'), ('m', '3..9'), ('p', '12..25')], ['mod(m,n)!=0', 'mod(n,m)!=0', 'm!=n'])],
    specs_choix(0, 'multiplier', ['additionner', 'ajouter', 'impossible'], {'n': 4, 'k': 3, 'p': 2})
    + specs_choix(1, 'additionner', ['multiplier', 'ajouter', 'impossible'], {'a': 3, 'b': 5, 'p': 2})
    + specs_choix(2, 'valeur pour 1', ['multiplier', 'ajouter', 'impossible'], {'n': 5, 'm': 3, 'p': 15}),
    'Choix de la procédure d\'après les nombres : multiplier, additionner, passer par le prix d\'un cahier'
    ' (nombres tirés ; pièges : les autres procédures, ajouter la différence, impossible)', delay=45))

ajouter('M4-methode-etapes-retour-unite', modele(
    'Méthode : les étapes du retour à l\'unité', N_SITU, '6-191',
    [ranger('Tous les cahiers ont le même prix. ${{n}}$ cahiers coûtent ${{eval:n*p}}' + EUR + '$. On'
            ' cherche le prix de ${{m}}$ cahiers en passant par le prix d\'un cahier. Range les étapes dans'
            ' l\'ordre.',
            ['Calculer le prix d\'un cahier : diviser ${{eval:n*p}}$ par ${{n}}$',
             'Multiplier le prix d\'un cahier par ${{m}}$',
             'Écrire la réponse avec son unité, en euros'],
            [r'On calcule d\'abord la valeur pour $1$ : ${{eval:n*p}} \div {{n}} = {{p}}~\text{€}$.',
             r'Puis ${{m}} \times {{p}} = ' + P(r'{{eval:m*p}}~\text{€}') + '$.'],
            'On ne peut pas multiplier le prix d\'un cahier avant de le connaître.',
            [('n', '3..5'), ('m', '6..9'), ('p', '2..9')], ['mod(m,n)!=0'])],
    specs_ranger(0, ORDRE_M4, {'n': 4, 'm': 7, 'p': 3}),
    'Étapes à ranger : prix d\'un cahier (division), multiplier, écrire l\'unité (nombres tirés)',
    delay=45))


# =============================================================================================
# H. Échelle d'une carte · Cours (6-193)
# =============================================================================================

VERSO_C11 = [
    r'« $1~\text{cm}$ représente $500~\text{m}$ » : sur la carte, les longueurs sont proportionnelles aux'
    r' longueurs réelles.',
    r'Longueur **réelle** = longueur sur la carte ' + '$' + P(r'\times 500~\text{m}') + r'$ : $4~\text{cm}$'
    r' représentent $2\,000~\text{m}$.',
    r'Longueur **sur la carte** = longueur réelle $\div 500~\text{m}$, après avoir écrit les deux'
    r' longueurs **dans la même unité**.',
    r'L\'échelle peut être dessinée : un segment de $1~\text{cm}$ marqué « $500~\text{m}$ ».']
ajouter('C11-cours-carte-echelle', modele(
    'Cours : l\'échelle d\'un plan ou d\'une carte', N_ECHELLE, '6-193',
    [carte_v('Sur une carte, le segment ci-dessous mesure $1~\\unit{cm}$. Que veut dire l\'échelle'
             ' dessinée ? Comment trouver une longueur réelle ?' + FIG_ECHELLE, VERSO_C11,
             'Que représentent $2~\\unit{cm}$ sur cette carte ?')],
    [], 'Carte de cours : « 1 cm représente 500 m », longueurs proportionnelles, réelle = carte × 500 m,'
    ' carte = réelle ÷ 500 m dans la même unité, échelle graphique', cours=True, carte=True))

ajouter('C12-cours-vrai-faux-echelle', modele(
    'Vrai ou faux : l\'échelle d\'une carte', N_ECHELLE, '6-193',
    [vrai_faux('Sur une carte, $1~\\unit{cm}$ représente ${{a}}~\\unit{km}$. Alors $3~\\unit{cm}$'
               ' représentent ${{eval:3*a}}~\\unit{km}$.', True,
               [r'$3~\text{cm}$, c\'est $3$ fois $1~\text{cm}$ : $3 \times {{a}} = ' + P(r'{{eval:3*a}}~'
                r'\text{km}') + '$.'],
               '$3~\\unit{cm}$, c\'est combien de fois $1~\\unit{cm}$ ?', [('a', '2..9')]),
     vrai_faux('Sur une carte, $1~\\unit{cm}$ représente $5~\\unit{km}$. Alors $10~\\unit{km}$ sont'
               ' représentés par $50~\\unit{cm}$.', False,
               [r'Une longueur réelle se **divise** pour aller sur la carte : $10 \div 5 = ' + P('2') + r'$,'
                r' soit $2~\text{cm}$.',
                r'$50~\text{cm}$ représenteraient $250~\text{km}$.'],
               'La longueur sur la carte est-elle plus petite ou plus grande que la longueur réelle ?'),
     vrai_faux('Sur une même carte, une route deux fois plus longue qu\'une autre est tracée deux fois plus'
               ' longue.', True,
               [r'Les longueurs sur la carte sont proportionnelles aux longueurs réelles : deux fois plus'
                r' long en vrai, ' + '$' + P(r'\text{deux fois plus long}') + '$ sur la carte.'],
               'Les longueurs sur la carte et les longueurs réelles sont-elles proportionnelles ?')],
    specs_vf(0, True, {'a': 4}) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : 3 cm représentent 3a km (tiré), diviser pour aller sur la carte, longueurs'
    ' proportionnelles', cours=True))


# =============================================================================================
# I. Échelle d'une carte · Méthodes (6-193)
# =============================================================================================

ajouter('M5-methode-multiplier-ou-diviser', modele(
    'Méthode : multiplier ou diviser avec l\'échelle d\'une carte', N_ECHELLE, '6-193',
    [choix('Sur une carte, $1~\\unit{cm}$ représente ${{N}}~\\unit{km}$. On mesure ${{c}}~\\unit{cm}$ sur la'
           ' carte. Pour trouver la longueur réelle, que faut-il faire ?',
           'Multiplier ${{c}}$ par ${{N}}$',
           ['Diviser ${{c}}$ par ${{N}}$', 'Ajouter ${{N}}$ à ${{c}}$',
            'Rien : la longueur réelle est ${{c}}~\\unit{cm}$'],
           [r'Chaque centimètre de la carte représente ${{N}}~\text{km}$ : ${{c}}~\text{cm}$ représentent'
            r' ${{c}}$ fois plus, ' + '$' + P(r'{{c}} \times {{N}}') + '$.',
            r'La longueur réelle est plus grande que sur la carte : on ne divise pas.'],
           'La longueur réelle est-elle plus grande ou plus petite que sur la carte ?',
           [('N', '2..9'), ('c', '3..8')]),
     choix('Sur une carte, $1~\\unit{cm}$ représente ${{N}}~\\unit{km}$. Une route mesure'
           ' ${{eval:c*N}}~\\unit{km}$ en vrai. Pour trouver sa longueur sur la carte, que faut-il faire ?',
           'Diviser ${{eval:c*N}}$ par ${{N}}$',
           ['Multiplier ${{eval:c*N}}$ par ${{N}}$', 'Retirer ${{N}}$ à ${{eval:c*N}}$',
            'Rien : elle mesure ${{eval:c*N}}~\\unit{cm}$ sur la carte'],
           [r'Sur la carte, la route est plus courte : on cherche combien de fois ${{N}}~\text{km}$ il y a'
            r' dans ${{eval:c*N}}~\text{km}$, ' + '$' + P(r'{{eval:c*N}} \div {{N}}') + '$.',
            r'Multiplier donnerait une longueur encore plus grande.'],
           'La route est-elle plus longue ou plus courte sur la carte ?',
           [('N', '2..9'), ('c', '3..8')])],
    specs_choix(0, 'multiplier', ['diviser', 'ajouter', 'rien'], {'N': 5, 'c': 4})
    + specs_choix(1, 'diviser', ['multiplier', 'retirer', 'rien'], {'N': 5, 'c': 4}),
    'Choix de la démarche : multiplier pour la longueur réelle, diviser pour la longueur sur la carte'
    ' (nombres tirés ; pièges : l\'inverse, ajouter, rien)', delay=45))

ajouter('M6-methode-meme-unite', modele(
    'Méthode : écrire les longueurs dans la même unité avec une échelle', N_ECHELLE, '6-193',
    [choix('Sur une carte, $1~\\unit{cm}$ représente ${{N}}~\\unit{km}$. Pour trouver quelle longueur sur la'
           ' carte représente ${{eval:500*L}}~\\unit{m}$, que faut-il faire d\'abord ?',
           'Écrire ${{eval:500*L}}~\\unit{m}$ en kilomètres',
           ['Diviser ${{eval:500*L}}$ par ${{N}}$', 'Multiplier ${{eval:500*L}}$ par ${{N}}$',
            'Rien : c\'est impossible, les unités sont différentes'],
           [r'L\'échelle est en **kilomètres**, la longueur en **mètres** : on écrit d\'abord les deux dans'
            r' ' + '$' + P(r'\text{la même unité}') + r'$, ${{eval:500*L}}~\text{m} = {{eval:L/2;d}}~'
            r'\text{km}$.',
            r'Ensuite seulement on divise par ${{N}}$. Diviser ${{eval:500*L}}$ par ${{N}}$ mélangerait'
            r' les mètres et les kilomètres.'],
           'Les deux longueurs sont-elles dans la même unité ?',
           [('N', '2..5'), ('L', '1..6')])],
    specs_choix(0, 'convertir d\'abord', ['diviser', 'multiplier', 'impossible'], {'N': 2, 'L': 1}),
    'Choix de la démarche : convertir d\'abord dans la même unité (nombres tirés ; pièges : diviser,'
    ' multiplier, impossible)', delay=45))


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


"""Écrit les 15 modèles neufs du chantier series-3e-probabilites (3e, « Simuler pour prévoir : les
probabilités ») dans scripts/questions/3-series-probabilites/.

Phase 0 validée par David le 2026-12-15 : docs/wip/series-3e-probabilites-progress.md, section
« Lot des modèles : phase 0 », groupes A à H.

Formes (comme le lot series-3e-racine-carree) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), jamais de
  calcul, ou étapes à ranger (```ranger, `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
- A1 et ALG2 : une case, trois erreurs prévues, vérifiées sur tous les tirages par ce script (aucune
  ne vaut la bonne réponse, deux erreurs d'une case jamais égales).
- Algorithmes : programmes Scratch affichés (bloc ```scratch, dictionnaire français :
  « nombre aléatoire entre (1) et (6) »), à lire ou à compléter.
Énoncés (enonces-redaction.md) : phrase à trou ; aucune consigne commune. Un coup de pouce par
variation, qui ne donne jamais la réponse.

Rangement : chaque modèle sur le nœud de son point (3-033 « événements », 3-034 et 3-035
« fréquences », 3-051 « Variables et instructions »).

Usage : python3 docs/wip/questions/series-3e-probabilites.py scripts/questions/3-series-probabilites
"""
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (comme series-3e-racine-carree.py)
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


def vrai_faux(affirmation, vrai, steps, hint, variables=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + x + '\n' for x in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    return {'statement': enonce, 'variables': variables or [], 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, x in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + x, vi, str(k), 'incorrect', variables))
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


def verifier(nom, tirages, juste, erreurs):
    """Chaque erreur ≠ bonne réponse, et deux erreurs jamais égales, sur TOUS les tirages retenus."""
    for t in tirages:
        j = juste(t)
        vus = []
        for label, f in erreurs:
            v = f(t)
            if v == j:
                sys.exit(f'⛔ {nom} : « {label} » vaut la bonne réponse sur {t}')
            if v in vus:
                sys.exit(f'⛔ {nom} : « {label} » vaut une autre erreur sur {t}')
            vus.append(v)
    if not tirages:
        sys.exit(f'⛔ {nom} : aucun tirage')
    return len(tirages)


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Ordre affiché des étapes à ranger, relevé par ranger-attendus.ts (None = pas encore relevé)
ORDRES = {
    'M3': ['3', '0', '1', '2'],
}

N_EVT = 'Probabilités > Expériences aléatoires > événements'
N_FREQ = 'Probabilités > Expériences aléatoires > fréquences'
N_PROG = 'Algorithmique > Variables et instructions'
PRIM = r'\textcolor{{{color:primary.0}}}'
UNION = r'P(A \cup B)'
INTER = r'P(A \cap B)'
RELATION = r'$P(A \cup B) + P(A \cap B) = P(A) + P(B)$'


# =============================================================================================
# A. A ou B, A et B · Cours, 3-033
# =============================================================================================

ajouter('C1-cours-carte-reunion-intersection', modele(
    'Carte : réunion et intersection d\'évènements', N_EVT, '3-033', 1,
    [carte_v(r'Que veulent dire $A \cap B$ et $A \cup B$ ? Quelle relation relie leurs'
             r' probabilités ?',
             [r'$A \cap B$ se lit « $A$ **et** $B$ » : il est réalisé quand $A$ et $B$ sont réalisés'
              r' **tous les deux**.',
              r'$A \cup B$ se lit « $A$ **ou** $B$ » : il est réalisé quand **l\'un au moins** des'
              r' deux est réalisé.',
              r'Pour tous évènements $A$ et $B$ : $' + PRIM
              + r'{P(A \cup B) + P(A \cap B) = P(A) + P(B)}$, donc'
              r' $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.',
              r'Si $A$ et $B$ sont **incompatibles** ($A \cap B$ est impossible) :'
              r' $P(A \cup B) = P(A) + P(B)$.',
              r'Dé à six faces, $A$ « pair », $B$ « multiple de $3$ » : $A \cap B=\{6\}$ et'
              r' $P(A \cup B)=\dfrac{3}{6}+\dfrac{2}{6}-\dfrac{1}{6}=\dfrac{4}{6}=\dfrac{2}{3}$.'],
             'Pense aux issues de $A \\cap B$ : dans $P(A) + P(B)$, elles sont comptées deux fois.')],
    [], 'Carte de cours : A ∩ B (et), A ∪ B (ou), P(A ∪ B) + P(A ∩ B) = P(A) + P(B), incompatibles,'
    ' exemple du dé', cours=True, carte=True))

H_C2 = 'Pense aux issues qui sont à la fois dans $A$ et dans $B$.'
ajouter('C2-cours-vrai-faux-reunion-intersection', modele(
    'Cours : vrai ou faux sur la réunion et l\'intersection', N_EVT, '3-033', 1,
    [vrai_faux(r'Pour tous évènements $A$ et $B$, $P(A \cup B) = P(A) + P(B)$.', False,
               [r'Dans $P(A) + P(B)$, les issues de $A \cap B$ sont comptées deux fois :'
                r' $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.',
                r'L\'égalité n\'est vraie que si $A$ et $B$ sont incompatibles.'], H_C2),
     vrai_faux(r'Si $A$ et $B$ sont incompatibles, alors $P(A \cap B) = 0$.', True,
               [r'Incompatibles veut dire que $A$ et $B$ ne peuvent pas être réalisés en même'
                r' temps : $A \cap B$ est impossible.',
                r'Sa probabilité est donc $0$.'], H_C2),
     vrai_faux(r'Pour tous évènements $A$ et $B$, $P(A \cup B)$ est inférieure ou égale à'
               r' $P(A) + P(B)$.', True,
               [r'$P(A \cup B) = P(A) + P(B) - P(A \cap B)$, et $P(A \cap B) \geqslant 0$.',
                r'On retire un nombre positif ou nul : $P(A \cup B) \leqslant P(A) + P(B)$.'],
               H_C2),
     vrai_faux(r'Dès que $A$ est réalisé, $A \cap B$ est réalisé.', False,
               [r'$A \cap B$ demande que $A$ **et** $B$ soient réalisés tous les deux.',
                r'C\'est $A \cup B$ qui est réalisé dès que $A$ l\'est.'], H_C2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : P(A ∪ B) n\'est pas toujours P(A) + P(B), incompatibles, P(A ∪ B) ⩽ P(A) + P(B),'
    ' « et » demande les deux', cours=True))

H_C3 = 'Dans $P(A) + P(B)$, les issues de $A \\cap B$ sont comptées deux fois.'
ajouter('C3-cours-completer-la-relation', modele(
    'Cours : compléter la relation entre P(A ∪ B) et P(A ∩ B)', N_EVT, '3-033', 1,
    [choix(r'Pour tous évènements $A$ et $B$ : $P(A \cup B) = P(A) + P(B) - \ldots$',
           r'$P(A \cap B)$', [r'$P(A) \times P(B)$', r'$1$', r'$P(A \cup B)$'],
           [r'$' + PRIM + r'{P(A \cup B) = P(A) + P(B) - P(A \cap B)}$ : on retire une fois les'
            r' issues comptées deux fois.',
            r'C\'est la relation ' + RELATION + r' du cours.'], H_C3),
     choix(r'Pour tous évènements $A$ et $B$ : $P(A \cap B) = P(A) + P(B) - \ldots$',
           r'$P(A \cup B)$', [r'$P(A) \times P(B)$', r'$1$', r'$P(A \cap B)$'],
           [r'De ' + RELATION + r', on tire $' + PRIM
            + r'{P(A \cap B) = P(A) + P(B) - P(A \cup B)}$.',
            r'$P(A) \times P(B)$ n\'est pas au programme de la relation.'], H_C3)],
    specs_choix(0, 'P(A ∩ B)', ['produit', '1', 'P(A ∪ B)'])
    + specs_choix(1, 'P(A ∪ B)', ['produit', '1', 'P(A ∩ B)']),
    'Compléter la relation : P(A ∪ B) = P(A) + P(B) − P(A ∩ B), et P(A ∩ B) = P(A) + P(B) −'
    ' P(A ∪ B)', cours=True))


# =============================================================================================
# B. A ou B, A et B · Méthodes, 3-033
# =============================================================================================

H_M1 = 'Écris la relation ' + RELATION + ' et repère la seule probabilité inconnue.'
ajouter('M1-methode-que-calculer-avec-la-relation', modele(
    'Méthode : que calculer avec P(A ∪ B) + P(A ∩ B) = P(A) + P(B) ?', N_EVT, '3-033', 2,
    [choix(r'On connaît $P(A)$, $P(B)$ et $P(A \cap B)$. Avec la relation ' + RELATION
           + r', on peut calculer :',
           r'$P(A \cup B)$', [r'rien de plus', r'$P(A) \times P(B)$',
                              r'$P(A \cap B)$ une seconde fois'],
           [r'Dans la relation, une seule probabilité est inconnue : $' + PRIM
            + r'{P(A \cup B)}$.',
            r'$P(A \cup B) = P(A) + P(B) - P(A \cap B)$.'], H_M1),
     choix(r'On connaît $P(A)$, $P(B)$ et $P(A \cup B)$. Avec la relation ' + RELATION
           + r', on peut calculer :',
           r'$P(A \cap B)$', [r'rien de plus', r'$P(A) \times P(B)$',
                              r'$P(A \cup B)$ une seconde fois'],
           [r'La seule probabilité inconnue de la relation est $' + PRIM + r'{P(A \cap B)}$.',
            r'$P(A \cap B) = P(A) + P(B) - P(A \cup B)$.'], H_M1),
     choix(r'$A$ et $B$ sont incompatibles. On connaît $P(A)$ et $P(B)$. Pour calculer'
           r' $P(A \cup B)$ :',
           r'on additionne $P(A)$ et $P(B)$',
           [r'il manque $P(A \cap B)$ : on ne peut pas',
            r'on multiplie $P(A)$ par $P(B)$',
            r'on calcule $1 - P(A) - P(B)$'],
           [r'Incompatibles : $A \cap B$ est impossible, donc $P(A \cap B) = 0$.',
            r'La relation donne $' + PRIM + r'{P(A \cup B) = P(A) + P(B)}$ : rien ne manque.'],
           H_M1)],
    specs_choix(0, 'P(A ∪ B)', ['rien', 'produit', 'P(A ∩ B)'])
    + specs_choix(1, 'P(A ∩ B)', ['rien', 'produit', 'P(A ∪ B)'])
    + specs_choix(2, 'somme', ['il manque', 'produit', '1 − somme']),
    'Choisir ce que la relation permet de calculer : P(A ∪ B), P(A ∩ B), cas des évènements'
    ' incompatibles (pièges : « il manque P(A ∩ B) », le produit)', cours=True, delay=45))


def tableau(lignes, colonnes, valeurs):
    return ('\n\n```tableau-croise\nlignes: ' + ' ; '.join(lignes) + '\ncolonnes: '
            + ' ; '.join(colonnes) + '\n'
            + ''.join(l + ' = ' + ' ; '.join(v) + '\n' for l, v in zip(lignes, valeurs)) + '```')


H_M2 = 'Une issue qui est dans les deux à la fois ne doit être comptée qu\'une fois.'
ajouter('M2-methode-compter-a-ou-b-dans-un-tableau', modele(
    'Méthode : compter les issues de « A ou B » dans un tableau', N_EVT, '3-033', 2,
    [choix(r'Dans une volière, on a compté les oiseaux selon leur espèce et leur sexe.'
           + tableau(['Perruches', 'Canaris'], ['Mâles', 'Femelles'], [['12', '9'], ['7', '14']])
           + '\n\nPour compter les oiseaux qui sont des perruches **ou** des mâles, on additionne :',
           r'les cases « Perruches, Mâles », « Perruches, Femelles » et « Canaris, Mâles »',
           [r'le total de la ligne « Perruches » et le total de la colonne « Mâles »',
            r'la seule case « Perruches, Mâles »',
            r'toutes les cases du tableau'],
           [r'Un oiseau convient s\'il est une perruche, ou un mâle, ou les deux : ce sont $'
            + PRIM + r'{\text{trois cases}}$.',
            r'Le total de la ligne plus le total de la colonne compte deux fois la case'
            r' « Perruches, Mâles » ; la seule case commune, c\'est « perruche **et** mâle ».'],
           H_M2),
     choix(r'Dans une classe, on a relevé le régime des élèves.'
           + tableau(['Filles', 'Garçons'], ['Demi-pensionnaires', 'Externes'],
                     [['10', '4'], ['8', '6']])
           + '\n\nPour compter les élèves qui sont des filles **ou** des externes, on additionne :',
           r'les cases « Filles, Demi-pensionnaires », « Filles, Externes » et'
           r' « Garçons, Externes »',
           [r'le total de la ligne « Filles » et le total de la colonne « Externes »',
            r'la seule case « Filles, Externes »',
            r'toutes les cases du tableau'],
           [r'Un élève convient s\'il est une fille, ou externe, ou les deux : ce sont $' + PRIM
            + r'{\text{trois cases}}$.',
            r'Ligne plus colonne compte deux fois la case « Filles, Externes » : c\'est la'
            r' soustraction de $P(A \cap B)$ dans la relation.'], H_M2)],
    specs_choix(0, 'trois cases', ['ligne + colonne', 'case commune', 'tout'])
    + specs_choix(1, 'trois cases', ['ligne + colonne', 'case commune', 'tout']),
    'Compter les issues de « A ou B » dans un tableau à double entrée, la case commune une fois'
    ' (pièges : ligne + colonne, case commune seule, tout le tableau)', cours=True, delay=45))

ETAPES_M3 = [r'Écrire $A$ et $B$ comme des ensembles d\'issues.',
             r'Écrire l\'évènement $A \cap B$.',
             r'Calculer $P(A)$, $P(B)$ et $P(A \cap B)$.',
             r'Calculer $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.']
ajouter('M3-methode-ranger-calculer-p-a-ou-b', modele(
    'Méthode : les étapes pour calculer P(A ∪ B)', N_EVT, '3-033', 2,
    [ranger(r'On lance un dé équilibré à douze faces. $A$ est l\'évènement « obtenir un nombre'
            r' pair » et $B$ l\'évènement « obtenir un multiple de $3$ ». On veut calculer'
            r' $P(A \cup B)$. Remets les étapes dans l\'ordre.', ETAPES_M3,
            [r'$A=\{2;4;6;8;10;12\}$, $B=\{3;6;9;12\}$, donc $A \cap B=\{6;12\}$.',
             r'$P(A \cup B)=\dfrac{6}{12}+\dfrac{4}{12}-\dfrac{2}{12}=' + PRIM
             + r'{\dfrac{8}{12}=\dfrac{2}{3}}$.'],
            'Pour calculer $P(A \\cap B)$, il faut d\'abord savoir quelles issues sont dans $A$ et'
            ' dans $B$.')],
    [],  # specs ajoutées plus bas, quand l'ordre affiché est relevé
    'Étapes à ranger : écrire A et B, puis A ∩ B, les probabilités, la relation', cours=True,
    delay=60))


# =============================================================================================
# C. Stabilisation des fréquences · Cours, 3-035
# =============================================================================================

ajouter('C4-cours-carte-stabilisation-des-frequences', modele(
    'Carte : la stabilisation des fréquences', N_FREQ, '3-035', 1,
    [carte_v(r'Que devient la fréquence d\'une issue quand on répète une expérience un très grand'
             r' nombre de fois ? À quoi cela sert-il ?',
             [r'Fréquence d\'une issue $=\dfrac{\text{nombre de fois où elle est sortie}}'
              r'{\text{nombre de répétitions}}$.',
              r'Sur peu de répétitions, la fréquence **fluctue** : elle change d\'une série à'
              r' l\'autre.',
              r'Quand le nombre de répétitions augmente, elle $' + PRIM
              + r'{\text{se stabilise autour de la probabilité}}$.',
              r'Lancers d\'une punaise, fréquence de « pointe en haut » :'
              '\n\n| Lancers | Fréquence |\n|---|---|\n| $10$ | $0{,}5$ |\n| $100$ | $0{,}41$ |'
              '\n| $1\\,000$ | $0{,}383$ |\n| $10\\,000$ | $0{,}379$ |',
              r'On **estime** ainsi une probabilité qu\'on ne sait pas calculer : ici environ'
              r' $0{,}38$. Une fréquence reste une estimation, jamais la probabilité exacte.'],
             'Pense à ce qui se passe si on lance une pièce $10$ fois, puis $10\\,000$ fois.')],
    [], 'Carte de cours : fréquence, fluctuation, stabilisation autour de la probabilité, estimer une'
    ' probabilité (punaise)', cours=True, carte=True))

H_C5 = 'Distingue ce qui se passe sur peu de répétitions et sur un très grand nombre.'
ajouter('C5-cours-vrai-faux-stabilisation-des-frequences', modele(
    'Cours : vrai ou faux sur la stabilisation des fréquences', N_FREQ, '3-035', 1,
    [vrai_faux(r'Sur $10$ lancers d\'une pièce équilibrée, on obtient forcément $5$ fois Pile.',
               False,
               [r'Sur peu de lancers, la fréquence **fluctue** : on peut obtenir $3$, $6$ ou $7$'
                r' fois Pile.',
                r'La probabilité $\dfrac{1}{2}$ ne dit rien de sûr sur $10$ lancers.'], H_C5),
     vrai_faux(r'En général, plus on répète une expérience, plus la fréquence d\'une issue est'
               r' proche de sa probabilité.', True,
               [r'C\'est la **stabilisation** des fréquences : sur un grand nombre de répétitions,'
                r' la fréquence se rapproche de la probabilité.'], H_C5),
     vrai_faux(r'La fréquence de Pile obtenue sur $10\,000$ lancers d\'une pièce équilibrée est'
               r' égale à $0{,}5$.', False,
               [r'Elle en est **proche** (par exemple $0{,}497$), mais pas forcément égale.',
                r'Une fréquence est une estimation de la probabilité.'], H_C5),
     vrai_faux(r'Pour estimer la probabilité qu\'une punaise tombe pointe en haut, on peut la'
               r' lancer un grand nombre de fois.', True,
               [r'On ne sait pas calculer cette probabilité : la fréquence observée sur un grand'
                r' nombre de lancers en donne une **estimation**.'], H_C5)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : fluctuation sur peu de lancers, stabilisation, fréquence ≠ probabilité,'
    ' estimer une probabilité', cours=True))


# =============================================================================================
# D. Stabilisation des fréquences · Méthodes, 3-035
# =============================================================================================

H_M4 = 'Une fréquence est d\'autant plus fiable qu\'elle porte sur beaucoup de répétitions.'
ajouter('M4-methode-estimer-une-probabilite', modele(
    'Méthode : estimer une probabilité par une fréquence', N_FREQ, '3-035', 2,
    [choix(r'Une punaise peut tomber pointe en haut ou pointe en bas. Pour estimer la probabilité'
           r' qu\'elle tombe pointe en haut, on :',
           r'la lance un grand nombre de fois et on calcule la fréquence de « pointe en haut »',
           [r'la lance deux fois et on regarde le résultat',
            r'dit $\dfrac{1}{2}$, car il y a deux issues',
            r'ne peut rien faire : cette probabilité ne se calcule pas'],
           [r'Les deux issues n\'ont pas la même chance : $\dfrac{1}{2}$ ne convient pas.',
            r'On $' + PRIM + r'{\text{répète un grand nombre de fois}}$ : la fréquence se'
            r' stabilise autour de la probabilité et l\'estime.'], H_M4),
     choix(r'Pour estimer la probabilité qu\'une punaise tombe pointe en haut, Inès l\'a lancée'
           r' ${{p}}$ fois et Malo ${{g}}\,000$ fois. Quelle estimation choisir ?',
           r'celle de Malo, qui a fait le plus de lancers',
           [r'celle dont la fréquence est la plus proche de $0{,}5$',
            r'celle d\'Inès, qui a lancé en premier',
            r'les deux se valent'],
           [r'Plus il y a de lancers, plus la fréquence est proche de la probabilité, en général.',
            r'On choisit $' + PRIM + r'{\text{l\'estimation de Malo}}$ : ${{g}}\,000$ lancers'
            r' contre ${{p}}$.'], H_M4, [var('p', '10..30'), var('g', '2..5')])],
    specs_choix(0, 'grand nombre', ['deux fois', '1/2', 'rien'])
    + specs_choix(1, 'le plus de lancers', ['proche de 0,5', 'le premier', 'se valent'],
                  {'p': 20, 'g': 3}),
    'Estimer une probabilité par la fréquence sur un grand nombre de répétitions ; choisir'
    ' l\'estimation qui porte sur le plus de répétitions', cours=True, delay=45))


# =============================================================================================
# E. Stabilisation des fréquences · Applications, 3-035
# =============================================================================================

M_A1_K = ('Tu as recopié le nombre de « pointe en haut » sur $1\\,000$ lancers : sur ${{eval:100*j}}$'
          ' lancers, on multiplie ${{eval:100*j}}$ par la fréquence $0{,}{{m}}$.')
M_A1_MOITIE = ('Les deux issues n\'ont pas la même chance : utilise la fréquence $0{,}{{m}}$, pas'
               ' $\\dfrac{1}{2}$.')
M_A1_BAS = ('Tu as compté les « pointe en bas » : la fréquence de « pointe en haut » est'
            ' $0{,}{{m}}$.')
M_A1_SIXIEME = ('Le dé est truqué : la probabilité n\'est pas $\\dfrac{1}{6}$. On l\'estime par la'
                ' fréquence observée.')
M_A1_EFFECTIF = ('C\'est le nombre de fois où le $6$ est sorti : divise-le par le nombre de'
                 ' lancers.')
M_A1_POURCENT = ('Une probabilité est comprise entre $0$ et $1$ : divise par le nombre de lancers,'
                 ' $1\\,000$, pas par $10$.')
ajouter('A1-se-servir-d-une-probabilite-estimee', modele(
    'Se servir d\'une probabilité estimée par une fréquence', N_FREQ, '3-035', 2,
    [variation(r'On a lancé une punaise $1\,000$ fois : elle est tombée ${{eval:10*m}}$ fois'
               r' pointe en haut. On la lance encore ${{eval:100*j}}$ fois.'
               '\n\nOn peut s\'attendre à la voir pointe en haut environ $?$ fois.',
               [{'expectedAnswer': '{{eval:j*m}}',
                 'expectedErrors': [
                     erreur('{{eval:10*m}}', M_A1_K, 'Effectif recopié'),
                     erreur('{{eval:50*j}}', M_A1_MOITIE, 'Une chance sur deux'),
                     erreur('{{eval:j*(100-m)}}', M_A1_BAS, 'Pointe en bas')]}],
               [r'Sur $1\,000$ lancers, la fréquence de « pointe en haut » est'
                r' $\dfrac{ {{eval:10*m}} }{1\,000}=0{,}{{m}}$ : c\'est une estimation de la'
                r' probabilité.',
                r'Sur ${{eval:100*j}}$ lancers : ${{eval:100*j}}\times0{,}{{m}}=' + PRIM
                + r'{ {{eval:j*m}} }$ fois environ.'],
               'Calcule d\'abord la fréquence de « pointe en haut » sur les $1\\,000$ lancers.',
               [var('m', '25..45'), var('j', '2..8')], ['m-5*floor(m/5)!=0']),
     variation(r'On soupçonne un dé d\'être truqué. Sur $1\,000$ lancers, le $6$ est sorti'
               r' ${{eval:10*m}}$ fois.'
               '\n\nUne estimation de la probabilité d\'obtenir $6$ avec ce dé est $?$.',
               [{'expectedAnswer': '{{eval:m/100}}', 'acceptDecimal': True,
                 'expectedErrors': [
                     erreur('\\frac{1}{6}', M_A1_SIXIEME, 'Dé équilibré'),
                     erreur('{{eval:10*m}}', M_A1_EFFECTIF, 'Effectif'),
                     erreur('{{m}}', M_A1_POURCENT, 'Pourcentage sans %')]}],
               [r'Sur un grand nombre de lancers, la fréquence observée estime la probabilité.',
                r'Fréquence du $6$ : $\dfrac{ {{eval:10*m}} }{1\,000}=' + PRIM
                + r'{0{,}{{m}} }$. Le dé semble truqué : un dé équilibré donnerait environ'
                r' $0{,}17$.'],
               'Une fréquence, c\'est un nombre de fois divisé par un nombre de lancers.',
               [var('m', '21..40')], ['m-10*floor(m/10)!=0'])],
    [],  # specs ajoutées plus bas
    'Estimer une probabilité par une fréquence (dé truqué), s\'en servir pour prévoir un nombre de'
    ' succès (punaise)', delay=60))


# =============================================================================================
# F. Simuler des épreuves indépendantes · Cours, 3-034
# =============================================================================================

H_C6 = 'Deux épreuves sont indépendantes quand le résultat de la première ne change rien à la seconde.'
ajouter('C6-cours-vrai-faux-epreuves-independantes', modele(
    'Cours : vrai ou faux sur les épreuves indépendantes (3e)', N_FREQ, '3-034', 1,
    [vrai_faux(r'On lance deux dés. Le nombre obtenu avec le premier ne change rien aux chances'
               r' du second.', True,
               [r'Un dé n\'a pas de mémoire et ne « voit » pas l\'autre : les deux lancers sont des'
                r' épreuves **indépendantes**.'], H_C6),
     vrai_faux(r'On tire une boule dans une urne, on la **remet**, puis on en tire une seconde. Les'
               r' deux tirages sont indépendants.', True,
               [r'La boule est remise : l\'urne est la même au second tirage.',
                r'Le premier tirage ne change pas les chances du second : ils sont indépendants.'],
               H_C6),
     vrai_faux(r'On tire une boule dans une urne, on ne la remet **pas**, puis on en tire une'
               r' seconde. Les deux tirages sont indépendants.', False,
               [r'Sans remise, l\'urne a changé : elle a une boule de moins, de la couleur tirée.',
                r'Les chances du second tirage dépendent du premier : ils ne sont pas'
                r' indépendants.'], H_C6),
     vrai_faux(r'Une simulation de $1\,000$ lancers de deux dés donne la probabilité exacte'
               r' d\'obtenir un double.', False,
               [r'Une simulation donne une **fréquence**, qui fluctue d\'une simulation à l\'autre.',
                r'Elle est proche de la probabilité $\dfrac{6}{36}=\dfrac{1}{6}$, sans lui être'
                r' forcément égale.'], H_C6)],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, False),
    'Vrai ou faux : deux dés indépendants, tirages avec et sans remise, une simulation donne une'
    ' fréquence', cours=True))


# =============================================================================================
# G. Simuler des épreuves indépendantes · Méthodes, 3-034
# =============================================================================================

H_M5 = 'Chaque nombre tiré doit représenter une issue, et toutes les issues doivent avoir la bonne chance.'
ajouter('M5-methode-quel-tirage-pour-simuler', modele(
    'Méthode : quel tirage au hasard pour simuler l\'expérience ?', N_FREQ, '3-034', 2,
    [choix(r'Pour simuler le lancer d\'une pièce équilibrée sur un ordinateur, on tire au hasard :',
           r'un entier entre $1$ et $2$ ($1$ pour Pile, $2$ pour Face)',
           [r'un entier entre $1$ et $6$', r'un entier entre $0$ et $2$',
            r'un entier entre $1$ et $10$'],
           [r'La pièce a $' + PRIM + r'{\text{deux issues}}$ de même chance : il faut deux nombres'
            r' de même chance, $1$ et $2$.',
            r'Entre $0$ et $2$, il y aurait trois nombres pour deux issues.'], H_M5),
     choix(r'Pour simuler le lancer d\'un dé équilibré à six faces, on tire au hasard :',
           r'un entier entre $1$ et $6$',
           [r'un entier entre $0$ et $6$', r'un entier entre $1$ et $7$',
            r'un entier entre $1$ et $12$'],
           [r'Le dé a six issues de même chance : $1$, $2$, $3$, $4$, $5$, $6$, donc $' + PRIM
            + r'{\text{un entier entre } 1 \text{ et } 6}$.',
            r'Entre $0$ et $6$ ou entre $1$ et $7$, il y a sept nombres : un de trop.'], H_M5),
     choix(r'Une urne contient $3$ boules rouges et $2$ boules vertes. Pour simuler le tirage'
           r' d\'une boule au hasard, on tire au hasard :',
           r'un entier entre $1$ et $5$ ; de $1$ à $3$, la boule est rouge',
           [r'un entier entre $1$ et $2$ ; $1$ pour rouge, $2$ pour vert',
            r'un entier entre $1$ et $3$ ; $1$ pour rouge',
            r'un entier entre $1$ et $5$ ; de $1$ à $2$, la boule est rouge'],
           [r'L\'urne a $5$ boules de même chance : un entier entre $1$ et $5$, un par boule.',
            r'Trois nombres sur cinq pour les trois boules rouges : $' + PRIM
            + r'{\text{de } 1 \text{ à } 3}$, la boule est rouge.',
            r'Entre $1$ et $2$, rouge et vert auraient la même chance, ce qui est faux.'], H_M5)],
    specs_choix(0, 'entre 1 et 2', ['1 à 6', '0 à 2', '1 à 10'])
    + specs_choix(1, 'entre 1 et 6', ['0 à 6', '1 à 7', '1 à 12'])
    + specs_choix(2, '1 à 5, rouge 1 à 3', ['1 à 2', '1 à 3', 'rouge 1 à 2']),
    'Choisir le tirage d\'un entier au hasard qui simule une pièce, un dé, une urne (pièges : un'
    ' nombre de trop, issues de chances différentes)', cours=True, delay=45))


# =============================================================================================
# H. Simuler avec un programme · Algorithmes, 3-051
# =============================================================================================

def scratch(lignes):
    return '\n\n```scratch\n' + '\n'.join(lignes) + '\n```'


SCR_DE = scratch(['quand @greenFlag est cliqué',
                  'mettre [résultat v] à (nombre aléatoire entre (1) et (6))',
                  'dire (résultat) pendant (2) secondes'])
SCR_PIECE = scratch(['quand @greenFlag est cliqué',
                     'mettre [résultat v] à (nombre aléatoire entre (1) et (2))',
                     'si <(résultat) = [1]> alors',
                     'dire [Pile] pendant (2) secondes',
                     'sinon',
                     'dire [Face] pendant (2) secondes',
                     'fin'])
SCR_SOMME = scratch(['quand @greenFlag est cliqué',
                     'mettre [a v] à (nombre aléatoire entre (1) et (6))',
                     'mettre [b v] à (nombre aléatoire entre (1) et (6))',
                     'dire ((a) + (b)) pendant (2) secondes'])
H_ALG1 = 'Regarde entre quels nombres le programme tire au hasard, et combien de fois.'
ajouter('ALG1-scratch-que-simule-ce-programme', modele(
    'Scratch : que simule ce programme ?', N_PROG, '3-051', 2,
    [choix(r'Voici un programme.' + SCR_DE + '\n\nCe programme simule :',
           r'le lancer d\'un dé équilibré à six faces',
           [r'le lancer d\'une pièce', r'le lancer de deux dés et leur somme',
            r'le lancer de six pièces'],
           [r'« nombre aléatoire entre $1$ et $6$ » donne $1$, $2$, $3$, $4$, $5$ ou $6$, avec la'
            r' même chance.',
            r'C\'est $' + PRIM + r'{\text{le lancer d\'un dé à six faces}}$.'], H_ALG1),
     choix(r'Voici un programme.' + SCR_PIECE + '\n\nCe programme simule :',
           r'le lancer d\'une pièce équilibrée',
           [r'le lancer d\'un dé équilibré à six faces', r'le lancer de deux pièces',
            r'un jeu où l\'on gagne une fois sur trois'],
           [r'Le programme tire $1$ ou $2$, avec la même chance, et dit Pile pour $1$, Face pour'
            r' $2$.',
            r'C\'est $' + PRIM + r'{\text{le lancer d\'une pièce}}$.'], H_ALG1),
     choix(r'Voici un programme.' + SCR_SOMME + '\n\nCe programme simule :',
           r'le lancer de deux dés à six faces, et la somme des deux nombres',
           [r'le lancer d\'un dé à douze faces', r'le lancer d\'un dé à six faces',
            r'le lancer de deux pièces'],
           [r'Le programme tire deux nombres entre $1$ et $6$, l\'un après l\'autre : ce sont'
            r' deux dés, et il dit leur somme.',
            r'Ce n\'est pas un dé à douze faces : la somme va de $2$ à $12$, et les sommes n\'ont'
            r' pas toutes la même chance ($7$ sort plus souvent que $2$).'], H_ALG1)],
    specs_choix(0, 'un dé', ['pièce', 'deux dés', 'six pièces'])
    + specs_choix(1, 'une pièce', ['dé', 'deux pièces', 'un sur trois'])
    + specs_choix(2, 'somme de deux dés', ['dé à 12 faces', 'un dé', 'deux pièces']),
    'Lire un programme Scratch avec « nombre aléatoire entre » : un dé, une pièce, la somme de deux'
    ' dés (piège : un dé à douze faces)', cours=True, delay=45))

REPET = '{{if:k==0|1000|{{if:k==1|5000|10000}}}}'
REPET_T = '{{if:k==0|1\\,000|{{if:k==1|5\\,000|10\\,000}}}}'
SCR_FREQ6 = scratch(['quand @greenFlag est cliqué',
                     'mettre [compteur v] à (0)',
                     'répéter (' + REPET + ') fois',
                     'si <(nombre aléatoire entre (1) et (6)) = [6]> alors',
                     'ajouter (1) à [compteur v]',
                     'fin',
                     'fin',
                     'dire ((compteur) / (' + REPET + '))'])
SCR_FREQ7 = scratch(['quand @greenFlag est cliqué',
                     'mettre [compteur v] à (0)',
                     'répéter (' + REPET + ') fois',
                     'mettre [a v] à (nombre aléatoire entre (1) et (6))',
                     'mettre [b v] à (nombre aléatoire entre (1) et (6))',
                     'si <((a) + (b)) = [7]> alors',
                     'ajouter (1) à [compteur v]',
                     'fin',
                     'fin',
                     'dire ((compteur) / (' + REPET + '))'])
M_ALG2_6 = 'Le programme divise le compteur par le nombre de lancers : il dit une fréquence, pas $6$.'
M_ALG2_MOITIE = ('« Le $6$ sort ou ne sort pas » ne fait pas une chance sur deux : le dé a six faces'
                 ' de même chance.')
M_ALG2_CONTRAIRE = ('Le compteur augmente quand le dé donne $6$ : c\'est la fréquence du $6$, pas'
                    ' celle de « ne pas obtenir $6$ ».')
M_ALG2_ONZE = ('Il y a onze sommes possibles, mais elles n\'ont pas la même chance : compte les'
               ' issues dans le tableau des $36$ couples.')
M_ALG2_SEPT = 'Le $7$ est la somme cherchée, pas le nombre de couples qui la donnent.'
M_ALG2_UN = ('Plusieurs couples donnent $7$ : $(1;6)$, $(2;5)$, $(3;4)$, $(4;3)$, $(5;2)$, $(6;1)$.')
ajouter('ALG2-scratch-la-frequence-affichee', modele(
    'Scratch : la fréquence affichée par une simulation', N_PROG, '3-051', 2,
    [variation(r'Voici un programme.' + SCR_FREQ6
               + '\n\nLe nombre que dit ce programme est proche d\'une probabilité. Cette'
               ' probabilité est $?$.',
               [{'expectedAnswer': '\\frac{1}{6}',
                 'expectedErrors': [
                     erreur('6', M_ALG2_6, 'La face cherchée'),
                     erreur('\\frac{1}{2}', M_ALG2_MOITIE, 'Sort ou ne sort pas'),
                     erreur('\\frac{5}{6}', M_ALG2_CONTRAIRE, 'Évènement contraire')]}],
               [r'Le programme lance un dé ' + REPET_T + r' fois et compte les $6$ : il dit la'
                r' **fréquence** du $6$.',
                r'Sur un grand nombre de lancers, elle est proche de la probabilité d\'obtenir'
                r' $6$ : $' + PRIM + r'{\dfrac{1}{6} }$.'],
               'Que compte la variable « compteur » ? Par quoi est-elle divisée ?',
               [var('k', '0..2')]),
     variation(r'Voici un programme.' + SCR_FREQ7
               + '\n\nLe nombre que dit ce programme est proche d\'une probabilité. Cette'
               ' probabilité est $?$.',
               [{'expectedAnswer': '\\frac{1}{6}',
                 'expectedErrors': [
                     erreur('\\frac{1}{11}', M_ALG2_ONZE, 'Onze sommes'),
                     erreur('\\frac{7}{36}', M_ALG2_SEPT, 'Sept couples'),
                     erreur('\\frac{1}{36}', M_ALG2_UN, 'Un seul couple')]}],
               [r'Le programme lance deux dés ' + REPET_T + r' fois et compte les sommes égales à'
                r' $7$ : il dit la **fréquence** de la somme $7$.',
                r'Sur les $36$ couples de même chance, $6$ donnent $7$ : la probabilité est $'
                + PRIM + r'{\dfrac{6}{36}=\dfrac{1}{6} }$.'],
               'Fais le tableau des $36$ couples et compte ceux dont la somme vaut $7$.',
               [var('k', '0..2')])],
    [spec('v0 : 1/6', 0, '\\frac{1}{6}', 'correct', {'k': 2}),
     spec('Erreur : 6', 0, '6', 'incorrect', {'k': 2}, M_ALG2_6),
     spec('Erreur : 1/2', 0, '\\frac{1}{2}', 'incorrect', {'k': 2}, M_ALG2_MOITIE),
     spec('Erreur : 5/6', 0, '\\frac{5}{6}', 'incorrect', {'k': 2}, M_ALG2_CONTRAIRE),
     spec('v1 : 1/6', 1, '\\frac{1}{6}', 'correct', {'k': 0}),
     spec('Erreur : 1/11', 1, '\\frac{1}{11}', 'incorrect', {'k': 0}, M_ALG2_ONZE),
     spec('Erreur : 7/36', 1, '\\frac{7}{36}', 'incorrect', {'k': 0}, M_ALG2_SEPT),
     spec('Erreur : 1/36', 1, '\\frac{1}{36}', 'incorrect', {'k': 0}, M_ALG2_UN)],
    'Lire la fréquence que dit un programme Scratch de simulation et la probabilité dont elle est'
    ' proche : le 6 d\'un dé, la somme 7 de deux dés', delay=90))

SCR_TROU7 = scratch(['quand @greenFlag est cliqué',
                     'mettre [compteur v] à (0)',
                     'répéter (1000) fois',
                     'mettre [a v] à (nombre aléatoire entre (1) et (6))',
                     'mettre [b v] à (nombre aléatoire entre (1) et (6))',
                     'si <> alors',
                     'ajouter (1) à [compteur v]',
                     'fin',
                     'fin',
                     'dire (compteur)'])
H_ALG3 = 'Les variables $a$ et $b$ sont les deux dés : la condition doit parler des deux.'
ajouter('ALG3-scratch-completer-une-simulation-de-deux-des', modele(
    'Scratch : compléter une simulation de deux dés', N_PROG, '3-051', 2,
    [choix(r'Ce programme simule $1\,000$ lancers de deux dés. Il doit compter les lancers dont la'
           r' **somme** vaut $7$.' + SCR_TROU7 + '\n\nLa condition à écrire après « si » est :',
           r'$a + b = 7$',
           [r'$a = 7$', r'« nombre aléatoire entre $2$ et $12$ » $= 7$', r'$a = b$'],
           [r'$a$ et $b$ sont les deux dés : la somme vaut $7$ quand $' + PRIM + r'{a + b = 7}$.',
            r'$a = 7$ n\'arrive jamais ; un nombre au hasard entre $2$ et $12$ ne simule pas deux'
            r' dés : toutes les sommes y auraient la même chance.'], H_ALG3),
     choix(r'Ce programme simule $1\,000$ lancers de deux dés. Il doit compter les **doubles**'
           r' (les deux dés donnent le même nombre).' + SCR_TROU7
           + '\n\nLa condition à écrire après « si » est :',
           r'$a = b$',
           [r'$a = 1$ et $b = 1$', r'$a + b = 2$', r'$a + b = 12$'],
           [r'Un double, c\'est le même nombre sur les deux dés : $' + PRIM + r'{a = b}$.',
            r'$a = 1$ et $b = 1$ (somme $2$) ne compte que le double $1$ ; il y a six doubles.'],
           H_ALG3)],
    specs_choix(0, 'a + b = 7', ['a = 7', 'aléatoire 2 à 12', 'a = b'])
    + specs_choix(1, 'a = b', ['a = 1 et b = 1', 'somme 2', 'somme 12']),
    'Compléter la condition d\'un programme Scratch qui simule deux dés : somme égale à 7, doubles'
    ' (pièges : un seul dé, un nombre entre 2 et 12)', cours=True, delay=60))


# =============================================================================================
# Vérification des erreurs prévues sur TOUS les tirages, et specs calculées
# =============================================================================================

# A1 v0 : m ∈ 25..45 non multiple de 5 (sinon 10m = 50j pour j = m/5), j ∈ 2..8
T0 = [{'m': m, 'j': j} for m in range(25, 46) if m % 5 for j in range(2, 9)]
n0 = verifier('A1 v0', T0, lambda t: t['j'] * t['m'],
              [('effectif', lambda t: 10 * t['m']), ('moitié', lambda t: 50 * t['j']),
               ('pointe en bas', lambda t: t['j'] * (100 - t['m']))])
# A1 v1 : m ∈ 21..40 non multiple de 10 ; réponse m/100
T1 = [{'m': m} for m in range(21, 41) if m % 10]
n1 = verifier('A1 v1', T1, lambda t: Fr(t['m'], 100),
              [('1/6', lambda t: Fr(1, 6)), ('effectif', lambda t: Fr(10 * t['m'])),
               ('pourcentage', lambda t: Fr(t['m']))])
# ALG2 : réponses fixes
verifier('ALG2 v0', [{}], lambda t: Fr(1, 6), [('6', lambda t: Fr(6)), ('1/2', lambda t: Fr(1, 2)),
                                              ('5/6', lambda t: Fr(5, 6))])
verifier('ALG2 v1', [{}], lambda t: Fr(1, 6), [('1/11', lambda t: Fr(1, 11)),
                                              ('7/36', lambda t: Fr(7, 36)),
                                              ('1/36', lambda t: Fr(1, 36))])
print('A1 :', n0, 'et', n1, 'tirages vérifiés ; ALG2 : réponses fixes vérifiées')


def sub(message, t):
    """Message tel que le juge le rend sous les variables t (substitutions simples)."""
    for k, v in t.items():
        message = message.replace('{{eval:100*j}}', str(100 * t['j'])) if k == 'j' else message
        message = message.replace('{{' + k + '}}', str(v))
    return message


V0 = {'m': 38, 'j': 5}
V1 = {'m': 27}
A1 = dict(MODELES)['A1-se-servir-d-une-probabilite-estimee']
A1['testSpecs'] = [
    spec('v0 : 500 × 0,38', 0, '190', 'correct', V0),
    spec('Erreur : effectif recopié', 0, '380', 'incorrect', V0, sub(M_A1_K, V0)),
    spec('Erreur : une chance sur deux', 0, '250', 'incorrect', V0, sub(M_A1_MOITIE, V0)),
    spec('Erreur : pointe en bas', 0, '310', 'incorrect', V0, sub(M_A1_BAS, V0)),
    spec('v1 : 0,27', 1, '0{,}27', 'correct', V1),
    spec('Erreur : 1/6', 1, '\\frac{1}{6}', 'incorrect', V1, M_A1_SIXIEME),
    spec('Erreur : effectif', 1, '270', 'incorrect', V1, M_A1_EFFECTIF),
    spec('Erreur : pourcentage sans %', 1, '27', 'incorrect', V1, M_A1_POURCENT)]

if ORDRES['M3']:
    dict(MODELES)['M3-methode-ranger-calculer-p-a-ou-b']['testSpecs'] = specs_ranger(0, ORDRES['M3'])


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

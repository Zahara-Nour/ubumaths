"""Modèles neufs du chantier motifs-construire : « Motif évolutif : construire l'étape suivante ».

Phase 0 du 2026-11-29, validée par David (« je te suis », journal
docs/wip/motifs-construire-progress.md) : trois modèles neufs, un par point (CM1-066, CM2-069,
6-143), dessins fixes par variation (4 ou 5 variations), niveaux CM1 1, CM2 1, 6e 2.

Bloc ```motif (outil n° 72, docs/systeme/ubumark.md § Motif à continuer) : trois étapes données,
la quatrième est celle que l'élève construit ; le bloc porte SA case (posée par le générateur),
ni `blanks` ni `[_]`. Une case de geste n'a pas d'erreurs prévues : les messages du bloc (il
manque, de trop, tournée, pas la bonne forme) en tiennent lieu.

Les dessins sont calculés ici (jetons : cases ; allumettes : carrés ; cubes : hauteurs) et
écrits dans le bloc ; les specs répondent comme la grille de l'élève (grille fine `0`/`1`,
hauteurs pour les cubes). Toute réponse fausse tient dans la grille de l'élève (la boîte de
l'étape 4 plus un carreau, un point, une pile de chaque côté).

Usage : python3 docs/wip/questions/motifs-construire.py scripts/questions/motifs-construire
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

NOEUD = 'Algèbre > Premiers pas algébriques > suites de motifs'

# --- Fichiers ----------------------------------------------------------------------------


def modele(title, description, grades, level, motifs, point):
    return {'rangement': {'noeud': NOEUD, 'point': point}, 'title': title,
            'description': description, 'grades': grades, 'level': level, 'delay': 120,
            'status': 'draft', 'variations': [variation(m) for m in motifs],
            'testSpecs': specs_de(motifs)}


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


def spec(desc, vi, status, answer):
    return {'description': desc, 'variationIndex': vi, 'variables': {},
            'expected': {'status': status}, 'answers': [answer]}


# --- Jetons : un ensemble de cases (rangée, colonne), rangée 0 en haut ----------------------


def boite(points):
    ys = [y for y, _ in points]
    xs = [x for _, x in points]
    return min(ys), min(xs), max(ys), max(xs)


def jetons_dessin(cases):
    y0, x0, y1, x1 = boite(cases)
    return [' '.join('o' if (y, x) in cases else '.' for x in range(x0, x1 + 1))
            for y in range(y0, y1 + 1)]


def jetons_reponse(cases, marge=0):
    y0, x0, y1, x1 = boite(cases)
    return '/'.join(''.join('1' if (y, x) in cases else '0'
                            for x in range(x0 - marge, x1 + 1 + marge))
                    for y in range(y0 - marge, y1 + 1 + marge))


# --- Allumettes : un ensemble d'allumettes en grille fine (coins aux places paires) --------


def allumettes(carres):
    """Les allumettes d'un ensemble de carrés (rangée, colonne)"""
    sticks = set()
    for r, c in carres:
        y, x = 2 * r, 2 * c
        sticks |= {(y, x + 1), (y + 2, x + 1), (y + 1, x), (y + 1, x + 2)}
    return sticks


def contour(carres):
    """Les allumettes qui ne bordent qu'un carré"""
    compte = {}
    for r, c in carres:
        for s in allumettes({(r, c)}):
            compte[s] = compte.get(s, 0) + 1
    return {s for s, n in compte.items() if n == 1}


def boite_coins(sticks):
    """La boîte des allumettes, sur les coins (rangées et colonnes paires) qui la bordent"""
    y0, x0, y1, x1 = boite(sticks)
    pair_bas = lambda v: v - v % 2
    pair_haut = lambda v: v + v % 2
    return pair_bas(y0), pair_bas(x0), pair_haut(y1), pair_haut(x1)


def allumettes_dessin(sticks):
    y0, x0, y1, x1 = boite_coins(sticks)
    lignes = []
    for y in range(y0, y1 + 1):
        ligne = ''
        for x in range(x0, x1 + 1):
            if y % 2 == 0 and x % 2 == 0:
                voisins = {(y, x - 1), (y, x + 1), (y - 1, x), (y + 1, x)}
                ligne += '+' if voisins & sticks else ' '
            elif (y, x) in sticks:
                ligne += '-' if y % 2 == 0 else '|'
            else:
                ligne += ' '
        lignes.append(ligne.rstrip())
    return lignes


def allumettes_reponse(sticks, marge=0):
    y0, x0, y1, x1 = boite_coins(sticks)
    m = 2 * marge
    return '/'.join(''.join('1' if (y, x) in sticks else '0' for x in range(x0 - m, x1 + 1 + m))
                    for y in range(y0 - m, y1 + 1 + m))


# --- Cubes : les hauteurs, vue de dessus, première rangée au fond ---------------------------


def cubes_dessin(hauteurs):
    return [' '.join(str(h) if h else '.' for h in rangee) for rangee in hauteurs]


def cubes_reponse(hauteurs, marge=0):
    largeur = len(hauteurs[0]) + 2 * marge
    rangs = ([[0] * largeur] * marge + [[0] * marge + list(r) + [0] * marge for r in hauteurs]
             + [[0] * largeur] * marge)
    return ' / '.join(' '.join(str(h) for h in r) for r in rangs)


# --- Variations et specs -----------------------------------------------------------------

DESSIN = {'jetons': jetons_dessin, 'allumettes': allumettes_dessin, 'cubes': cubes_dessin}
REPONSE = {'jetons': jetons_reponse, 'allumettes': allumettes_reponse, 'cubes': cubes_reponse}

INTRO = {
    'jetons': "Voici les trois premières étapes d'un motif de jetons.\n\n"
              "Construis l'étape $4$ : touche un carreau pour y poser un jeton.",
    'allumettes': "Voici les trois premières étapes d'un motif d'allumettes.\n\n"
                  "Construis l'étape $4$ : touche l'espace entre deux points pour y poser une "
                  "allumette.",
    'cubes': "Voici les trois premières étapes d'un motif de cubes.\n\n"
             "Construis l'étape $4$ : sur la vue de dessus, écris dans chaque case le nombre de "
             "cubes de sa pile.",
}


def motif(pieces, etapes, hint, steps, faux):
    """etapes : les 4 étapes (la 4e à construire) ; faux : (description, forme) fausses"""
    return {'pieces': pieces, 'etapes': etapes, 'hint': hint, 'steps': steps, 'faux': faux}


def bloc(m):
    lignes = ['```motif', 'pieces: ' + m['pieces']]
    for etape in m['etapes']:
        lignes.append('etape:')
        lignes += ['  ' + l for l in DESSIN[m['pieces']](etape)]
    lignes.append('```')
    return '\n'.join(lignes)


def variation(m):
    return {'statement': INTRO[m['pieces']] + '\n\n' + bloc(m), 'variables': [],
            'conditions': [], 'blanks': [], 'correction': {'steps': m['steps']},
            'hint': m['hint']}


def specs_de(motifs):
    out = []
    for vi, m in enumerate(motifs):
        rep = REPONSE[m['pieces']]
        e3, e4 = m['etapes'][2], m['etapes'][3]
        out.append(spec('Étape 4 juste', vi, 'correct', rep(e4)))
        out.append(spec('Étape 4 juste, posée au milieu de la grille', vi, 'correct', rep(e4, 1)))
        out.append(spec("Erreur : l'étape 3 refaite", vi, 'incorrect', rep(e3, 1)))
        for desc, forme in m['faux']:
            out.append(spec('Erreur : ' + desc, vi, 'incorrect', rep(forme)))
        out.append(spec('Rien posé : vide', vi, 'empty', ''))
    return out


# --- Formes ------------------------------------------------------------------------------


def rect(h, w):
    return {(y, x) for y in range(h) for x in range(w)}


def escalier(n):
    """Colonne x de hauteur x + 1, toutes posées sur la rangée du bas"""
    return {(y, x) for x in range(n) for y in range(n - 1 - x, n)}


def croix(n):
    """Un jeton au centre, quatre bras de n - 1 jetons"""
    b = n - 1
    return {(b, x) for x in range(2 * b + 1)} | {(y, b) for y in range(2 * b + 1)}


def croix_x(n):
    b = n - 1
    return ({(b + d, b + d) for d in range(-b, b + 1)}
            | {(b + d, b - d) for d in range(-b, b + 1)})


def equerre(n):
    """L : une colonne et une rangée de n + 1 jetons qui partagent le coin du bas"""
    return {(y, 0) for y in range(n + 1)} | {(n, x) for x in range(n + 1)}


def carre_creux(n):
    s = n + 2
    return {(y, x) for y in range(s) for x in range(s) if y in (0, s - 1) or x in (0, s - 1)}


def coin_cubes(n):
    return [[max(n - y - x, 0) for x in range(n)] for y in range(n)]


def tourne(points):
    """La même forme tournée (rangée ↔ colonne)"""
    return {(x, y) for y, x in points}


def miroir(points):
    """La même forme retournée de gauche à droite"""
    _, x0, _, x1 = boite(points)
    return {(y, x0 + x1 - x) for y, x in points}


def miroir_sticks(sticks):
    """Miroir d'allumettes : sur les coins, pour garder les parités"""
    _, x0, _, x1 = boite_coins(sticks)
    return {(y, x0 + x1 - x) for y, x in sticks}


def moins_un(points):
    """La forme sans sa dernière pièce (la plus en bas, à droite)"""
    return points - {max(points)}


def sans_coins(cases):
    y0, x0, y1, x1 = boite(cases)
    return cases - {(y0, x0), (y0, x1), (y1, x0), (y1, x1)}


def carres_au_bout(carres):
    """Les allumettes des carrés, le côté de droite du dernier carré oublié"""
    sticks = allumettes(carres)
    y, x = max(carres)
    return sticks - {(2 * y + 1, 2 * x + 2)}


BANDE = [{(0, x) for x in range(n)} for n in range(1, 6)]

# --- CM1-066, niveau 1 : le motif grandit dans un seul sens --------------------------------

CM1 = [
    motif('jetons', [rect(3, n) for n in range(1, 5)],
          "Regarde ce qui change de l'étape $2$ à l'étape $3$.",
          ["À chaque étape, on ajoute une colonne de $3$ jetons.",
           "L'étape $4$ a $4$ colonnes de $3$ jetons : $4 \\times 3 = 12$ jetons."],
          [('4 rangées de 4 (une rangée de trop)', rect(4, 4)),
           ('11 jetons, un oublié', moins_un(rect(3, 4))),
           ('posée tournée : 4 rangées de 3', tourne(rect(3, 4)))]),
    motif('jetons', [escalier(n) for n in range(1, 5)],
          "Compte les jetons de la colonne ajoutée à chaque étape.",
          ["À chaque étape, on ajoute à droite une colonne qui a un jeton de plus que la "
           "dernière.",
           "L'étape $4$ a des colonnes de $1$, $2$, $3$ et $4$ jetons : $10$ jetons."],
          [('une colonne de 3 ajoutée au lieu de 4', escalier(3) | {(0, 3), (1, 3), (2, 3)}),
           ('9 jetons, un oublié', moins_un(escalier(4))),
           ("l'escalier qui descend (retourné)", miroir(escalier(4)))]),
    motif('allumettes', [allumettes(BANDE[n - 1]) for n in range(1, 5)],
          "Pour accoler un carré au dernier, un de ses côtés est déjà posé.",
          ["À chaque étape, on accole un carré à droite avec $3$ allumettes : son côté de "
           "gauche est déjà là.",
           "L'étape $4$ a $4$ carrés accolés : $4 + 3 + 3 + 3 = 13$ allumettes."],
          [('12 allumettes, le dernier côté oublié', carres_au_bout(BANDE[3])),
           ("5 carrés (l'étape 5)", allumettes(BANDE[4])),
           ('4 carrés en carré (12 allumettes)', allumettes(rect(2, 2)))]),
    motif('cubes', [[list(range(1, n + 1))] for n in range(1, 5)],
          "Regarde la pile ajoutée à chaque étape.",
          ["À chaque étape, on ajoute à droite une pile qui a un cube de plus que la dernière.",
           "L'étape $4$ a des piles de $1$, $2$, $3$ et $4$ cubes : $10$ cubes."],
          [('une pile de 3 ajoutée au lieu de 4', [[1, 2, 3, 3]]),
           ('4 piles de 4', [[4, 4, 4, 4]]),
           ("l'escalier qui descend (retourné)", [[4, 3, 2, 1]])]),
]

# --- CM2-069, niveau 1 : le motif grandit dans plusieurs sens -------------------------------

CM2 = [
    motif('jetons', [croix(n) for n in range(1, 5)],
          "Regarde chacun des quatre bras de l'étape $2$ à l'étape $3$.",
          ["À chaque étape, chacun des $4$ bras s'allonge d'un jeton : on ajoute $4$ jetons.",
           "L'étape $4$ a un jeton au centre et $4$ bras de $3$ jetons : $1 + 4 \\times 3 = 13$ "
           "jetons."],
          [('un seul bras allongé', croix(3) | {(-1, 2)}),
           ('12 jetons, le centre oublié', croix(4) - {(3, 3)}),
           ("17 jetons (l'étape 5)", croix(5))]),
    motif('jetons', [equerre(n) for n in range(1, 5)],
          "Regarde les deux bras du L.",
          ["À chaque étape, chaque bras du L s'allonge d'un jeton : on ajoute $2$ jetons.",
           "L'étape $4$ a deux bras de $5$ jetons qui partagent le coin : $5 + 5 - 1 = 9$ "
           "jetons."],
          [('un seul bras allongé', equerre(3) | {(-1, 0)}),
           ('8 jetons, un oublié', moins_un(equerre(4))),
           ('le L retourné', miroir(equerre(4)))]),
    motif('jetons', [rect(n, n + 1) for n in range(1, 5)],
          "Compte les rangées et les colonnes à chaque étape.",
          ["À chaque étape, on ajoute une rangée ET une colonne.",
           "L'étape $4$ a $4$ rangées de $5$ jetons : $4 \\times 5 = 20$ jetons."],
          [('une colonne ajoutée seulement (3 rangées de 5)', rect(3, 5)),
           ('4 rangées de 4', rect(4, 4)),
           ('posée tournée : 5 rangées de 4', rect(5, 4))]),
    motif('allumettes', [allumettes(rect(2, n)) for n in range(1, 5)],
          "Regarde ce qu'on ajoute à droite, en haut et en bas.",
          ["À chaque étape, on accole à droite une colonne de $2$ carrés : $5$ allumettes de "
           "plus.",
           "L'étape $4$ a deux étages de $4$ carrés : $7 + 5 + 5 + 5 = 22$ allumettes."],
          [('un seul étage de 4 carrés', allumettes(rect(1, 4))),
           ('les allumettes du milieu oubliées', contour(rect(2, 4))),
           ('posée debout : 4 étages de 2', allumettes(rect(4, 2)))]),
    motif('cubes', [[[n] * n] for n in range(1, 5)],
          "Regarde la largeur ET la hauteur du mur.",
          ["À chaque étape, le mur a une pile de plus, et chaque pile un cube de plus.",
           "L'étape $4$ a $4$ piles de $4$ cubes : $4 \\times 4 = 16$ cubes."],
          [('plus large, pas plus haut (4 piles de 3)', [[3, 3, 3, 3]]),
           ('plus haut, pas plus large (3 piles de 4)', [[4, 4, 4]]),
           ('15 cubes, un oublié', [[4, 4, 4, 3]])]),
]

# --- 6-143, niveau 2 : repérer la structure -----------------------------------------------

SIXIEME = [
    motif('jetons', [carre_creux(n) for n in range(1, 5)],
          "Compte les jetons d'un côté du carré à chaque étape.",
          ["À chaque étape, le côté du carré a un jeton de plus.",
           "L'étape $4$ est le bord d'un carré de $6$ jetons de côté : $4 \\times 6 - 4 = 20$ "
           "jetons (les $4$ coins sont comptés deux fois)."],
          [('le carré rempli (36 jetons)', rect(6, 6)),
           ('les 4 coins oubliés', sans_coins(carre_creux(4))),
           ('19 jetons, un oublié', moins_un(carre_creux(4)))]),
    motif('jetons', [croix_x(n) for n in range(1, 5)],
          "Regarde les quatre branches qui partent du centre, en biais.",
          ["À chaque étape, chacune des $4$ branches en biais s'allonge d'un jeton : on ajoute "
           "$4$ jetons.",
           "L'étape $4$ a un jeton au centre et $4$ branches de $3$ jetons : $13$ jetons."],
          [('une croix droite (+) au lieu de la croix en biais', croix(4)),
           ('12 jetons, le centre oublié', croix_x(4) - {(3, 3)}),
           ("17 jetons (l'étape 5)", croix_x(5))]),
    motif('allumettes', [allumettes(escalier(n)) for n in range(1, 5)],
          "Regarde la colonne de carrés ajoutée à droite à chaque étape.",
          ["À chaque étape, on accole à droite une colonne qui a un carré de plus que la "
           "dernière.",
           "L'étape $4$ a des colonnes de $1$, $2$, $3$ et $4$ carrés : $10$ carrés, et $28$ "
           "allumettes."],
          [('le contour seulement, sans les allumettes du dedans', contour(escalier(4))),
           ("l'escalier qui descend (retourné)", miroir_sticks(allumettes(escalier(4)))),
           ('27 allumettes, la dernière oubliée', carres_au_bout(escalier(4)))]),
    motif('cubes', [coin_cubes(n) for n in range(1, 5)],
          "Regarde la pile du coin, puis les piles qui l'entourent.",
          ["À chaque étape, toutes les piles grandissent d'un cube et une nouvelle diagonale de "
           "piles de $1$ cube apparaît.",
           "L'étape $4$ : piles de $4$ ; $3$, $3$ ; $2$, $2$, $2$ ; $1$, $1$, $1$, $1$ : $4 + 6 "
           "+ 6 + 4 = 20$ cubes."],
          [('la première rangée seulement', [[4, 3, 2, 1]]),
           ('le coin retourné', [list(reversed(r)) for r in coin_cubes(4)]),
           ('19 cubes, la pile du coin à 3', [[3] + coin_cubes(4)[0][1:]] + coin_cubes(4)[1:])]),
]

ecrire('cm1-motif-construire-l-etape-suivante', modele(
    "Motif évolutif : construire l'étape suivante",
    "Trois étapes d'un motif qui grandit dans un seul sens (jetons, allumettes, cubes) : "
    "construire l'étape 4",
    ['CM1'], 1, CM1, 'CM1-066'))
ecrire('cm2-motif-construire-l-etape-suivante', modele(
    "Motif qui grandit dans plusieurs sens : construire l'étape suivante",
    "Trois étapes d'un motif qui grandit dans plusieurs sens (jetons, allumettes, cubes) : "
    "construire l'étape 4",
    ['CM2'], 1, CM2, 'CM2-069'))
ecrire('6-motif-construire-l-etape-suivante', modele(
    "Motif évolutif : construire l'étape suivante",
    "Trois étapes d'un motif évolutif dont il faut repérer la structure (carré creux, croix en "
    "biais, escalier d'allumettes, coin de cubes) : construire l'étape 4",
    ['6'], 2, SIXIEME, '6-143'))

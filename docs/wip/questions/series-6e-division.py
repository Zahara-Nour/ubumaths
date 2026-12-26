"""Écrit les 13 modèles neufs du chantier series-6e-division (6e, « Faire des parts égales : la division »)
dans scripts/questions/6e-series-division/.

Phase 0 validée par David le 2026-12-13 : docs/wip/series-6e-division-progress.md, section
« Lot des modèles : phase 0 », groupes A à F.

Formes (comme les lots series-6e-decimaux et series-6e-operations) :
- Cours : cartes à retourner (C1, C3 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C2, C4 : `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans calcul (case choix mélangée, la bonne proposition écrite
  en premier, index 0), ou étapes à ranger (M6 : `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune case à saisie : pas d'erreur
prévue à écrire (cases choix et ranger), les pièges sont les propositions fausses.

Rangement : chaque modèle sous le nœud de son point (relevé en prod le 2026-12-13).
Décimaux écrits avec un point dans `$…$` (rendus avec la virgule), espaces fines `\\,` dès 4 chiffres.

Usage : python3 docs/wip/questions/series-6e-division.py scripts/questions/6e-series-division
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


N_EUC = 'Nombres et calculs > Entiers : division > division euclidienne'
N_DIV = 'Nombres et calculs > Décimaux : calculs > division'

PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('3.47') → \\textcolor{…}{3.47}."""
    return PRIM + '{' + x + '}'


# Ordre affiché des étapes à ranger (ranger-attendus.ts, specs à variables fixées).
ORDRE_M6 = ['3', '0', '1', '2']

# Tirage d'une division euclidienne : N = (d × q) + r
VAR_EUC = [('d', '5..9'), ('q', '12..30'), ('r', '1..{{eval:d-1}}'), ('N', 'eval:d*q+r')]


# =============================================================================================
# A. Division euclidienne · Cours
# =============================================================================================

# C1 — carte, 6-123
VERSO_C1 = [
    r'Effectuer la **division euclidienne** de $47$ par $5$, c\'est trouver le quotient $9$ et le'
    r' reste $2$ tels que $47=(5\times' + P('9') + ')+' + P('2') + '$.',
    r'$47$ est le **dividende**, $5$ le **diviseur**, $9$ le **quotient** et $2$ le **reste**.',
    r'Le reste est **toujours plus petit que le diviseur** : $2<5$. S\'il était plus grand, on'
    r' pourrait encore enlever $5$.',
    r'Si le reste est $0$, le diviseur **divise** le dividende : $45=5\times9$.']
ajouter('C1-cours-carte-division-euclidienne', modele(
    'Cours : la division euclidienne et ses quatre nombres', N_EUC, '6-123', 1,
    [carte_v('Que veut dire « effectuer la division euclidienne de $47$ par $5$ » ? Comment'
             ' s\'appellent les nombres de l\'égalité obtenue ?', VERSO_C1,
             'Combien de fois $5$ tient-il dans $47$ ? Que reste-t-il ?'),
     carte_v('Dans une division euclidienne, que sait-on toujours du reste ?', VERSO_C1,
             'Compare le reste au diviseur.')],
    [], 'Carte de cours : dividende, diviseur, quotient, reste ; égalité N = (d × q) + r ; reste plus'
    ' petit que le diviseur ; reste nul', cours=True, carte=True))

# C2 — vrai ou faux, 6-123
H_C2 = 'Dans $N=(d\\times q)+r$, le reste $r$ est le nombre ajouté, plus petit que le diviseur $d$.'
ajouter('C2-cours-vrai-faux-division-euclidienne', modele(
    'Cours : vrai ou faux sur la division euclidienne', N_EUC, '6-123', 1,
    [vrai_faux('L\'égalité ${{N}}=({{d}}\\times{{q}})+{{r}}$ est celle de la division euclidienne de'
               ' ${{N}}$ par ${{d}}$. Son reste est ${{q}}$.', False,
               [r'Le reste est le nombre **ajouté** : $' + P('{{r}}') + r'$, plus petit que le diviseur'
                r' ${{d}}$.',
                r'${{q}}$ est le **quotient**.'], H_C2, VAR_EUC),
     vrai_faux('${{N}}=({{d}}\\times{{eval:q-1}})+{{eval:r+d}}$ est l\'égalité de la division'
               ' euclidienne de ${{N}}$ par ${{d}}$.', False,
               [r'L\'égalité est juste, mais le reste ${{eval:r+d}}$ est plus grand que le diviseur'
                r' ${{d}}$ : on peut encore enlever ${{d}}$ une fois.',
                r'La division euclidienne de ${{N}}$ par ${{d}}$ donne ${{N}}=({{d}}\times' + P('{{q}}')
                + ')+' + P('{{r}}') + '$.'], H_C2, VAR_EUC),
     vrai_faux('Si le reste de la division euclidienne de ${{N}}$ par ${{d}}$ est $0$, alors ${{d}}$'
               ' est un diviseur de ${{N}}$.', True,
               [r'Le reste est nul : ${{N}}=({{d}}\times{{q}})+0={{d}}\times{{q}}$.',
                r'${{N}}$ est dans la table de ${{d}}$ : ${{d}}$ $' + P('\\text{divise}') + r'$ ${{N}}$.'],
               H_C2, [('d', '3..9'), ('q', '11..30'), ('N', 'eval:d*q')])],
    specs_vf(0, False, {'d': 5, 'q': 19, 'r': 2}) + specs_vf(1, False, {'d': 7, 'q': 22, 'r': 4})
    + specs_vf(2, True, {'d': 6, 'q': 14}),
    'Vrai ou faux : le reste n\'est pas le quotient, un reste plus grand que le diviseur, reste nul et'
    ' diviseur (nombres tirés)', cours=True, delay=30))


# =============================================================================================
# B. Division euclidienne · Méthodes
# =============================================================================================

# M1 — choix, 6-123
ajouter('M1-methode-chiffres-du-quotient', modele(
    'Méthode : prévoir le nombre de chiffres du quotient avant de poser', N_EUC, '6-123', 2,
    [choix('Avant de poser la division euclidienne de ${{N}}$ par ${{d}}$ : combien de chiffres aura'
           ' le quotient ?',
           '$3$ chiffres, car ${{d}}\\times100\\leq{{N}}<{{d}}\\times1\\,000$',
           ['$4$ chiffres, autant que ${{N}}$', '$1$ chiffre, autant que ${{d}}$',
            'On ne peut pas le savoir avant d\'avoir posé la division'],
           [r'On encadre ${{N}}$ entre deux produits de ${{d}}$ : ${{d}}\times100={{eval:100*d}}$ et'
            r' ${{d}}\times1\,000={{eval:1000*d}}$.',
            r'${{eval:100*d}}\leq{{N}}<{{eval:1000*d}}$ : le quotient est entre $100$ et $1\,000$, il a'
            r' $' + P('3') + r'$ chiffres. En effet, ${{N}}=({{d}}\times{{q}})+{{r}}$.'],
           'Calcule ${{d}}\\times100$ et ${{d}}\\times1\\,000$.',
           [('d', '3..9'), ('q', '112..999'), ('r', '0..{{eval:d-1}}'), ('N', 'eval:d*q+r')],
           ['N>=1000', 'N<=9999'])],
    specs_choix(0, '3 chiffres', ['autant que le dividende', 'autant que le diviseur',
                                  'impossible à savoir'], {'d': 7, 'q': 219, 'r': 5}),
    'Choix : encadrer le dividende entre d × 100 et d × 1 000 pour prévoir les 3 chiffres du quotient'
    ' (nombres tirés ; pièges : autant que le dividende, que le diviseur, impossible à savoir)',
    delay=45))

# M2 — choix, 6-123
ajouter('M2-methode-verifier-division-euclidienne', modele(
    'Méthode : vérifier le résultat d\'une division euclidienne', N_EUC, '6-123', 1,
    [choix('On trouve ${{N}}=({{d}}\\times{{q}})+{{r}}$. Comment vérifier que c\'est bien la division'
           ' euclidienne de ${{N}}$ par ${{d}}$ ?',
           'Calculer $({{d}}\\times{{q}})+{{r}}$, et vérifier que le reste ${{r}}$ est plus petit que'
           ' ${{d}}$',
           ['Calculer ${{d}}\\times{{q}}$ seulement',
            'Vérifier que ${{q}}+{{r}}={{eval:q+r}}$',
            'Vérifier que le reste ${{r}}$ est plus petit que le quotient ${{q}}$'],
           [r'Il faut **deux** vérifications : l\'égalité est juste, et le reste est plus petit que le'
            r' diviseur.',
            r'$({{d}}\times{{q}})+{{r}}={{eval:d*q}}+{{r}}={{N}}$ et ${{r}}<{{d}}$ : c\'est'
            r' $' + P('\\text{bien la division euclidienne}') + '$.'],
           'Que dit l\'égalité de la division euclidienne ? Que sait-on du reste ?', VAR_EUC)],
    specs_choix(0, 'égalité et reste < diviseur', ['produit seul', 'q + r', 'reste < quotient'],
                {'d': 7, 'q': 22, 'r': 4}),
    'Choix : vérifier l\'égalité et la condition reste < diviseur (nombres tirés ; pièges : produit'
    ' seul, quotient + reste, reste comparé au quotient)', delay=45))


# =============================================================================================
# C. Problèmes de division euclidienne · Méthodes
# =============================================================================================

# M3 — choix, 6-124 : les quatre propositions sont les mêmes, la bonne change.
VAR_M3 = [('sd', '0..1'), ('d', '{{if:sd==0|6|12}}'), ('q', '8..20'), ('r', '2..{{eval:d-1}}'),
          ('N', 'eval:d*q+r')]
C_M3 = ['r!=q', 'r!=q+1']
R_Q = '${{q}}$, le quotient'
R_Q1 = '${{eval:q+1}}$, le quotient plus $1$'
R_R = '${{r}}$, le reste'
R_DEC = '${{q}}.{{r}}$'
ENONCE_M3 = ('On range ${{N}}$ œufs dans des boîtes de ${{d}}$ : ${{N}}=({{d}}\\times{{q}})+{{r}}$. ')
H_M3 = 'Imagine les boîtes : combien sont pleines ? Que deviennent les œufs qui restent ?'
ajouter('M3-methode-quotient-ou-reste', modele(
    'Méthode : répondre par le quotient, le quotient plus 1 ou le reste', N_EUC, '6-124', 1,
    [choix(ENONCE_M3 + 'Combien de boîtes pleines obtient-on ?', R_Q, [R_Q1, R_R, R_DEC],
           [r'Chaque boîte pleine contient ${{d}}$ œufs : le nombre de boîtes pleines est le'
            r' **quotient**, $' + P('{{q}}') + '$.',
            r'Les ${{r}}$ œufs qui restent ne remplissent pas une boîte.'], H_M3, VAR_M3, C_M3),
     choix(ENONCE_M3 + 'Combien de boîtes faut-il pour ranger tous les œufs ?', R_Q1, [R_Q, R_R, R_DEC],
           [r'${{q}}$ boîtes pleines ne suffisent pas : il reste ${{r}}$ œufs.',
            r'Il faut une boîte de plus : $' + P('{{eval:q+1}}') + '$ boîtes.'], H_M3, VAR_M3, C_M3),
     choix(ENONCE_M3 + 'Combien d\'œufs restent hors des boîtes pleines ?', R_R, [R_Q, R_Q1, R_DEC],
           [r'Les œufs qui restent, ce sont le **reste** : $' + P('{{r}}') + '$.',
            r'${{q}}$ est le nombre de boîtes pleines, pas un nombre d\'œufs.'], H_M3, VAR_M3, C_M3)],
    specs_choix(0, 'quotient', ['q + 1', 'reste', 'q,r'], {'sd': 1, 'q': 13, 'r': 2})
    + specs_choix(1, 'q + 1', ['quotient', 'reste', 'q,r'], {'sd': 1, 'q': 13, 'r': 2})
    + specs_choix(2, 'reste', ['quotient', 'q + 1', 'q,r'], {'sd': 1, 'q': 13, 'r': 2}),
    'Choix de la réponse : boîtes pleines (quotient), boîtes pour tout ranger (quotient + 1), œufs qui'
    ' restent (reste), d\'après l\'égalité donnée (nombres tirés)', delay=45))

# M4 — choix, 6-124
AUTRES_M4 = ['La division euclidienne de ${{d}}$ par ${{N}}$', 'La multiplication ${{N}}\\times{{d}}$',
             'La soustraction ${{N}}-{{d}}$']
BONNE_M4 = 'La division euclidienne de ${{N}}$ par ${{d}}$'
ajouter('M4-methode-quelle-division', modele(
    'Méthode : reconnaître une division euclidienne dans un problème', N_EUC, '6-124', 1,
    [choix('${{N}}$ élèves forment des équipes de ${{d}}$. Pour savoir combien d\'équipes complètes'
           ' on obtient, quelle opération faut-il faire ?', BONNE_M4, AUTRES_M4,
           [r'On cherche **combien de fois** ${{d}}$ tient dans ${{N}}$ : c\'est le quotient de la'
            r' $' + P('\\text{division euclidienne de } {{N}} \\text{ par } {{d}}') + '$.',
            r'${{N}}=({{d}}\times{{q}})+{{r}}$ : ${{q}}$ équipes complètes, et ${{r}}$ élèves'
            r' restent.'],
           'On cherche un nombre de parts : combien de fois ${{d}}$ tient-il dans ${{N}}$ ?', VAR_EUC),
     choix('On distribue ${{N}}$ cartes à ${{d}}$ joueurs, autant à chacun et le plus possible. Pour'
           ' savoir combien de cartes reçoit chaque joueur, quelle opération faut-il faire ?', BONNE_M4,
           AUTRES_M4,
           [r'On partage ${{N}}$ en ${{d}}$ parts égales : la part de chacun est le quotient de la'
            r' $' + P('\\text{division euclidienne de } {{N}} \\text{ par } {{d}}') + '$.',
            r'${{N}}=({{d}}\times{{q}})+{{r}}$ : chacun reçoit ${{q}}$ cartes, et il en reste ${{r}}$.'],
           'On cherche la valeur d\'une part : on partage ${{N}}$ en ${{d}}$ parts égales.', VAR_EUC)],
    specs_choix(0, 'N par d', ['d par N', 'produit', 'différence'], {'d': 7, 'q': 22, 'r': 4})
    + specs_choix(1, 'N par d', ['d par N', 'produit', 'différence'], {'d': 7, 'q': 22, 'r': 4}),
    'Choix de l\'opération : nombre de parts (équipes) et valeur d\'une part (cartes distribuées), deux'
    ' sens de la division euclidienne (nombres tirés ; pièges : d par N, produit, différence)',
    delay=45))


# =============================================================================================
# D. Diviser un décimal par un entier · Cours
# =============================================================================================

# C3 — carte, 6-121
VERSO_C3 = [
    r'On divise **comme pour les entiers** : $9\div4=2$, reste $1$.',
    r'Quand on abaisse le chiffre des dixièmes, on **place la virgule au quotient** : $16$ dixièmes'
    r' $\div\,4=4$ dixièmes, donc $9.6\div4=' + P('2.4') + '$.',
    r'Si le reste n\'est pas nul, on **écrit des zéros** après la virgule ($7=7.0=7.00$) et on'
    r' continue : $7\div4=' + P('1.75') + '$.',
    r'On **vérifie** par une multiplication : $4\times2.4=9.6$. Certains quotients ne s\'arrêtent'
    r' jamais ($10\div3=3.333\ldots$) : on en donne une valeur arrondie.']
ajouter('C3-cours-carte-diviser-decimal-par-entier', modele(
    'Cours : diviser un nombre décimal par un nombre entier', N_DIV, '6-121', 1,
    [carte_v('Comment divise-t-on un nombre décimal par un nombre entier, par exemple $9.6\\div4$ ?',
             VERSO_C3, 'Commence comme pour une division d\'entiers.'),
     carte_v('La division de $7$ par $4$ laisse un reste. Comment continuer ?', VERSO_C3,
             'Un zéro après la virgule ne change pas un nombre.')],
    [], 'Carte de cours : virgule placée au quotient, zéros ajoutés pour continuer, vérification par'
    ' une multiplication, quotients qui ne s\'arrêtent pas', cours=True, carte=True))

# C4 — vrai ou faux, 6-121
H_C4 = 'Le reste est un nombre d\'unités : on peut le changer en dixièmes et continuer.'
ajouter('C4-cours-vrai-faux-division-decimale', modele(
    'Cours : vrai ou faux sur la division décimale', N_DIV, '6-121', 1,
    [vrai_faux('${{n}}\\div4={{q}}.{{r}}$, car ${{n}}=(4\\times{{q}})+{{r}}$.', False,
               [r'Le reste ${{r}}$ n\'est pas la partie décimale : ${{r}}$ unités font ${{eval:10*r}}$'
                r' dixièmes, qu\'on divise encore par $4$.',
                r'${{n}}\div4=' + P('{{eval:n/4;d}}') + r'$ ; on vérifie : $4\times{{eval:n/4;d}}={{n}}$.'],
               H_C4, [('q', '2..12'), ('r', '1..3'), ('n', 'eval:4*q+r')]),
     vrai_faux('Pour continuer la division de $7$ par $4$ après la virgule, on peut écrire $7$ sous la'
               ' forme $7.00$.', True,
               [r'$7$, c\'est $7$ unités, $0$ dixième et $0$ centième : $7=7.00$.',
                r'On continue avec $30$ dixièmes, puis $20$ centièmes : $7\div4=' + P('1.75') + '$.'],
               H_C4),
     vrai_faux('En continuant assez loin la division de $10$ par $3$, on finit par trouver un reste'
               ' nul.', False,
               [r'À chaque étape, il reste $1$ : $10\div3=3.333\ldots$, les $3$ ne s\'arrêtent jamais.',
                r'On donne une $' + P('\\text{valeur arrondie}') + r'$ : $10\div3\approx3.33$ au centième.'],
               'Calcule les premiers chiffres du quotient : que reste-t-il à chaque fois ?')],
    specs_vf(0, False, {'q': 2, 'r': 1}) + specs_vf(1, True) + specs_vf(2, False),
    'Vrai ou faux : le reste n\'est pas la partie décimale, zéros pour continuer, un quotient qui ne'
    ' s\'arrête pas (nombres tirés)', cours=True, delay=30))


# =============================================================================================
# E. Diviser un décimal par un entier · Méthodes
# =============================================================================================

# M5 — choix, 6-121
ajouter('M5-methode-continuer-apres-la-virgule', modele(
    'Méthode : continuer une division après la virgule', N_DIV, '6-121', 1,
    [choix('Pour calculer ${{n}}\\div{{d}}$, on trouve d\'abord ${{n}}=({{d}}\\times{{q}})+{{r}}$ : quotient'
           ' ${{q}}$, reste ${{r}}$. Que faire pour continuer ?',
           'Écrire ${{n}}$ avec un zéro après la virgule, placer la virgule au quotient et diviser'
           ' ${{eval:10*r}}$ dixièmes par ${{d}}$',
           ['Écrire le quotient ${{q}}.{{r}}$', 'S\'arrêter : le quotient est ${{q}}$',
            'Ajouter le reste au quotient : ${{eval:q+r}}$'],
           [r'Le reste ${{r}}$ unités, c\'est ${{eval:10*r}}$ dixièmes : on place la virgule au'
            r' quotient et on continue la division.',
            r'${{n}}\div{{d}}=' + P('{{eval:n/d;d}}') + '$.'],
           'Le reste est un nombre d\'unités : combien de dixièmes cela fait-il ?',
           [('sd', '0..3'), ('d', '{{if:sd==0|2|{{if:sd==1|4|{{if:sd==2|5|8}}}}}}'), ('q', '1..9'),
            ('r', '1..{{eval:d-1}}'), ('n', 'eval:d*q+r')])],
    specs_choix(0, 'continuer en dixièmes', ['q,r', 'quotient entier', 'q + r'],
                {'sd': 1, 'q': 1, 'r': 3}),
    'Choix : le reste se change en dixièmes, on place la virgule et on continue (diviseurs 2, 4, 5, 8 ;'
    ' pièges : reste après la virgule, s\'arrêter, ajouter le reste)', delay=45))

# M6 — étapes à ranger, 6-121
ajouter('M6-methode-etapes-division-decimale', modele(
    'Méthode : les étapes de la division d\'un décimal par un entier', N_DIV, '6-121', 2,
    [ranger('Pour calculer $9.6\\div4$, range les étapes dans l\'ordre.',
            ['Diviser $9$ unités par $4$ : $2$, il reste $1$ unité.',
             'Abaisser le $6$ des dixièmes et placer la virgule au quotient : $16$ dixièmes.',
             'Diviser $16$ dixièmes par $4$ : $4$ dixièmes. Le quotient est $2.4$.',
             'Vérifier : $4\\times2.4=9.6$.'],
            [r'On divise d\'abord les unités : $9\div4=2$, reste $1$.',
             r'Le reste $1$ unité et les $6$ dixièmes font $16$ dixièmes : on place la virgule au'
             r' quotient, puis $16\div4=4$ dixièmes.',
             r'$9.6\div4=' + P('2.4') + r'$, et on vérifie par une multiplication : $4\times2.4=9.6$.'],
            'Commence par les unités ; la vérification vient à la fin.')],
    specs_ranger(0, ORDRE_M6),
    'Étapes à ranger : calculer 9,6 ÷ 4 (unités, virgule au quotient en abaissant les dixièmes,'
    ' dixièmes, vérification)', delay=60))

# M7 — choix, 6-121
ajouter('M7-methode-verifier-un-quotient', modele(
    'Méthode : vérifier un quotient par une multiplication', N_DIV, '6-121', 1,
    [choix('On trouve ${{x}}\\div{{d}}={{y}}$. Quel calcul permet de vérifier ce résultat ?',
           '${{d}}\\times{{y}}$', ['${{x}}\\times{{d}}$', '${{y}}\\div{{d}}$', '${{x}}-{{y}}$'],
           [r'Diviser par ${{d}}$ et multiplier par ${{d}}$ se compensent : si ${{x}}\div{{d}}={{y}}$,'
            r' alors ${{d}}\times{{y}}={{x}}$.',
            r'On calcule $' + P('{{d}}\\times{{y}}') + r'$ : on retrouve ${{x}}$, le quotient est juste.'],
           'Quelle opération défait une division par ${{d}}$ ?',
           [('d', '3..9'), ('Y', '11..99'), ('y', 'eval:Y/10;d'), ('x', 'eval:d*Y/10;d')],
           ['mod(Y,10)!=0', 'mod(d*Y,10)!=0'])],
    specs_choix(0, 'd × y', ['x × d', 'y ÷ d', 'x − y'], {'d': 6, 'Y': 26}),
    'Choix : vérifier x ÷ d = y par d × y (nombres tirés ; pièges : x × d, y ÷ d, x − y)', delay=45))


# =============================================================================================
# F. Problèmes de division décimale · Méthodes
# =============================================================================================

# M8 — choix, 6-122
EUC_M8 = 'La division euclidienne de ${{S}}$ par ${{n}}$ : on garde un reste'
DEC_M8 = 'La division décimale de ${{S}}$ par ${{n}}$ : on continue après la virgule'
VAR_M8 = [('sn', '0..2'), ('n', '{{if:sn==0|2|{{if:sn==1|4|5}}}}'), ('S', '11..49')]
C_M8 = ['mod(S,n)!=0']
H_M8 = 'Le reste a-t-il un sens dans cette situation, ou peut-on encore partager ce qui reste ?'
ajouter('M8-methode-euclidienne-ou-decimale', modele(
    'Méthode : choisir entre division euclidienne et division décimale', N_DIV, '6-122', 2,
    [choix('${{n}}$ amis se partagent ${{S}}~\\unit{€}$ en parts égales. Pour trouver la part de chacun,'
           ' quelle division faut-il faire ?', DEC_M8, [EUC_M8],
           [r'Des euros se partagent en centimes : on peut **continuer après la virgule**.',
            r'${{S}}\div{{n}}=' + P('{{eval:S/n;d}}') + r'$ : chacun reçoit ${{eval:S/n;d}}~\unit{€}$.'],
           H_M8, VAR_M8, C_M8),
     choix('${{S}}$ élèves forment des équipes de ${{n}}$. Pour savoir combien d\'équipes complètes on'
           ' obtient, quelle division faut-il faire ?', EUC_M8, [DEC_M8],
           [r'On ne coupe pas un élève : on cherche un nombre entier d\'équipes, et un **reste**.',
            r'${{S}}=({{n}}\times' + P('{{eval:floor(S/n)}}') + r')+{{eval:mod(S,n)}}$ :'
            r' ${{eval:floor(S/n)}}$ équipes complètes.'], H_M8, VAR_M8, C_M8),
     choix('On coupe un ruban de ${{S}}~\\unit{m}$ en ${{n}}$ morceaux de même longueur. Pour trouver la'
           ' longueur d\'un morceau, quelle division faut-il faire ?', DEC_M8, [EUC_M8],
           [r'Une longueur se partage en dixièmes, en centièmes de mètre : on **continue après la'
            r' virgule**.',
            r'${{S}}\div{{n}}=' + P('{{eval:S/n;d}}') + r'$ : chaque morceau mesure'
            r' ${{eval:S/n;d}}~\unit{m}$.'], H_M8, VAR_M8, C_M8)],
    specs_choix(0, 'décimale', ['euclidienne'], {'sn': 1, 'S': 26})
    + specs_choix(1, 'euclidienne', ['décimale'], {'sn': 1, 'S': 26})
    + specs_choix(2, 'décimale', ['euclidienne'], {'sn': 1, 'S': 26}),
    'Choix : division décimale (partager des euros, un ruban) ou euclidienne (équipes complètes)'
    ' (nombres tirés)', delay=45))

# M9 — choix, 6-122
VAR_M9 = [('sn', '0..2'), ('n', '{{if:sn==0|3|{{if:sn==1|5|7}}}}'), ('k', '10..39'),
          ('p', 'eval:10*k+5'), ('T', 'eval:n*p')]
ajouter('M9-methode-diviser-ou-multiplier', modele(
    'Méthode : diviser ou multiplier dans un problème de prix', N_DIV, '6-122', 1,
    [choix('${{n}}$ cahiers identiques coûtent ${{eval:T/100;d}}~\\unit{€}$. Quel calcul donne le prix'
           ' d\'un cahier ?',
           '${{eval:T/100;d}}\\div{{n}}$',
           ['${{eval:T/100;d}}\\times{{n}}$', '${{n}}\\div{{eval:T/100;d}}$',
            '${{eval:T/100;d}}-{{n}}$'],
           [r'On partage le prix total en ${{n}}$ parts égales : $' + P('{{eval:T/100;d}}\\div{{n}}')
            + r'={{eval:p/100;d}}$.',
            r'Un cahier coûte ${{eval:p/100;d}}~\unit{€}$ ; on vérifie : ${{n}}\times{{eval:p/100;d}}'
            r'={{eval:T/100;d}}$.'],
           'Le prix d\'un cahier est-il plus grand ou plus petit que le prix total ?', VAR_M9),
     choix('Un cahier coûte ${{eval:p/100;d}}~\\unit{€}$. Quel calcul donne le prix de ${{n}}$ cahiers'
           ' identiques ?',
           '${{eval:p/100;d}}\\times{{n}}$',
           ['${{eval:p/100;d}}\\div{{n}}$', '${{n}}\\div{{eval:p/100;d}}$',
            '${{eval:p/100;d}}+{{n}}$'],
           [r'${{n}}$ cahiers coûtent ${{n}}$ fois le prix d\'un cahier : $'
            + P('{{eval:p/100;d}}\\times{{n}}') + r'={{eval:T/100;d}}$.',
            r'Le résultat est plus grand que le prix d\'un cahier : ici, on ne divise pas.'],
           'Le prix de plusieurs cahiers est-il plus grand ou plus petit que le prix d\'un seul ?',
           VAR_M9)],
    specs_choix(0, 'total ÷ n', ['total × n', 'n ÷ total', 'total − n'], {'sn': 0, 'k': 33})
    + specs_choix(1, 'prix × n', ['prix ÷ n', 'n ÷ prix', 'prix + n'], {'sn': 0, 'k': 33}),
    'Choix de l\'opération : prix d\'un objet (division) ou de plusieurs (multiplication), prix tirés'
    ' (pièges : l\'autre opération, quotient inversé, différence ou somme)', delay=45))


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

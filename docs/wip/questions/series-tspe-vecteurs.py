"""Écrit les 19 modèles neufs du chantier series-tspe-vecteurs (Terminale spécialité,
« Se repérer et se déplacer dans l'espace : les vecteurs ») dans scripts/questions/tspe-series-vecteurs/.

Phase 0 validée par David le 2026-12-13 : docs/wip/series-tspe-vecteurs-progress.md, section
« Lot des modèles : phase 0 », groupes A à H.

Formes (comme le lot series-tspe-limites) :
- Cours (A1, A2, B1, B2, C1, C2, E1, E2, F1, F2, G1, G2) : marqueur « question de cours »
  (`options.courseQuestion`) ; case choix mélangée, la bonne proposition écrite en premier (index 0) ;
  vrai/faux en `melanger: non` (Vrai = 0, Faux = 1). Les cartes sont des modèles à part (`courseCard`).
- Applications (B3, C3) : choix sur la figure (bloc ```solide, cube ABCDEFGH).
- Méthodes (D1, D2, G3) : choix simple de la démarche, jamais de calcul ; étapes à ranger
  (`signe: aucun`, ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Problèmes (H1, H2) : cases (coefficient, coordonnées ; erreurs prévues) puis un choix (la conclusion).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement : chaque modèle sous le nœud de sa série ; son point est sur ce nœud (relevé en prod le
2026-12-13).

Cube ABCDEFGH du bloc solide : ABCD en bas (A devant à gauche, B devant à droite, C au fond à droite,
D au fond à gauche), EFGH au-dessus (E sur A). Dans la base (AB, AD, AE) : A(0;0;0) B(1;0;0)
C(1;1;0) D(0;1;0) E(0;0;1) F(1;0;1) G(1;1;1) H(0;1;1).

Usage : python3 docs/wip/questions/series-tspe-vecteurs.py scripts/questions/tspe-series-vecteurs
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-tspe-limites)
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


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_SPE'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, figure=''):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': figure + enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, decimal=False):
    c = {'expectedAnswer': attendue}
    if decimal:
        c['acceptDecimal'] = True
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, blanks, steps, hint):
    return {'statement': enonce, 'variables': [], 'conditions': [], 'blanks': blanks,
            'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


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


N_ESP = 'Géométrie > Espace'
N_VEC = N_ESP + ' > vecteurs de l\'espace'
N_COL = N_ESP + ' > colinéarité et alignement'
N_COP = N_ESP + ' > coplanarité et décomposition'
N_COO = N_ESP + ' > coordonnées'
N_POS = N_ESP + ' > positions relatives et intersections'

PRIM = r'\textcolor{{{color:primary.0}}}'


def V(xy):
    """Vecteur nommé par deux points : V('AB') → \\overrightarrow{AB}."""
    return r'\overrightarrow{' + xy + '}'


def VV(xy):
    return '$' + V(xy) + '$'


CUBE = '$ABCDEFGH$ est un cube (face $ABCD$ en bas, $E$ au-dessus de $A$).\n\n'


def cube(*lignes):
    return ('```solide\nforme: cube 4\nsommets: A B C D E F G H\n' + ''.join(l + '\n' for l in lignes)
            + '```\n\n')


def coord(*xs):
    return r'\left(' + r'\,;\,'.join(xs) + r'\right)'


# =============================================================================================
# A. Combinaisons linéaires · Cours (nœud « vecteurs de l'espace »)
# =============================================================================================

# A1 — carte, TSPE-326
VERSO_A1 = [
    r'Un **vecteur de l\'espace** se définit comme dans le plan : une direction, un sens, une norme.'
    r' $' + V('AB') + '=' + V('DC') + r'$ si et seulement si $ABCD$ est un parallélogramme'
    r' (éventuellement aplati).',
    r'La **translation de vecteur $\vec{u}$** associe à tout point $M$ le point $M\'$ tel que'
    r' $' + V("MM'") + r'=\vec{u}$. Enchaîner les translations de $\vec{u}$ et de $\vec{v}$ revient à'
    r' faire celle de $\vec{u}+\vec{v}$.',
    r'**Relation de Chasles** : $' + V('AB') + '+' + V('BC') + '=' + V('AC') + r'$, pour tous points'
    r' $A$, $B$, $C$ de l\'espace.',
    r'Une **combinaison linéaire** de $\vec{u}$, $\vec{v}$, $\vec{w}$ est un vecteur'
    r' $a\vec{u}+b\vec{v}+c\vec{w}$, où $a$, $b$, $c$ sont des réels.']
ajouter('A1-cours-carte-vecteurs-de-l-espace', modele(
    'Cours : vecteurs de l\'espace, translations et combinaisons linéaires', N_VEC, 'TSPE-326', 1,
    [carte_v('Qu\'est-ce que la translation de vecteur $\\vec{u}$ ? Qu\'est-ce qu\'une combinaison'
             ' linéaire de $\\vec{u}$, $\\vec{v}$, $\\vec{w}$ ?', VERSO_A1,
             'Les règles du calcul vectoriel du plan valent dans l\'espace.'),
     carte_v('Quand a-t-on $' + V('AB') + '=' + V('DC') + '$ ? Que dit la relation de Chasles ?',
             VERSO_A1, 'Pense au parallélogramme, comme dans le plan.')],
    [], 'Carte de cours : vecteurs de l\'espace, égalité et parallélogramme, translations, relation'
    ' de Chasles, combinaisons linéaires', cours=True, carte=True))

# A2 — choix, TSPE-327
H_A2 = 'Dans l\'espace, on calcule avec les vecteurs exactement comme dans le plan.'
ajouter('A2-cours-parallelogramme-translations-combinaisons', modele(
    'Cours : parallélogramme, translations et combinaisons linéaires dans l\'espace', N_VEC,
    'TSPE-327', 1,
    [choix('$ABCD$ est un parallélogramme de l\'espace (sommets dans cet ordre). Quelle égalité est'
           ' vraie ?', '$' + V('AB') + '=' + V('DC') + '$',
           ['$' + V('AB') + '=' + V('CD') + '$', '$' + V('AC') + '=' + V('BD') + '$',
            '$' + V('AB') + '=' + V('AD') + '$'],
           [r'Dans le parallélogramme $ABCD$, les côtés $[AB]$ et $[DC]$ sont parallèles, de même'
            r' longueur, et parcourus dans le même sens.',
            r'Donc $' + PRIM + '{' + V('AB') + '=' + V('DC') + r'}$. Attention : $' + V('CD')
            + r'$ est l\'opposé de $' + V('DC') + r'$.'], H_A2),
     choix(r'$M$ est l\'image de $A$ par la translation de vecteur $\vec{u}$, puis $N$ est l\'image'
           r' de $M$ par la translation de vecteur $\vec{v}$. $N$ est l\'image de $A$ par la'
           r' translation de vecteur :', r'$\vec{u}+\vec{v}$',
           [r'$\vec{u}-\vec{v}$', r'$\vec{v}-\vec{u}$', r'$2\vec{u}+\vec{v}$'],
           [r'$' + V('AM') + r'=\vec{u}$ et $' + V('MN') + r'=\vec{v}$.',
            r'Par la relation de Chasles, $' + V('AN') + '=' + V('AM') + '+' + V('MN') + '='
            + PRIM + r'{\vec{u}+\vec{v}}$.'], H_A2),
     choix(CUBE + cube() + 'Écris $' + V('AG') + '$ comme combinaison linéaire de $' + V('AB')
           + '$, $' + V('AD') + '$ et $' + V('AE') + '$.',
           '$' + V('AG') + '=' + V('AB') + '+' + V('AD') + '+' + V('AE') + '$',
           ['$' + V('AG') + '=' + V('AB') + '+' + V('AD') + '-' + V('AE') + '$',
            '$' + V('AG') + '=' + V('AB') + '+' + V('AE') + '$',
            '$' + V('AG') + '=2\\,' + V('AB') + '+' + V('AD') + '+' + V('AE') + '$'],
           [r'Relation de Chasles en suivant les arêtes : $' + V('AG') + '=' + V('AB') + '+'
            + V('BC') + '+' + V('CG') + '$.',
            r'Or $' + V('BC') + '=' + V('AD') + '$ et $' + V('CG') + '=' + V('AE') + r'$, donc $'
            + PRIM + '{' + V('AG') + '=' + V('AB') + '+' + V('AD') + '+' + V('AE') + '}$.'],
           'Va de $A$ à $G$ en suivant trois arêtes du cube.')],
    specs_choix(0, 'AB = DC', ['AB = CD', 'AC = BD', 'AB = AD'])
    + specs_choix(1, 'u + v', ['u − v', 'v − u', '2u + v'])
    + specs_choix(2, 'AB + AD + AE', ['− AE', 'sans AD', '2 AB']),
    'Choix : égalité de vecteurs dans un parallélogramme, composée de deux translations, grande'
    ' diagonale du cube comme combinaison linéaire des arêtes', cours=True, delay=45))


# =============================================================================================
# B. Droites et colinéarité (nœud « colinéarité et alignement »)
# =============================================================================================

# B1 — carte, TSPE-329
VERSO_B1 = [
    r'Un **vecteur directeur** de la droite $(AB)$ est $' + V('AB') + r'$, ou tout vecteur non nul'
    r' colinéaire à $' + V('AB') + r'$ : une droite a une infinité de vecteurs directeurs.',
    r'La droite passant par $A$ de vecteur directeur $\vec{u}$ est l\'ensemble des points $M$ tels'
    r' que $' + V('AM') + r'=t\,\vec{u}$, $t$ réel : **un point et un vecteur directeur** déterminent'
    r' une droite.',
    r'$\vec{u}$ et $\vec{v}$ sont **colinéaires** si l\'un est un multiple de l\'autre'
    r' ($\vec{v}=k\,\vec{u}$) ; le vecteur nul est colinéaire à tout vecteur.',
    r'$A$, $B$, $C$ sont **alignés** si et seulement si $' + V('AB') + '$ et $' + V('AC')
    + r'$ sont colinéaires. Deux droites sont **parallèles** si et seulement si leurs vecteurs'
    r' directeurs sont colinéaires.']
ajouter('B1-cours-carte-droites-et-colinearite', modele(
    'Cours : droites de l\'espace et vecteurs colinéaires', N_COL, 'TSPE-329', 1,
    [carte_v('Qu\'est-ce qu\'un vecteur directeur d\'une droite ? Quels éléments déterminent une'
             ' droite de l\'espace ?', VERSO_B1, 'Un point, et une direction.'),
     carte_v('Comment traduire avec des vecteurs que $A$, $B$, $C$ sont alignés ? que deux droites'
             ' sont parallèles ?', VERSO_B1, 'Pense aux vecteurs colinéaires.')],
    [], 'Carte de cours : vecteur directeur, droite définie par un point et un vecteur, vecteurs'
    ' colinéaires, alignement, droites parallèles', cours=True, carte=True))

# B2 — vrai ou faux, TSPE-550
H_B2 = 'Deux vecteurs sont colinéaires quand l\'un est un multiple de l\'autre.'
ajouter('B2-cours-vrai-faux-vecteurs-directeurs', modele(
    'Cours : vrai ou faux sur les vecteurs directeurs et la colinéarité', N_COL, 'TSPE-550', 1,
    [vrai_faux('Une droite de l\'espace a un seul vecteur directeur.', False,
               [r'Si $\vec{u}$ dirige une droite, $2\vec{u}$, $-\vec{u}$, $\dfrac{1}{3}\vec{u}$… la'
                r' dirigent aussi : tout vecteur **non nul colinéaire** à $\vec{u}$ convient.'], H_B2),
     vrai_faux(r'Si $\vec{u}$ dirige la droite $d$, alors $3\vec{u}$ dirige aussi $d$.', True,
               [r'$3\vec{u}$ est non nul et colinéaire à $\vec{u}$ : il a la même direction.'], H_B2),
     vrai_faux('Deux droites parallèles ont des vecteurs directeurs colinéaires.', True,
               [r'Deux droites sont parallèles si et seulement si elles ont la même direction :'
                r' leurs vecteurs directeurs sont colinéaires.'], H_B2),
     vrai_faux('Le vecteur nul est colinéaire à tout vecteur.', True,
               [r'$\vec{0}=0\times\vec{u}$ pour tout vecteur $\vec{u}$ : il est colinéaire à $\vec{u}$.',
                r'C\'est pourquoi un vecteur directeur doit être **non nul**.'], H_B2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, True),
    'Vrai ou faux : nombre de vecteurs directeurs, multiple d\'un vecteur directeur, droites'
    ' parallèles, vecteur nul', cours=True, delay=45))

# B3 — lire un vecteur directeur sur le cube, TSPE-328
H_B3 = ('Cherche, parmi les propositions, un vecteur qui a la même direction que la droite :'
        ' parallèle à elle, dans un sens ou dans l\'autre.')
ajouter('B3-espace-lire-un-vecteur-directeur', modele(
    'Espace : lire un vecteur directeur d\'une droite sur un cube', N_COL, 'TSPE-328', 1,
    [choix('Lequel de ces vecteurs est un vecteur directeur de la droite $(AB)$ ?', VV('HG'),
           [VV('AD'), VV('FB'), VV('AG')],
           [r'$EFGH$ est la face du dessus : $' + V('HG') + '=' + V('EF') + '=' + V('AB') + '$.',
            r'$' + PRIM + '{' + V('HG') + r'}$ est non nul et égal à $' + V('AB')
            + r'$ : il dirige $(AB)$. Les autres n\'ont pas la direction de $(AB)$.'], H_B3,
           CUBE + cube('droites: (AB)')),
     choix('Lequel de ces vecteurs est un vecteur directeur de la droite $(AC)$ ?', VV('EG'),
           [VV('BD'), VV('AG'), VV('EC')],
           [r'$AEGC$ est un rectangle : $' + V('EG') + '=' + V('AC') + '$.',
            r'$' + PRIM + '{' + V('EG') + r'}$ dirige $(AC)$. $' + V('BD')
            + r'$ est l\'autre diagonale de la face : sa direction est différente.'], H_B3,
           CUBE + cube('droites: (AC)')),
     choix('Lequel de ces vecteurs est un vecteur directeur de la droite $(AG)$ ?', VV('GA'),
           [VV('EC'), VV('AC'), VV('BH')],
           [r'$' + V('GA') + '=-' + V('AG') + r'$ : il est non nul et colinéaire à $' + V('AG') + '$.',
            r'$' + PRIM + '{' + V('GA') + r'}$ dirige $(AG)$ : le sens ne compte pas. $' + V('EC')
            + '$ et $' + V('BH') + r'$ dirigent les autres grandes diagonales.'], H_B3,
           CUBE + cube('droites: (AG)'))],
    specs_choix(0, 'HG', ['AD', 'FB', 'AG']) + specs_choix(1, 'EG', ['BD', 'AG', 'EC'])
    + specs_choix(2, 'GA', ['EC', 'AC', 'BH']),
    'Sur un cube, choisir un vecteur directeur d\'une arête, d\'une diagonale de face, d\'une grande'
    ' diagonale (pièges : autre direction, sens opposé qui convient)', delay=60))


# =============================================================================================
# C. Plans et coplanarité (nœud « coplanarité et décomposition »)
# =============================================================================================

# C1 — carte, TSPE-331
VERSO_C1 = [
    r'Un plan est déterminé par **un point $A$ et deux vecteurs non colinéaires** $\vec{u}$,'
    r' $\vec{v}$ : c\'est l\'ensemble des points $M$ tels que $' + V('AM') + r'=s\,\vec{u}+t\,\vec{v}$,'
    r' $s$ et $t$ réels.',
    r'Le couple $(\vec{u},\vec{v})$ donne la **direction** du plan. Deux plans sont **parallèles**'
    r' si et seulement s\'ils ont la même direction.',
    r'Trois vecteurs $\vec{u}$, $\vec{v}$, $\vec{w}$ ($\vec{u}$, $\vec{v}$ non colinéaires) sont'
    r' **coplanaires** si et seulement si $\vec{w}=a\vec{u}+b\vec{v}$.',
    r'Quatre points $A$, $B$, $C$, $D$ sont **coplanaires** si et seulement si $' + V('AB') + '$, $'
    + V('AC') + '$, $' + V('AD') + '$ le sont.']
ajouter('C1-cours-carte-plans-et-coplanarite', modele(
    'Cours : plans de l\'espace et vecteurs coplanaires', N_COP, 'TSPE-331', 1,
    [carte_v('Quels éléments déterminent un plan de l\'espace ? Qu\'est-ce que sa direction ?',
             VERSO_C1, 'Un point, et deux directions.'),
     carte_v('Quand trois vecteurs sont-ils coplanaires ? et quatre points ?', VERSO_C1,
             'L\'un des vecteurs s\'écrit avec les deux autres.')],
    [], 'Carte de cours : plan défini par un point et deux vecteurs non colinéaires, direction,'
    ' plans parallèles, vecteurs et points coplanaires', cours=True, carte=True))

# C2 — choix, TSPE-330
H_C2 = 'Un plan, c\'est un point et deux vecteurs non colinéaires.'
ajouter('C2-cours-direction-d-un-plan-et-coplanarite', modele(
    'Cours : direction d\'un plan et coplanarité', N_COP, 'TSPE-330', 1,
    [choix('Deux plans parallèles…',
           'ont la même direction : un couple de vecteurs qui dirige l\'un dirige l\'autre.',
           ['ont toujours au moins un point commun.', 'sont forcément confondus.',
            'ont des directions différentes.'],
           [r'Deux plans sont parallèles si et seulement s\'ils ont la **même direction**.',
            r'Ils peuvent être confondus ou strictement parallèles (aucun point commun).'], H_C2),
     choix('Trois points $A$, $B$, $C$ de l\'espace…',
           'déterminent un plan, à condition de ne pas être alignés.',
           ['déterminent toujours un plan.', 'déterminent toujours une droite.',
            'ne déterminent jamais un plan.'],
           [r'Si $A$, $B$, $C$ ne sont pas alignés, $' + V('AB') + '$ et $' + V('AC')
            + r'$ ne sont pas colinéaires : ils dirigent un plan, le plan $(ABC)$.',
            r'S\'ils sont alignés, une infinité de plans contiennent la droite qui les porte.'], H_C2),
     choix('Les quatre sommets d\'une même face d\'un cube sont…', 'coplanaires.',
           ['alignés.', 'non coplanaires.', 'on ne peut pas savoir sans coordonnées.'],
           [r'Une face du cube est un carré : ses quatre sommets sont dans le plan de la face.',
            r'Ils sont donc $' + PRIM + r'{\text{coplanaires}}$, mais pas alignés.'], H_C2),
     choix(r'On a $\vec{w}=2\vec{u}-\vec{v}$, avec $\vec{u}$ et $\vec{v}$ non colinéaires. Les'
           r' vecteurs $\vec{u}$, $\vec{v}$, $\vec{w}$ sont…', 'coplanaires.',
           ['non coplanaires.', 'colinéaires deux à deux.', 'on ne peut rien dire.'],
           [r'$\vec{w}$ est une combinaison linéaire de $\vec{u}$ et $\vec{v}$.',
            r'Donc $\vec{u}$, $\vec{v}$, $\vec{w}$ sont $' + PRIM + r'{\text{coplanaires}}$.'], H_C2)],
    specs_choix(0, 'même direction', ['point commun', 'confondus', 'directions différentes'])
    + specs_choix(1, 'non alignés', ['toujours', 'droite', 'jamais'])
    + specs_choix(2, 'coplanaires', ['alignés', 'non coplanaires', 'on ne sait pas'])
    + specs_choix(3, 'coplanaires', ['non coplanaires', 'colinéaires', 'rien']),
    'Choix : plans parallèles et direction, trois points et un plan, face d\'un cube, vecteur'
    ' combinaison de deux autres', cours=True, delay=45))

# C3 — trois vecteurs du cube coplanaires ?, TSPE-330
OUI_C3 = 'Oui : l\'un d\'eux s\'écrit comme combinaison linéaire des deux autres.'
NON_C3 = 'Non : aucun ne s\'écrit comme combinaison linéaire des deux autres.'
FACE_C3 = 'Non : ils ne partent pas tous d\'une même face du cube.'
H_C3 = ('Essaie d\'écrire l\'un des vecteurs avec les deux autres, en suivant les arêtes'
        ' (relation de Chasles).')


def c3(trois, bonne, autres, steps):
    noms = ', '.join(trois)
    enonce = ('Les vecteurs ' + ', '.join(VV(t) for t in trois[:-1]) + ' et ' + VV(trois[-1])
              + ' sont-ils coplanaires ?')
    return choix(enonce, bonne, autres, steps, H_C3, CUBE + cube('vecteurs: ' + noms))


ajouter('C3-espace-trois-vecteurs-du-cube-coplanaires', modele(
    'Espace : trois vecteurs du cube sont-ils coplanaires ?', N_COP, 'TSPE-330', 1,
    [c3(['AB', 'AD', 'AC'], OUI_C3, [NON_C3, FACE_C3],
        [r'Dans la face $ABCD$, $' + V('AC') + '=' + V('AB') + '+' + V('BC') + '=' + V('AB') + '+'
         + V('AD') + '$.',
         r'$' + V('AC') + r'$ est une combinaison linéaire de $' + V('AB') + '$ et $' + V('AD')
         + r'$ : les trois vecteurs sont $' + PRIM + r'{\text{coplanaires}}$.']),
     c3(['AB', 'AD', 'AG'], NON_C3, [OUI_C3, FACE_C3],
        [r'$' + V('AG') + '=' + V('AB') + '+' + V('AD') + '+' + V('AE') + r'$ : il faut $' + V('AE')
         + r'$, qui n\'est pas dans la direction du plan $(ABD)$.',
         r'Aucun des trois ne s\'écrit avec les deux autres : ils ne sont ' + '$' + PRIM + r'{\text{pas coplanaires}}$.']),
     c3(['EG', 'AB', 'AD'], OUI_C3, [NON_C3, FACE_C3],
        [r'$' + V('EG') + '=' + V('AC') + '=' + V('AB') + '+' + V('AD') + r'$ ($AEGC$ est un'
         r' rectangle).',
         r'$' + V('EG') + r'$ est une combinaison linéaire de $' + V('AB') + '$ et $' + V('AD')
         + r'$ : les trois vecteurs sont $' + PRIM + r'{\text{coplanaires}}$, même si $' + V('EG')
         + r'$ n\'est pas dans la face $ABCD$. Des vecteurs sont coplanaires quand leurs'
         r' **représentants** de même origine le sont.'])],
    specs_choix(0, 'oui (AC = AB + AD)', ['non', 'pas une même face'])
    + specs_choix(1, 'non', ['oui', 'pas une même face'])
    + specs_choix(2, 'oui (EG = AB + AD)', ['non', 'pas une même face']),
    'Sur un cube, trois vecteurs sont-ils coplanaires ? (diagonale de face, grande diagonale,'
    ' vecteur qui ne part pas de la face : piège)', delay=60))


# =============================================================================================
# D. Alignement et coplanarité · Méthodes (nœud « Espace »)
# =============================================================================================

# D1 — quelle démarche ?, TSPE-339
H_D1 = 'Traduis d\'abord le but par une propriété des vecteurs.'
ajouter('D1-methode-alignement-coplanarite-quelle-demarche', modele(
    'Méthode : alignement, point d\'un plan, parallélisme : quelle démarche', N_ESP, 'TSPE-339', 2,
    [choix('Pour montrer que trois points $A$, $B$, $C$ de l\'espace sont alignés, on peut…'
           ' (On ne fait pas le calcul.)',
           'montrer que $' + V('AB') + '$ et $' + V('AC') + '$ sont colinéaires.',
           ['montrer que $' + V('AB') + '$ et $' + V('AC') + '$ ne sont pas colinéaires.',
            'montrer que $' + V('AB') + '=' + V('AC') + '$.',
            'montrer que $' + V('AB') + '$, $' + V('AC') + '$ et $' + V('BC')
            + '$ forment une base.'],
           [r'$A$, $B$, $C$ alignés $\iff$ $' + V('AB') + '$ et $' + V('AC') + r'$ colinéaires.',
            r'On cherche donc un réel $k$ tel que $' + V('AC') + r'=k\,' + V('AB') + '$.'], H_D1),
     choix('$A$, $B$, $C$ ne sont pas alignés. Pour montrer que le point $D$ appartient au plan'
           ' $(ABC)$, on peut… (On ne fait pas le calcul.)',
           'trouver deux réels $a$ et $b$ tels que $' + V('AD') + '=a\\,' + V('AB') + '+b\\,'
           + V('AC') + '$.',
           ['montrer que $' + V('AD') + '$ est colinéaire à $' + V('AB') + '$.',
            'montrer que $' + V('AB') + '$, $' + V('AC') + '$ et $' + V('AD')
            + '$ forment une base de l\'espace.',
            'montrer que $D$ est le milieu de $[BC]$.'],
           [r'$D\in(ABC)$ $\iff$ $' + V('AD') + r'$ est une combinaison linéaire de $' + V('AB')
            + '$ et $' + V('AC') + '$.',
            r'Une base de l\'espace dirait au contraire que $D$ n\'est **pas** dans le plan.'], H_D1),
     choix('Pour montrer qu\'une droite $(d)$ est parallèle au plan $(ABC)$, on peut… (On ne fait'
           ' pas le calcul.)',
           'montrer qu\'un vecteur directeur de $(d)$ est une combinaison linéaire de $' + V('AB')
           + '$ et $' + V('AC') + '$.',
           ['trouver un point de $(d)$ qui est dans le plan $(ABC)$.',
            'montrer qu\'un vecteur directeur de $(d)$, $' + V('AB') + '$ et $' + V('AC')
            + '$ forment une base.',
            'montrer que $(d)$ coupe la droite $(AB)$.'],
           [r'$(d)$ est parallèle au plan $(ABC)$ si sa direction est dans celle du plan.',
            r'C\'est le cas quand un vecteur directeur de $(d)$ s\'écrit avec $' + V('AB') + '$ et $'
            + V('AC') + '$.'], H_D1),
     choix('Pour montrer que les droites $(AB)$ et $(CD)$ sont parallèles, on peut… (On ne fait pas'
           ' le calcul.)',
           'montrer que $' + V('AB') + '$ et $' + V('CD') + '$ sont colinéaires.',
           ['montrer que $(AB)$ et $(CD)$ n\'ont aucun point commun.',
            'montrer que $AB=CD$.',
            'montrer que $' + V('AB') + '$, $' + V('AC') + '$ et $' + V('AD')
            + '$ forment une base.'],
           [r'Deux droites sont parallèles $\iff$ leurs vecteurs directeurs sont colinéaires.',
            r'Ne pas avoir de point commun ne suffit pas dans l\'espace : les droites peuvent être'
            r' **non coplanaires**.'], H_D1)],
    specs_choix(0, 'colinéaires', ['non colinéaires', 'égaux', 'base'])
    + specs_choix(1, 'combinaison', ['colinéaire', 'base', 'milieu'])
    + specs_choix(2, 'combinaison', ['point commun', 'base', 'coupe (AB)'])
    + specs_choix(3, 'colinéaires', ['aucun point commun', 'longueurs', 'base']),
    'Choisir la démarche : alignement, point d\'un plan, droite parallèle à un plan, droites'
    ' parallèles (pièges : base, absence de point commun)', delay=45))

# D2 — ranger les étapes, TSPE-339 (ordres affichés relevés par ranger-attendus.ts)
ORDRES = {'D2-0': ['4', '0', '1', '2', '3'], 'D2-1': ['4', '0', '1', '2', '3']}
ajouter('D2-methode-coplanarite-par-les-coordonnees', modele(
    'Méthode : les étapes d\'une preuve de coplanarité par les coordonnées', N_ESP, 'TSPE-339', 2,
    [ranger('Dans un repère de l\'espace, on donne $A$, $B$, $C$ non alignés et un point $D$. On'
            ' veut montrer que $D$ appartient au plan $(ABC)$. Remets les étapes dans l\'ordre.',
            ['Calculer les coordonnées de $' + V('AB') + '$, $' + V('AC') + '$ et $' + V('AD') + '$.',
             'Écrire $' + V('AD') + '=a\\,' + V('AB') + '+b\\,' + V('AC')
             + '$ sur deux coordonnées : un système de deux équations.',
             'Résoudre ce système : on trouve $a$ et $b$.',
             'Vérifier que ces valeurs de $a$ et $b$ conviennent aussi pour la troisième coordonnée.',
             'Conclure : $D$ appartient au plan $(ABC)$.'],
            ['On traduit le but par $' + V('AD') + '=a\\,' + V('AB') + '+b\\,' + V('AC') + '$.',
             'Deux coordonnées donnent $a$ et $b$ ; la troisième sert de **vérification** : si elle'
             ' échoue, $D$ n\'est pas dans le plan.'],
            'Commence par les vecteurs ; finis par la conclusion.'),
     ranger('Dans un repère de l\'espace, on donne $A$, $B$, $C$ non alignés et une droite $(d)$ de'
            ' vecteur directeur $\\vec{u}$. On veut montrer que $(d)$ est parallèle au plan $(ABC)$.'
            ' Remets les étapes dans l\'ordre.',
            ['Calculer les coordonnées de $' + V('AB') + '$ et de $' + V('AC') + '$.',
             'Écrire $\\vec{u}=a\\,' + V('AB') + '+b\\,' + V('AC')
             + '$ sur deux coordonnées : un système de deux équations.',
             'Résoudre ce système : on trouve $a$ et $b$.',
             'Vérifier que ces valeurs de $a$ et $b$ conviennent aussi pour la troisième coordonnée.',
             'Conclure : $\\vec{u}$ est dans la direction du plan, donc $(d)$ est parallèle au plan'
             ' $(ABC)$.'],
            ['On traduit le but par $\\vec{u}=a\\,' + V('AB') + '+b\\,' + V('AC') + '$.',
             'Deux coordonnées donnent $a$ et $b$ ; la troisième sert de vérification.'],
            'Commence par les vecteurs ; finis par la conclusion.')],
    specs_ranger(0, ORDRES['D2-0']) + specs_ranger(1, ORDRES['D2-1']),
    'Étapes à ranger : montrer par les coordonnées qu\'un point est dans un plan, qu\'une droite'
    ' est parallèle à un plan', delay=60))


# =============================================================================================
# E. Bases et décomposition · Cours (nœud « coplanarité et décomposition »)
# =============================================================================================

# E1 — carte, TSPE-333
VERSO_E1 = [
    r'Une **base d\'un plan** : deux vecteurs non colinéaires de sa direction.',
    r'Une **base de l\'espace** : trois vecteurs $\vec{i}$, $\vec{j}$, $\vec{k}$ **non coplanaires**.',
    r'Dans une base $(\vec{i},\vec{j},\vec{k})$, tout vecteur $\vec{w}$ s\'écrit de façon **unique**'
    r' $\vec{w}=x\,\vec{i}+y\,\vec{j}+z\,\vec{k}$ : $(x\,;\,y\,;\,z)$ sont ses **coordonnées** dans'
    r' cette base.']
ajouter('E1-cours-carte-bases-et-decomposition', modele(
    'Cours : bases d\'un plan et de l\'espace, décomposition', N_COP, 'TSPE-333', 1,
    [carte_v('Qu\'est-ce qu\'une base de l\'espace ? Que permet-elle d\'écrire ?', VERSO_E1,
             'Trois vecteurs qui ne sont pas dans un même plan.'),
     carte_v('Qu\'est-ce qu\'une base d\'un plan ? Que sont les coordonnées d\'un vecteur dans une'
             ' base de l\'espace ?', VERSO_E1, 'Deux vecteurs pour un plan, trois pour l\'espace.')],
    [], 'Carte de cours : base d\'un plan, base de l\'espace, décomposition unique d\'un vecteur,'
    ' coordonnées dans une base', cours=True, carte=True))

# E2 — vrai ou faux, TSPE-553
H_E2 = 'Une base de l\'espace : trois vecteurs non coplanaires.'
ajouter('E2-cours-vrai-faux-bases-de-l-espace', modele(
    'Cours : vrai ou faux sur les bases de l\'espace', N_COP, 'TSPE-553', 1,
    [vrai_faux('Trois vecteurs dont aucun n\'est colinéaire à un autre forment toujours une base'
               ' de l\'espace.', False,
               [r'Dans un cube, $' + V('AB') + '$, $' + V('AD') + '$ et $' + V('AC') + r'$ ne sont'
                r' pas colinéaires deux à deux, mais ils sont **coplanaires** ($' + V('AC') + '='
                + V('AB') + '+' + V('AD') + '$).',
                r'Il faut qu\'ils soient **non coplanaires**.'], H_E2),
     vrai_faux('Trois vecteurs dont l\'un est le vecteur nul ne forment pas une base de l\'espace.',
               True,
               [r'$\vec{0}=0\,\vec{u}+0\,\vec{v}$ : les trois vecteurs sont coplanaires, ce n\'est'
                r' pas une base.'], H_E2),
     vrai_faux('Dans une base de l\'espace, un vecteur a une seule décomposition.', True,
               [r'Si $(\vec{i},\vec{j},\vec{k})$ est une base, tout vecteur s\'écrit d\'une seule'
                r' façon $x\,\vec{i}+y\,\vec{j}+z\,\vec{k}$ : ses coordonnées sont uniques.'], H_E2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True),
    'Vrai ou faux : vecteurs deux à deux non colinéaires, vecteur nul, unicité de la'
    ' décomposition', cours=True, delay=45))


# =============================================================================================
# F. Repères et coordonnées · Cours (nœud « coordonnées »)
# =============================================================================================

# F1 — carte, TSPE-332
VERSO_F1 = [
    r'Un **repère** de l\'espace $(O\,;\,\vec{i},\vec{j},\vec{k})$ : un point $O$ et une base.',
    r'$M$ a pour coordonnées $(x\,;\,y\,;\,z)$ si $' + V('OM') + r'=x\,\vec{i}+y\,\vec{j}+z\,\vec{k}$'
    r' (abscisse, ordonnée, cote).',
    r'$' + V('AB') + r'$ a pour coordonnées $\left(x_B-x_A\,;\,y_B-y_A\,;\,z_B-z_A\right)$.',
    r'Le **milieu** de $[AB]$ a pour coordonnées $\left(\dfrac{x_A+x_B}{2}\,;\,\dfrac{y_A+y_B}{2}\,;'
    r'\,\dfrac{z_A+z_B}{2}\right)$. On calcule avec les coordonnées comme dans le plan.']
ajouter('F1-cours-carte-repere-et-coordonnees', modele(
    'Cours : repère de l\'espace et coordonnées', N_COO, 'TSPE-332', 1,
    [carte_v('Qu\'est-ce qu\'un repère de l\'espace ? Que sont les coordonnées d\'un point ?',
             VERSO_F1, 'Un point d\'origine et une base.'),
     carte_v('Comment calcule-t-on les coordonnées de $' + V('AB') + '$ ? celles du milieu de'
             ' $[AB]$ ?', VERSO_F1, 'Comme dans le plan, avec une coordonnée de plus.')],
    [], 'Carte de cours : repère de l\'espace, coordonnées d\'un point, d\'un vecteur AB, du milieu',
    cours=True, carte=True))

# F2 — choix, TSPE-332
H_F2 = 'Les formules sont celles du plan, avec une troisième coordonnée.'
ajouter('F2-cours-coordonnees-vecteur-milieu-image', modele(
    'Cours : coordonnées d\'un vecteur, d\'un milieu, d\'une image dans l\'espace', N_COO,
    'TSPE-332', 1,
    [choix('Dans un repère de l\'espace, $A(1\\,;\\,2\\,;\\,-1)$ et $B(4\\,;\\,0\\,;\\,3)$. Quelles'
           ' sont les coordonnées de $' + V('AB') + '$ ?', '$' + coord('3', '-2', '4') + '$',
           ['$' + coord('-3', '2', '-4') + '$', '$' + coord('5', '2', '2') + '$',
            '$' + coord('2{,}5', '1', '1') + '$'],
           [r'$' + V('AB') + r'\left(x_B-x_A\,;\,y_B-y_A\,;\,z_B-z_A\right)$ : **arrivée moins'
            r' départ**.',
            r'$' + V('AB') + PRIM + '{' + coord('4-1', '0-2', '3-(-1)') + '=' + coord('3', '-2', '4')
            + '}$.'], H_F2),
     choix('Dans un repère de l\'espace, $A(2\\,;\\,-1\\,;\\,4)$ et $B(6\\,;\\,3\\,;\\,0)$. Quelles'
           ' sont les coordonnées du milieu $I$ de $[AB]$ ?', '$' + coord('4', '1', '2') + '$',
           ['$' + coord('2', '2', '-2') + '$', '$' + coord('8', '2', '4') + '$',
            '$' + coord('4', '4', '-4') + '$'],
           [r'Le milieu a pour coordonnées les **moyennes** de celles de $A$ et $B$.',
            r'$I' + PRIM + '{' + coord('\\dfrac{2+6}{2}', '\\dfrac{-1+3}{2}', '\\dfrac{4+0}{2}') + '='
            + coord('4', '1', '2') + '}$.'], H_F2),
     choix('Dans un repère de l\'espace, $A(1\\,;\\,0\\,;\\,-2)$ et $\\vec{u}(3\\,;\\,-1\\,;\\,2)$.'
           ' Quelles sont les coordonnées de l\'image $A\'$ de $A$ par la translation de vecteur'
           ' $\\vec{u}$ ?', '$' + coord('4', '-1', '0') + '$',
           ['$' + coord('-2', '1', '-4') + '$', '$' + coord('2', '-1', '4') + '$',
            '$' + coord('3', '0', '-4') + '$'],
           [r'$' + V("AA'") + r'=\vec{u}$, donc $x_{A\'}=x_A+3$, $y_{A\'}=y_A-1$, $z_{A\'}=z_A+2$.',
            r'$A\'' + PRIM + '{' + coord('4', '-1', '0') + '}$.'], H_F2)],
    specs_choix(0, '(3 ; −2 ; 4)', ['A − B', 'somme', 'milieu'])
    + specs_choix(1, '(4 ; 1 ; 2)', ['demi-différence', 'somme', 'B − A'])
    + specs_choix(2, '(4 ; −1 ; 0)', ['A − u', 'u − A', 'produit']),
    'Choix : coordonnées de AB (pas A − B), du milieu (moyenne), de l\'image par une translation',
    cours=True, delay=60))


# =============================================================================================
# G. Positions relatives (nœud « positions relatives et intersections »)
# =============================================================================================

# G1 — carte, TSPE-336
VERSO_G1 = [
    r'**Deux droites** : soit **coplanaires** (sécantes en un point, ou parallèles : strictement'
    r' ou confondues), soit **non coplanaires** (ni sécantes, ni parallèles).',
    r'**Une droite et un plan** : sécants en un point, ou parallèles (la droite est strictement'
    r' parallèle au plan, ou contenue dans le plan).',
    r'**Deux plans** : sécants selon une droite, ou parallèles (strictement parallèles, ou'
    r' confondus).']
ajouter('G1-cours-carte-positions-relatives', modele(
    'Cours : positions relatives de droites et de plans', N_POS, 'TSPE-336', 1,
    [carte_v('Quelles sont les positions relatives possibles de deux droites de l\'espace ?',
             VERSO_G1, 'Dans l\'espace, deux droites peuvent ne pas être dans un même plan.'),
     carte_v('Quelles sont les positions relatives possibles d\'une droite et d\'un plan ? de deux'
             ' plans ?', VERSO_G1, 'Deux plans qui se coupent le font selon une droite.')],
    [], 'Carte de cours : positions relatives de deux droites, d\'une droite et d\'un plan, de deux'
    ' plans', cours=True, carte=True))

# G2 — vrai ou faux, TSPE-552
H_G2 = 'Imagine la situation sur un cube : arêtes, faces, diagonales.'
ajouter('G2-cours-vrai-faux-positions-relatives', modele(
    'Cours : vrai ou faux sur les positions relatives dans l\'espace', N_POS, 'TSPE-552', 1,
    [vrai_faux('Deux droites de l\'espace qui n\'ont aucun point commun sont parallèles.', False,
               [r'Dans un cube, $(AB)$ et $(CG)$ n\'ont aucun point commun, mais elles ne sont pas'
                r' parallèles : elles sont **non coplanaires**.'], H_G2),
     vrai_faux('Une droite et un plan qui n\'ont aucun point commun sont parallèles.', True,
               [r'Une droite et un plan sont sécants (un point commun) ou parallèles. Sans point'
                r' commun, la droite est strictement parallèle au plan.'], H_G2),
     vrai_faux('Deux plans distincts qui ne sont pas parallèles se coupent selon une droite.', True,
               [r'Deux plans sont parallèles ou sécants ; deux plans sécants se coupent selon une'
                r' **droite**, jamais en un seul point.'], H_G2),
     vrai_faux('Deux droites parallèles à un même plan sont parallèles entre elles.', False,
               [r'Dans un cube, $(EF)$ et $(EH)$ sont parallèles au plan $(ABC)$, mais elles sont'
                r' sécantes en $E$.'], H_G2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : droites sans point commun, droite et plan sans point commun, plans sécants,'
    ' droites parallèles à un même plan', cours=True, delay=45))

# G3 — quelle démarche ?, TSPE-551
H_G3 = 'Ramène la question à des droites : celles du plan, ou celles des deux plans.'
ajouter('G3-methode-parallelisme-intersection-quelle-demarche', modele(
    'Méthode : parallélisme et intersection dans l\'espace : quelle démarche', N_POS, 'TSPE-551', 2,
    [choix('Pour montrer qu\'une droite $(d)$ est parallèle à un plan $P$, on peut… (On ne mène pas'
           ' la preuve.)', 'trouver une droite de $P$ parallèle à $(d)$.',
           ['trouver un point commun à $(d)$ et à $P$.',
            'montrer que $(d)$ coupe deux droites de $P$.',
            'montrer que $(d)$ n\'est parallèle à aucune droite de $P$.'],
           [r'Une droite parallèle à une droite d\'un plan est parallèle à ce plan.',
            r'Un point commun montrerait au contraire que $(d)$ coupe $P$ ou y est contenue.'], H_G3),
     choix('Pour montrer que deux plans $P$ et $Q$ sont parallèles, on peut… (On ne mène pas la'
           ' preuve.)', 'trouver deux droites **sécantes** de $P$ parallèles chacune à $Q$.',
           ['trouver une seule droite de $P$ parallèle à $Q$.',
            'trouver deux droites parallèles de $P$ parallèles à $Q$.',
            'trouver un point commun à $P$ et à $Q$.'],
           [r'Si deux droites sécantes de $P$ sont parallèles à $Q$, alors $P$ et $Q$ sont'
            r' parallèles.',
            r'Une seule droite, ou deux droites parallèles, ne suffisent pas : des plans sécants'
            r' en contiennent aussi.'], H_G3),
     choix('Pour montrer que deux droites $(d)$ et $(d\')$ sont non coplanaires, on peut… (On ne mène'
           ' pas la preuve.)', 'supposer qu\'elles sont dans un même plan et aboutir à une'
           ' contradiction.',
           ['montrer qu\'elles n\'ont aucun point commun.',
            'montrer que leurs vecteurs directeurs ne sont pas colinéaires.',
            'montrer qu\'elles sont orthogonales.'],
           [r'Ni « aucun point commun » (elles pourraient être parallèles), ni « directions'
            r' différentes » (elles pourraient être sécantes) ne suffit seul.',
            r'On raisonne **par l\'absurde** : si elles étaient coplanaires, on arriverait à une'
            r' contradiction.'], H_G3),
     choix('Deux plans $P$ et $Q$ sont sécants. Pour trouver leur droite d\'intersection, on peut…'
           ' (On ne mène pas la preuve.)', 'trouver deux points distincts communs à $P$ et à $Q$ :'
           ' la droite qui les joint.',
           ['trouver un seul point commun à $P$ et à $Q$.',
            'trouver un vecteur qui dirige les deux plans.',
            'chercher leur point d\'intersection.'],
           [r'L\'intersection de deux plans sécants est une **droite** : deux points la'
            r' déterminent.',
            r'Un seul point ne suffit pas, et deux plans ne se coupent jamais en un seul point.'],
           H_G3)],
    specs_choix(0, 'droite de P parallèle', ['point commun', 'coupe deux droites', 'aucune'])
    + specs_choix(1, 'deux sécantes', ['une seule', 'deux parallèles', 'point commun'])
    + specs_choix(2, 'par l\'absurde', ['aucun point commun', 'non colinéaires', 'orthogonales'])
    + specs_choix(3, 'deux points communs', ['un point', 'un vecteur', 'un point d\'intersection']),
    'Choisir la démarche : droite parallèle à un plan, plans parallèles, droites non coplanaires,'
    ' intersection de deux plans', delay=45))


# =============================================================================================
# H. Configurations de l'espace · Problèmes (nœud « Espace »)
# =============================================================================================

# H1 — tétraèdre, TSPE-339
M_H1_INV = 'C\'est l\'inverse : $IJ$ est plus court que $BC$.'
M_H1_SIGNE = ('$' + V('IJ') + '$ et $' + V('BC') + '$ vont dans le même sens : le coefficient est'
              ' positif.')
PAR_H1 = 'La droite $(IJ)$ est strictement parallèle au plan $(BCD)$.'
SEC_H1 = 'La droite $(IJ)$ coupe le plan $(BCD)$ en un point.'
CONT_H1 = 'La droite $(IJ)$ est contenue dans le plan $(BCD)$.'
CHOIX_H1 = '\n\n```choix\n- ' + PAR_H1 + '\n- ' + SEC_H1 + '\n- ' + CONT_H1 + '\n```'


def tetra(points, ki, kj, frac, num, den, erreurs, steps):
    figure = ('$ABCD$ est un tétraèdre ; ' + points[0] + '.\n\n```solide\nforme: pyramide triangle'
              ' 4 3.27\nsommets: A B C D\npoints: ' + points[1] + '\nsegments: [IJ]\nplans: (BCD)\n'
              '```\n\n')
    enonce = (figure + 'Complète : $' + V('IJ') + '=?\\,' + V('BC') + '$.\n\nQuelle est la position'
              ' de la droite $(IJ)$ par rapport au plan $(BCD)$ ?' + CHOIX_H1)
    return variation(enonce, [case(frac, erreurs, True), case('0')], steps,
                     'Écris $' + V('IJ') + '=' + V('IA') + '+' + V('AJ') + '$ (relation de Chasles).')


ajouter('H1-espace-droite-parallele-a-un-plan-dans-un-tetraedre', modele(
    'Espace : droite parallèle à un plan dans un tétraèdre', N_ESP, 'TSPE-339', 2,
    [tetra(['$I$ et $J$ sont les milieux des arêtes $[AB]$ et $[AC]$',
            'I milieu AB, J milieu AC'], 1, 1, '{{eval:1/2}}', 1, 2,
           [erreur('2', M_H1_INV, 'Inverse'), erreur('{{eval:-1/2}}', M_H1_SIGNE, 'Signe')],
           [r'$' + V('IJ') + '=' + V('IA') + '+' + V('AJ') + r'=\dfrac{1}{2}' + V('BA')
            + r'+\dfrac{1}{2}' + V('AC') + '$,',
            r'donc $' + V('IJ') + r'=\dfrac{1}{2}\left(' + V('BA') + '+' + V('AC')
            + r'\right)=' + PRIM + r'{\dfrac{1}{2}}\,' + V('BC') + '$.',
            r'$' + V('BC') + r'$ dirige une droite du plan $(BCD)$ : $(IJ)$ est parallèle au plan.'
            r' $I$ n\'est pas dans ce plan (il est sur $[AB]$, distinct de $B$) : $(IJ)$ est'
            r' **strictement parallèle** au plan $(BCD)$.']),
     tetra(['$I$ et $J$ sont les points tels que $' + V('AI') + r'=\dfrac{1}{3}' + V('AB')
            + '$ et $' + V('AJ') + r'=\dfrac{1}{3}' + V('AC') + '$',
            'I tel que AI = 1/3 AB, J tel que AJ = 1/3 AC'], 1, 1, '{{eval:1/3}}', 1, 3,
           [erreur('3', M_H1_INV, 'Inverse'), erreur('{{eval:-1/3}}', M_H1_SIGNE, 'Signe'),
            erreur('{{eval:2/3}}', 'C\'est $\\dfrac{BI}{BA}$ : ici $AI=\\dfrac{1}{3}AB$, et $'
                   + V('IJ') + '$ se compare à $' + V('BC') + '$ avec le même rapport.', 'Deux tiers')],
           [r'$' + V('IJ') + '=' + V('IA') + '+' + V('AJ') + r'=\dfrac{1}{3}' + V('BA')
            + r'+\dfrac{1}{3}' + V('AC') + r'=' + PRIM + r'{\dfrac{1}{3}}\,' + V('BC') + '$.',
            r'$(IJ)$ est donc parallèle au plan $(BCD)$, et $I$ n\'est pas dans ce plan : $(IJ)$'
            r' est **strictement parallèle** au plan $(BCD)$.'])],
    [spec('v0 : 1/2, parallèle', 0, ['\\frac{1}{2}', '0'], 'correct'),
     spec('v0 : 0,5 accepté', 0, ['0,5', '0'], 'correct'),
     spec('Erreur : inverse', 0, ['2', '0'], 'incorrect', None, M_H1_INV),
     spec('Erreur : signe', 0, ['-\\frac{1}{2}', '0'], 'incorrect', None, M_H1_SIGNE),
     spec('Erreur : sécante', 0, ['\\frac{1}{2}', '1'], 'incorrect'),
     spec('Erreur : contenue', 0, ['\\frac{1}{2}', '2'], 'incorrect'),
     spec('v1 : 1/3, parallèle', 1, ['\\frac{1}{3}', '0'], 'correct'),
     spec('Erreur : inverse', 1, ['3', '0'], 'incorrect', None, M_H1_INV),
     spec('Erreur : deux tiers', 1, ['\\frac{2}{3}', '0'], 'incorrect'),
     spec('Erreur : contenue', 1, ['\\frac{1}{3}', '2'], 'incorrect')],
    'Dans un tétraèdre, I et J sur deux arêtes issues de A (milieux, tiers) : IJ = k BC, puis'
    ' position de (IJ) par rapport au plan (BCD)', delay=120))

# H2 — cube, points alignés ou coplanaires, TSPE-339
BASE_H2 = r'$\left(' + V('AB') + ',' + V('AD') + ',' + V('AE') + r'\right)$'
M_H2_ENVERS = ('Ce sont les coordonnées du vecteur dans l\'autre sens : celles de l\'arrivée moins'
               ' celles du départ.')
D = '{{eval:1/2}}'
MD = '{{eval:-1/2}}'
SD, SMD = '\\frac{1}{2}', '-\\frac{1}{2}'


def cases3(xs, err_premiere=None):
    out = [case(xs[0], err_premiere, True), case(xs[1], None, True), case(xs[2], None, True)]
    return out


ajouter('H2-espace-points-alignes-ou-coplanaires-dans-un-cube', modele(
    'Espace : points alignés ou coplanaires dans un cube', N_ESP, 'TSPE-339', 2,
    [variation(CUBE + '```solide\nforme: cube 4\nsommets: A B C D E F G H\npoints: O centre ABCDEFGH\n'
               'repere: A ; AB, AD, AE\n```\n\n'
               r'$O$ est le centre du cube : $' + V('AO') + r'=\dfrac{1}{2}' + V('AB')
               + r'+\dfrac{1}{2}' + V('AD') + r'+\dfrac{1}{2}' + V('AE') + '$.\n\n'
               'Donne les coordonnées de $' + V('EO') + '$ et de $' + V('EC') + '$ dans la base '
               + BASE_H2 + '.\n\n$' + V('EO') + r'(?\,;\,?\,;\,?)$' + '\n\n$' + V('EC')
               + r'(?\,;\,?\,;\,?)$' + '\n\nQue peut-on en conclure ?\n\n```choix\n'
               '- Les points $E$, $O$, $C$ sont alignés.\n'
               '- Les points $E$, $O$, $C$ ne sont pas alignés.\n'
               '- On ne peut pas conclure sans repère orthonormé.\n```',
               cases3([D, D, MD], [erreur(MD, M_H2_ENVERS, 'Sens inverse')])
               + cases3(['1', '1', '-1']) + [case('0')],
               [r'$E(0\,;\,0\,;\,1)$, $O\left(\dfrac{1}{2}\,;\,\dfrac{1}{2}\,;\,\dfrac{1}{2}\right)$,'
                r' $C(1\,;\,1\,;\,0)$ dans le repère $(A\,;\,' + V('AB') + ',' + V('AD') + ','
                + V('AE') + ')$.',
                r'$' + V('EO') + r'\left(\dfrac{1}{2}\,;\,\dfrac{1}{2}\,;\,-\dfrac{1}{2}\right)$ et $'
                + V('EC') + r'(1\,;\,1\,;\,-1)$.',
                r'$' + V('EC') + '=2\\,' + V('EO') + r'$ : les vecteurs sont colinéaires, donc $E$, $O$,'
                r' $C$ sont $' + PRIM + r'{\text{alignés}}$ ($O$ est le milieu de la grande diagonale $[EC]$).'],
               'Écris d\'abord les coordonnées de $E$, $O$ et $C$ dans le repère $(A\\,;\\,'
               + V('AB') + ',' + V('AD') + ',' + V('AE') + ')$.'),
     variation(CUBE + '```solide\nforme: cube 4\nsommets: A B C D E F G H\n'
               'points: I milieu BF, J milieu DH\nrepere: A ; AB, AD, AE\n```\n\n'
               r'$I$ et $J$ sont les milieux des arêtes $[BF]$ et $[DH]$.' '\n\n'
               'Donne les coordonnées de $' + V('AI') + '$ et de $' + V('AJ') + '$ dans la base '
               + BASE_H2 + '.\n\n$' + V('AI') + r'(?\,;\,?\,;\,?)$' + '\n\n$' + V('AJ')
               + r'(?\,;\,?\,;\,?)$' + '\n\nLes points $A$, $I$, $G$, $J$ sont-ils coplanaires ?'
               '\n\n```choix\n'
               '- Oui : $' + V('AG') + '=' + V('AI') + '+' + V('AJ') + '$.\n'
               '- Non : $' + V('AI') + '$, $' + V('AJ') + '$ et $' + V('AG')
               + '$ forment une base.\n'
               '- Non : $I$ et $J$ ne sont pas sur une même face que $A$ et $G$.\n```',
               cases3(['1', '0', D], [erreur('-1', M_H2_ENVERS, 'Sens inverse')])
               + cases3(['0', '1', D]) + [case('0')],
               [r'$I\left(1\,;\,0\,;\,\dfrac{1}{2}\right)$ et $J\left(0\,;\,1\,;\,\dfrac{1}{2}\right)$'
                r' dans le repère $(A\,;\,' + V('AB') + ',' + V('AD') + ',' + V('AE') + ')$.',
                r'$' + V('AI') + r'\left(1\,;\,0\,;\,\dfrac{1}{2}\right)$ et $' + V('AJ')
                + r'\left(0\,;\,1\,;\,\dfrac{1}{2}\right)$, donc $' + V('AI') + '+' + V('AJ')
                + r'$ a pour coordonnées $(1\,;\,1\,;\,1)$ : ce sont celles de $' + V('AG') + '$.',
                r'$' + V('AG') + '=' + V('AI') + '+' + V('AJ') + r'$ : $A$, $I$, $G$, $J$ sont '
                + '$' + PRIM + r'{\text{coplanaires}}$ ($AIGJ$ est même un parallélogramme).'],
               'Écris d\'abord les coordonnées de $I$ et $J$ dans le repère $(A\\,;\\,' + V('AB') + ','
               + V('AD') + ',' + V('AE') + ')$.')],
    [spec('v0 : coordonnées justes, alignés', 0, [SD, SD, SMD, '1', '1', '-1', '0'], 'correct'),
     spec('v0 : décimaux acceptés', 0, ['0,5', '0,5', '-0,5', '1', '1', '-1', '0'], 'correct'),
     spec('Erreur : sens inverse', 0, [SMD, SMD, SD, '-1', '-1', '1', '0'], 'incorrect', None,
          M_H2_ENVERS),
     spec('Erreur : conclusion « non alignés »', 0, [SD, SD, SMD, '1', '1', '-1', '1'], 'incorrect'),
     spec('v1 : coordonnées justes, coplanaires', 1, ['1', '0', SD, '0', '1', SD, '0'], 'correct'),
     spec('Erreur : sens inverse', 1, ['-1', '0', SMD, '0', '1', SD, '0'], 'incorrect', None,
          M_H2_ENVERS),
     spec('Erreur : conclusion « base »', 1, ['1', '0', SD, '0', '1', SD, '1'], 'incorrect'),
     spec('Erreur : conclusion « pas une même face »', 1, ['1', '0', SD, '0', '1', SD, '2'],
          'incorrect')],
    'Dans un cube, coordonnées de deux vecteurs dans la base des arêtes, puis alignement (E, centre,'
    ' C) ou coplanarité (A, I, G, J)', delay=150))


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple (la page de relecture montrait la barre)."""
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

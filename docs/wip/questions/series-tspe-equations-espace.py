"""Écrit les modèles neufs N1 à N13 du chantier series-tspe-equations-espace (Terminale spécialité,
« De la figure aux calculs : représenter les objets de l'espace par des équations ») dans
scripts/questions/tspe-series-equations-espace/.

Phase 0 validée par David : docs/wip/series-tspe-equations-espace-progress.md, section « Lot des
modèles : phase 0 » ; détail des variations dans docs/wip/questions/series-tspe-equations-espace-composition.py.

Formes (comme series-tspe-produit-scalaire-a.py et -b.py) :
- Cartes (N1, N4, N8) : modèles à part (`courseCard`), deux recto pour un verso.
- Vrai ou faux (N2, N5, N9) : `courseQuestion`, `melanger: non` (Vrai = 0, Faux = 1).
- Méthodes (N3, N6, N7, N10) : choix simple de la démarche, la bonne écrite en premier (index 0) ;
  pas d'erreur prévue sur un choix écrit par l'auteur (refusé), le piège va dans la correction.
- N11 : étapes à ranger (`signe: aucun`, ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Problèmes N12 (cube) et N13 (tétraèdre) : cases à données fixes (variations sans variable), erreurs
  prévues calculées ici et gardées seulement si elles diffèrent de la bonne réponse et entre elles.

Cube ABCDEFGH du bloc solide : ABCD en bas, E au-dessus de A. Dans le repère orthonormé
(A ; AB, AD, AE) : A(0;0;0) B(1;0;0) C(1;1;0) D(0;1;0) E(0;0;1) F(1;0;1) G(1;1;1) H(0;1;1).

Usage : python3 docs/wip/questions/series-tspe-equations-espace.py scripts/questions/tspe-series-equations-espace
"""
import json
import math
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-tspe-produit-scalaire)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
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


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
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
    out = [spec("Étapes dans l'ordre", vi, juste, 'correct'),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect')]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect'))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


N_ESP = 'Géométrie > Espace'
N_REP = N_ESP + ' > représentation paramétrique'
N_POS = N_ESP + ' > positions relatives et intersections'
N_OD = "Géométrie > Orthogonalité et distances dans l'espace"
N_NOR = N_OD + ' > vecteur normal et équation cartésienne'
N_PROJ = N_OD + ' > projeté orthogonal'

PRIM = r'\textcolor{{{color:primary.0}}}'
U, VE, W, N = r'\vec{u}', r'\vec{v}', r'\vec{w}', r'\vec{n}'


def V(xy):
    """Vecteur nommé par deux points : V('AB') → \\overrightarrow{AB}."""
    return r'\overrightarrow{' + xy + '}'


def coord(*xs):
    return r'\left(' + r'\,;\,'.join(xs) + r'\right)'


def systeme(*lignes):
    return r'\begin{cases}' + r'\\'.join(lignes) + r'\end{cases}'


REP_D = systeme('x=x_A+a\\,t', 'y=y_A+b\\,t', 'z=z_A+c\\,t')
P = r'\mathcal{P}'


# =============================================================================================
# Partie 1 — Représentation paramétrique d'une droite (nœud « représentation paramétrique »)
# =============================================================================================

# N1 — carte, TSPE-363
VERSO_N1 = [
    r"La droite $d$ passant par $A\left(x_A\,;\,y_A\,;\,z_A\right)$ et de vecteur directeur"
    r" $\vec{u}\left(a\,;\,b\,;\,c\right)$ (non nul) est l'ensemble des points $M$ tels que $"
    + V('AM') + r"=t\,\vec{u}$ pour un réel $t$.",
    r"En coordonnées : $M\left(x\,;\,y\,;\,z\right)\in d$ si et seulement s'il existe un réel $t$ tel"
    r" que $" + REP_D + r"$ C'est une **représentation paramétrique** de $d$ ($t\in\mathbb{R}$).",
    r"Chaque valeur de $t$ donne **un** point de $d$ ($t=0$ donne $A$), et chaque point de $d$"
    r" correspond à **une seule** valeur de $t$.",
    r"Une droite a une **infinité** de représentations paramétriques : on peut changer de point et"
    r" prendre n'importe quel vecteur directeur colinéaire à $\vec{u}$."]
ajouter('N01-cours-carte-representation-parametrique', modele(
    "Cours : représentation paramétrique d'une droite de l'espace", N_REP, 'TSPE-363', 1,
    [carte_v(r"Comment écrit-on une représentation paramétrique de la droite passant par $A$ et de"
             r" vecteur directeur $\vec{u}\left(a\,;\,b\,;\,c\right)$ ?", VERSO_N1,
             r"Traduis $" + V('AM') + r"=t\,\vec{u}$ coordonnée par coordonnée."),
     carte_v("Dans une représentation paramétrique d'une droite, que représente le paramètre $t$ ?"
             " Une droite a-t-elle une seule représentation paramétrique ?", VERSO_N1,
             'Un point de la droite, une valeur du paramètre.')],
    [], "Carte de cours : représentation paramétrique de la droite par A de vecteur directeur u,"
    " un point ↔ une valeur de t, infinité de représentations", cours=True, carte=True))

# N2 — vrai ou faux, TSPE-366
H_N2 = r"Les coefficients de $t$ donnent un vecteur directeur ; $t=0$ donne le point de départ."
REP_EX = systeme('x=1+2t', 'y=-3+t', 'z=4-5t')
ajouter('N02-cours-vrai-faux-representation-parametrique', modele(
    "Cours : vrai ou faux sur les représentations paramétriques de droites", N_REP, 'TSPE-366', 1,
    [vrai_faux("Une droite de l'espace a une seule représentation paramétrique.", False,
               [r"Une droite a une **infinité** de représentations paramétriques : on peut partir"
                r" de n'importe lequel de ses points et prendre n'importe quel vecteur directeur.",
                r"Par exemple $" + systeme('x=t', 'y=t', 'z=t') + r"$ et $"
                + systeme('x=1+2s', 'y=1+2s', 'z=1+2s') + r"$ décrivent la même droite."], H_N2),
     vrai_faux(r"La droite $d$ de représentation paramétrique $" + REP_EX + r"$ ($t\in\mathbb{R}$)"
               r" a pour vecteur directeur $\vec{u}\left(2\,;\,1\,;\,-5\right)$.", True,
               [r"Les **coefficients de $t$** donnent un vecteur directeur : $\vec{u}\left(2\,;\,1\,;"
                r"\,-5\right)$. Attention au $t$ seul de la deuxième ligne : son coefficient est $1$."],
               H_N2),
     vrai_faux(r"La droite $d$ de représentation paramétrique $" + REP_EX + r"$ ($t\in\mathbb{R}$)"
               r" passe par le point $A\left(1\,;\,-3\,;\,4\right)$.", True,
               [r"Avec $t=0$ : $x=1$, $y=-3$, $z=4$. Le point $A\left(1\,;\,-3\,;\,4\right)$ est"
                r" bien sur $d$ : ce sont les **termes constants**."], H_N2),
     vrai_faux("Un point d'une droite peut correspondre à deux valeurs différentes du paramètre $t$"
               " dans une même représentation paramétrique.", False,
               [r"Si $A+t\,\vec{u}=A+t'\,\vec{u}$, alors $\left(t-t'\right)\vec{u}=\vec{0}$, et"
                r" $\vec{u}\neq\vec{0}$ donne $t=t'$.",
                r"Dans une représentation paramétrique donnée, chaque point correspond à **une seule**"
                r" valeur de $t$."], H_N2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    "Vrai ou faux : une seule représentation ?, coefficients de t = vecteur directeur, t = 0 donne"
    " le point de départ, un point ↔ une seule valeur de t", cours=True, delay=45))

# N3 — méthodes, TSPE-365
H_N3 = r"Une droite est donnée par un point et un vecteur directeur."
ajouter('N03-methode-representations-parametriques', modele(
    "Méthode : quelle démarche avec une représentation paramétrique ?", N_REP, 'TSPE-365', 2,
    [choix(r"La droite $d$ a pour représentation paramétrique $" + REP_D + r"$ ($t\in\mathbb{R}$)."
           r" Pour savoir si le point $M$ appartient à $d$, on…",
           r"cherche $t$ avec une des trois équations, puis on vérifie les deux autres avec ce $t$.",
           [r"vérifie qu'une des trois équations a une solution $t$.",
            r"remplace $t$ par $0$ et on compare avec les coordonnées de $M$.",
            r"calcule le produit scalaire de $" + V('AM') + r"$ et de $\vec{u}\left(a\,;\,b\,;\,c"
            r"\right)$."],
           [r"$M\in d$ quand **un même** $t$ vérifie les trois équations : on le cherche avec une"
            r" équation, puis on le teste dans les deux autres.",
            r"Une seule équation a presque toujours une solution : elle ne suffit pas. $t=0$ ne"
            r" donne que le point $A$. Un produit scalaire nul dirait que $" + V('AM')
            + r"$ est **orthogonal** à $d$, pas sur $d$."], H_N3),
     choix(r"Pour écrire une représentation paramétrique de la droite $(AB)$, on utilise…",
           r"le point $A$ et le vecteur directeur $" + V('AB') + r"$.",
           [r"le point $A$ et le vecteur directeur $\vec{u}\left(x_A+x_B\,;\,y_A+y_B\,;\,z_A+z_B"
            r"\right)$.",
            r"le point $A$ et le vecteur directeur $" + V('OA') + r"$.",
            r"le milieu de $\left[AB\right]$ et un vecteur normal à $" + V('AB') + r"$."],
           [r"$A$ est sur $(AB)$ et $" + V('AB') + r"$ la dirige : $" + V('AB')
            + r"\left(x_B-x_A\,;\,y_B-y_A\,;\,z_B-z_A\right)$, arrivée moins départ.",
            r"Une somme de coordonnées ne donne pas la direction de $(AB)$, ni $" + V('OA')
            + r"$, qui part de l'origine. Dans l'espace, une infinité de vecteurs sont normaux à"
            r" $" + V('AB') + r"$ : ils ne fixent pas la droite."], H_N3),
     choix(r"La droite $d'$ a pour représentation paramétrique $" + systeme('x=2-t', 'y=4t',
                                                                          'z=1+3t')
           + r"$ ($t\in\mathbb{R}$). Pour la droite passant par $A$ et parallèle à $d'$, on"
           r" utilise…",
           r"le point $A$ et le vecteur directeur $\left(-1\,;\,4\,;\,3\right)$ lu dans $d'$.",
           [r"le point $A$ et le vecteur $\left(2\,;\,0\,;\,1\right)$ lu dans $d'$.",
            r"le point $\left(2\,;\,0\,;\,1\right)$ de $d'$ et le vecteur $" + V('OA') + r"$.",
            r"le point $A$ et un vecteur normal à $\left(-1\,;\,4\,;\,3\right)$."],
           [r"Deux droites parallèles ont des vecteurs directeurs colinéaires : on garde celui de"
            r" $d'$, les **coefficients de $t$**, soit $\left(-1\,;\,4\,;\,3\right)$, et on part"
            r" de $A$.",
            r"$\left(2\,;\,0\,;\,1\right)$ est un **point** de $d'$ (les termes constants), pas un"
            r" vecteur directeur. Un vecteur normal donnerait une droite orthogonale, pas"
            r" parallèle."], H_N3),
     choix(r"Pour savoir si deux représentations paramétriques décrivent la même droite, on…",
           r"vérifie que leurs vecteurs directeurs sont colinéaires et qu'un point de l'une est sur"
           r" l'autre.",
           ["vérifie que les deux représentations sont écrites de la même façon.",
            "vérifie seulement que leurs vecteurs directeurs sont colinéaires.",
            "vérifie seulement qu'elles ont un point commun."],
           [r"Vecteurs directeurs colinéaires : les droites sont **parallèles**. Un point commun en"
            r" plus : elles sont **confondues**.",
            r"Deux représentations différentes peuvent décrire la même droite. Des vecteurs"
            r" colinéaires seuls donnent peut-être deux droites strictement parallèles, un point"
            r" commun seul deux droites sécantes."], H_N3)],
    specs_choix(0, 'un t pour les trois équations', ['une équation', 't = 0', 'produit scalaire'])
    + specs_choix(1, 'A et AB', ['somme des coordonnées', 'OA', 'vecteur normal'])
    + specs_choix(2, 'coefficients de t', ['termes constants', 'point de d′ et OA',
                                           'vecteur normal'])
    + specs_choix(3, 'colinéaires et point commun', ['même écriture', 'colinéaires seulement',
                                                     'point commun seulement']),
    "Choisir la démarche : M sur d ?, représentation de (AB), parallèle à d′ par A, même droite ?"
    " (pièges : une seule équation, somme de coordonnées, point pris pour un vecteur, une condition"
    " sur deux)", delay=45))


# =============================================================================================
# Partie 1 — Équation cartésienne d'un plan (nœud « vecteur normal et équation cartésienne »)
# =============================================================================================

# N4 — carte, TSPE-364
VERSO_N4 = [
    r"Dans un repère orthonormé, un plan $" + P + r"$ de vecteur normal $\vec{n}\left(a\,;\,b\,;\,c"
    r"\right)$ a une équation de la forme $ax+by+cz+d=0$ : $M\in" + P + r"$ si et seulement si $"
    + V('AM') + r"\cdot\vec{n}=0$, avec $A$ un point du plan.",
    r"**Réciproquement**, si $\left(a\,;\,b\,;\,c\right)\neq\left(0\,;\,0\,;\,0\right)$, l'ensemble"
    r" des points tels que $ax+by+cz+d=0$ est un plan de vecteur normal $\vec{n}\left(a\,;\,b\,;\,c"
    r"\right)$.",
    r"On trouve $d$ en écrivant qu'un point connu du plan vérifie l'équation.",
    r"Cas particuliers : $z=k$ est un plan parallèle au plan $\left(xOy\right)$ (normal $\vec{k}$) ;"
    r" de même $x=k$ et $y=k$."]
ajouter('N04-cours-carte-equation-cartesienne-d-un-plan', modele(
    "Cours : vecteur normal et équation cartésienne d'un plan", N_NOR, 'TSPE-364', 1,
    [carte_v(r"Quelle est la forme d'une équation cartésienne d'un plan de vecteur normal $\vec{n}"
             r"\left(a\,;\,b\,;\,c\right)$ ? Comment trouve-t-on la constante ?", VERSO_N4,
             r"Traduis $" + V('AM') + r"\cdot\vec{n}=0$ en coordonnées."),
     carte_v(r"Que représente l'ensemble des points $M\left(x\,;\,y\,;\,z\right)$ tels que"
             r" $ax+by+cz+d=0$ ? Et celui des points tels que $z=3$ ?", VERSO_N4,
             'Les coefficients de $x$, $y$, $z$ donnent un vecteur normal.')],
    [], "Carte de cours : plan de vecteur normal n(a ; b ; c) ↔ ax + by + cz + d = 0, réciproque,"
    " plans x = k, y = k, z = k", cours=True, carte=True))

# N5 — vrai ou faux, TSPE-565
H_N5 = r"Dans l'espace, une seule équation du premier degré en $x$, $y$, $z$ décrit un plan."
ajouter('N05-cours-vrai-faux-equation-cartesienne', modele(
    "Cours : vrai ou faux sur les équations cartésiennes de plans", N_NOR, 'TSPE-565', 1,
    [vrai_faux(r"Dans un repère de l'espace, $2x-y+3=0$ est l'équation d'une droite.", False,
               [r"Dans l'espace, $2x-y+3=0$ s'écrit $2x-y+0z+3=0$ : c'est un **plan**, de vecteur"
                r" normal $\left(2\,;\,-1\,;\,0\right)$, parallèle à l'axe des cotes.",
                r"Une droite de l'espace demande deux équations, ou une représentation"
                r" paramétrique."], H_N5),
     vrai_faux("Un plan de l'espace a une infinité d'équations cartésiennes.", True,
               [r"Si $ax+by+cz+d=0$ est une équation du plan, $k\,ax+k\,by+k\,cz+k\,d=0$ en est une"
                r" autre pour tout réel $k\neq0$ (le vecteur normal $k\,\vec{n}$ est colinéaire à"
                r" $\vec{n}$)."], H_N5),
     vrai_faux(r"Dans un repère orthonormé, le vecteur $\vec{n}\left(1\,;\,2\,;\,3\right)$ est normal"
               r" au plan d'équation $x+2y+3z=4$.", True,
               [r"$x+2y+3z=4$ s'écrit $x+2y+3z-4=0$ : les **coefficients de $x$, $y$, $z$** donnent"
                r" le vecteur normal $\left(1\,;\,2\,;\,3\right)$. La constante $4$ n'y entre pas."],
               H_N5),
     vrai_faux(r"Dans un repère orthonormé, le vecteur $\left(a\,;\,b\,;\,d\right)$ est normal au"
               r" plan d'équation $ax+by+cz+d=0$.", False,
               [r"Un vecteur normal est $\left(a\,;\,b\,;\,c\right)$ : les coefficients de $x$, $y$"
                r" et $z$. La constante $d$ ne dit que la position du plan, pas sa direction."],
               H_N5)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    "Vrai ou faux : 2x − y + 3 = 0 est un plan, infinité d'équations, vecteur normal lu sur les"
    " coefficients, la constante n'en fait pas partie", cours=True, delay=45))

# N6 — méthodes, TSPE-367
H_N6 = r"Un plan est donné par un point et un vecteur normal."
EQ_Q = r"2x-y+z+5=0"
ajouter('N06-methode-equation-cartesienne-d-un-plan', modele(
    "Méthode : quelle démarche pour une équation cartésienne de plan ?", N_NOR, 'TSPE-367', 2,
    [choix(r"Dans un repère orthonormé, on connaît un point $A$ du plan $" + P + r"$ et un vecteur"
           r" normal $\vec{n}\left(a\,;\,b\,;\,c\right)$. Pour une équation cartésienne de $" + P
           + r"$, on…",
           r"écrit $ax+by+cz+d=0$, puis on trouve $d$ en remplaçant par les coordonnées de $A$.",
           [r"écrit $a\,x_A+b\,y_A+c\,z_A=0$.",
            r"écrit $x_A\,x+y_A\,y+z_A\,z+d=0$, puis on trouve $d$ avec $\vec{n}$.",
            r"écrit $\left(x-a\right)+\left(y-b\right)+\left(z-c\right)=0$."],
           [r"Les coefficients de $x$, $y$, $z$ sont ceux du **vecteur normal** ; le point $A$ sert"
            r" seulement à trouver $d$.",
            r"$a\,x_A+b\,y_A+c\,z_A=0$ n'a plus d'inconnue : ce n'est pas une équation du plan. Les"
            r" coordonnées de $A$ ne sont pas un vecteur normal."], H_N6),
     choix(r"Dans un repère orthonormé, on veut le plan passant par $A$ et parallèle au plan $Q$"
           r" d'équation $" + EQ_Q + r"$. On…",
           r"garde $2x-y+z$ et on trouve la nouvelle constante avec les coordonnées de $A$.",
           [r"garde l'équation $" + EQ_Q + r"$.",
            r"prend comme vecteur normal un vecteur orthogonal à $\left(2\,;\,-1\,;\,1\right)$.",
            r"prend $\left(x_A\,;\,y_A\,;\,z_A\right)$ comme vecteur normal."],
           [r"Deux plans parallèles ont le **même vecteur normal** $\left(2\,;\,-1\,;\,1\right)$ :"
            r" seule la constante change, et $A$ la donne.",
            r"Garder $" + EQ_Q + r"$, c'est garder le plan $Q$ lui-même, qui ne passe pas"
            r" forcément par $A$."], H_N6),
     choix(r"Pour une équation du plan médiateur du segment $\left[AB\right]$, on prend…",
           r"le vecteur normal $" + V('AB') + r"$ et le point $I$, milieu de $\left[AB\right]$.",
           [r"le vecteur normal $" + V('AB') + r"$ et le point $A$.",
            r"le vecteur normal $" + V('OI') + r"$ et le point $I$, milieu de $\left[AB\right]$.",
            r"le vecteur directeur $" + V('AB') + r"$ et le point $I$, milieu de $\left[AB\right]$."],
           [r"Le plan médiateur de $\left[AB\right]$ est **orthogonal** à $(AB)$ et passe par son"
            r" **milieu** $I$ : vecteur normal $" + V('AB') + r"$, point $I$.",
            r"Avec le point $A$, on aurait le plan orthogonal à $(AB)$ passant par $A$, pas le"
            r" plan médiateur."], H_N6),
     choix(r"Pour une équation du plan passant par $A$ et orthogonal à la droite $d$ donnée par une"
           r" représentation paramétrique, on prend…",
           r"un vecteur directeur de $d$ comme vecteur normal, et le point $A$.",
           [r"un vecteur directeur de $d$ comme vecteur directeur du plan, et le point $A$.",
            r"le point de $d$ obtenu pour $t=0$, et un vecteur directeur de $d$ comme vecteur"
            r" normal.",
            r"le point $A$, et $" + V('OA') + r"$ comme vecteur normal."],
           [r"Une droite orthogonale à un plan est dirigée par un **vecteur normal** du plan : le"
            r" vecteur directeur de $d$ (coefficients de $t$) est normal au plan cherché.",
            r"Le plan doit passer par $A$, pas par le point de $d$ obtenu pour $t=0$."], H_N6)],
    specs_choix(0, 'ax + by + cz + d = 0 puis d', ['sans inconnue', 'coordonnées de A',
                                                    'x − a'])
    + specs_choix(1, 'même normal, nouvelle constante', ['même équation', 'vecteur orthogonal',
                                                          'coordonnées de A'])
    + specs_choix(2, 'AB et milieu', ['point A', 'OI', 'vecteur directeur'])
    + specs_choix(3, 'vecteur directeur de d normal', ['directeur du plan', 'point de d',
                                                       'OA']),
    "Choisir la démarche : point et normal, plan parallèle, plan médiateur, plan orthogonal à une"
    " droite (pièges : point pris pour normal, même équation, point A au lieu du milieu, directeur"
    " pris pour directeur du plan)", delay=45))


# =============================================================================================
# Partie 2 — Bases et coordonnées (nœud « Espace »)
# =============================================================================================

# N7 — méthodes, TSPE-371
H_N7 = r"Une égalité de vecteurs donne trois équations, une par coordonnée."
ajouter('N07-methode-quel-systeme-ecrire', modele(
    "Méthode : quel système écrire pour une base ou des points coplanaires ?", N_ESP, 'TSPE-371',
    2,
    [choix(r"Pour savoir si $\vec{u}$, $\vec{v}$, $\vec{w}$ forment une base de l'espace, on résout…",
           r"$a\,\vec{u}+b\,\vec{v}+c\,\vec{w}=\vec{0}$ : c'est une base si $\left(0\,;\,0\,;\,0"
           r"\right)$ en est la seule solution.",
           [r"$a\,\vec{u}+b\,\vec{v}+c\,\vec{w}=\vec{0}$ : c'est une base s'il a une solution.",
            r"$\vec{u}\cdot\vec{v}=0$, $\vec{u}\cdot\vec{w}=0$ et $\vec{v}\cdot\vec{w}=0$.",
            r"$\vec{u}=a\,\vec{v}$ : c'est une base s'il n'a pas de solution."],
           [r"Trois vecteurs forment une base quand ils ne sont **pas coplanaires** : aucune"
            r" combinaison non nulle ne donne $\vec{0}$.",
            r"$\left(0\,;\,0\,;\,0\right)$ est **toujours** solution : en trouver une ne prouve rien."
            r" Une base n'a pas à être orthogonale, et $\vec{u}$ non colinéaire à $\vec{v}$ ne suffit"
            r" pas : $\vec{w}$ peut être dans leur plan."], H_N7),
     choix(r"$\left(\vec{u},\vec{v},\vec{w}\right)$ est une base de l'espace. Pour trouver les"
           r" coordonnées du vecteur $\vec{t}$ dans cette base, on résout…",
           r"$a\,\vec{u}+b\,\vec{v}+c\,\vec{w}=\vec{t}$ : $\left(a\,;\,b\,;\,c\right)$ sont les"
           r" coordonnées cherchées.",
           [r"$a\,\vec{u}+b\,\vec{v}+c\,\vec{w}=\vec{0}$.",
            r"$\vec{t}=a\,\vec{u}$.",
            r"$\vec{t}\cdot\vec{u}=a$, $\vec{t}\cdot\vec{v}=b$, $\vec{t}\cdot\vec{w}=c$."],
           [r"Les coordonnées de $\vec{t}$ dans la base sont les **coefficients** qui l'écrivent :"
            r" $\vec{t}=a\,\vec{u}+b\,\vec{v}+c\,\vec{w}$.",
            r"Les produits scalaires ne donnent ces coefficients que dans une base **orthonormée**,"
            r" ce qu'on ne sait pas ici."], H_N7),
     choix(r"$A$, $B$, $C$ ne sont pas alignés. Pour savoir si $D$ est dans le plan $(ABC)$, on"
           r" résout…",
           r"$" + V('AD') + r"=a\," + V('AB') + r"+b\," + V('AC') + r"$ : $D\in(ABC)$ s'il a une"
           r" solution.",
           [r"$" + V('AB') + r"\cdot" + V('AC') + r"=0$.",
            r"$" + V('AD') + r"=a\," + V('AB') + r"$ : $D\in(ABC)$ s'il a une solution.",
            r"$a\," + V('AB') + r"+b\," + V('AC') + r"+c\," + V('AD') + r"=\vec{0}$ : $D\in(ABC)$"
            r" si seule $\left(0\,;\,0\,;\,0\right)$ est solution."],
           [r"$D\in(ABC)$ si et seulement si $" + V('AD') + r"$ s'écrit avec $" + V('AB')
            + r"$ et $" + V('AC') + r"$ : deux inconnues, trois équations.",
            r"$" + V('AD') + r"=a\," + V('AB') + r"$ dirait que $D$ est sur $(AB)$. La seule"
            r" solution nulle dirait au contraire que les quatre points ne sont **pas**"
            r" coplanaires."], H_N7)],
    specs_choix(0, 'seule solution nulle', ['une solution', 'orthogonaux', 'non colinéaires'])
    + specs_choix(1, 'au + bv + cw = t', ['= 0', 't = au', 'produits scalaires'])
    + specs_choix(2, 'AD = aAB + bAC', ['AB·AC = 0', 'AD = aAB', 'seule solution nulle']),
    "Choisir le système : base de l'espace, coordonnées dans une base, quatre points coplanaires"
    " (pièges : la solution nulle existe toujours, base supposée orthonormée, une seule direction)",
    delay=45))


# =============================================================================================
# Partie 2 — Positions relatives et intersections (nœud « positions relatives et intersections »)
# =============================================================================================

# N8 — carte, TSPE-568
VERSO_N8 = [
    r"**Droite et plan** : on remplace $x$, $y$, $z$ par la représentation paramétrique de la"
    r" droite dans l'équation du plan, et on résout en $t$.",
    r"Une solution $t$ : la droite **coupe** le plan en un point. Une équation **toujours vraie**"
    r" ($0=0$) : la droite est **contenue** dans le plan. **Aucune** solution ($0=3$) : la droite"
    r" est **strictement parallèle** au plan.",
    r"**Deux plans** : vecteurs normaux colinéaires → plans **parallèles** (confondus ou"
    r" strictement parallèles) ; sinon ils sont **sécants** selon une droite, et le système de leurs"
    r" deux équations a une infinité de solutions qui dépendent d'un paramètre.",
    r"**Deux droites** : on résout le système en $t$ et $s$ ; une solution → sécantes, aucune avec"
    r" des vecteurs directeurs non colinéaires → **non coplanaires**."]
ajouter('N08-cours-carte-intersections-et-systemes', modele(
    "Cours : intersections dans l'espace et solutions d'un système", N_POS, 'TSPE-568', 1,
    [carte_v("Comment trouve-t-on l'intersection d'une droite et d'un plan ? Que disent les"
             " solutions de l'équation obtenue ?", VERSO_N8,
             r"On remplace, puis on résout en $t$ : une, aucune, ou une infinité de solutions."),
     carte_v("Quelles positions relatives peuvent avoir deux plans de l'espace ? Que donne le"
             " système de leurs équations ?", VERSO_N8,
             'Regarde les vecteurs normaux.')],
    [], "Carte de cours : intersection droite-plan par substitution, sens des solutions (un point,"
    " contenue, parallèle), deux plans, deux droites", cours=True, carte=True))

# N9 — vrai ou faux, TSPE-568
H_N9 = "Pense aux faces et aux arêtes d'un cube."
ajouter('N09-cours-vrai-faux-positions-relatives', modele(
    "Cours : vrai ou faux sur les intersections de droites et de plans", N_POS, 'TSPE-568', 1,
    [vrai_faux("Deux plans de l'espace qui ne sont pas parallèles se coupent selon une droite.",
               True,
               [r"Leurs vecteurs normaux ne sont pas colinéaires : le système de leurs deux"
                r" équations a une infinité de solutions, qui dépendent d'un paramètre, et forment"
                r" une **droite**. Dans un cube, deux faces voisines se coupent selon une arête."],
               H_N9),
     vrai_faux("Deux plans de l'espace peuvent se couper en un seul point.", False,
               [r"Deux plans sont parallèles (confondus ou sans point commun) ou sécants selon une"
                r" **droite** : jamais en un seul point.",
                r"Deux équations à trois inconnues ne peuvent pas avoir une seule solution."], H_N9),
     vrai_faux(r"On remplace la représentation paramétrique d'une droite $d$ dans l'équation d'un"
               r" plan $" + P + r"$ et on obtient $0=3$. Alors $d$ est strictement parallèle à $"
               + P + r"$.", True,
               [r"$0=3$ n'a **aucune** solution $t$ : $d$ et $" + P + r"$ n'ont aucun point commun,"
                r" donc $d$ est strictement parallèle à $" + P + r"$. Avec $0=0$, $d$ serait"
                r" contenue dans $" + P + r"$."], H_N9),
     vrai_faux("Deux droites de l'espace qui ne sont pas parallèles sont sécantes.", False,
               [r"Dans l'espace, deux droites non parallèles peuvent n'avoir aucun point commun :"
                r" elles sont **non coplanaires**.",
                r"Dans un cube $ABCDEFGH$, $(AB)$ et $(CG)$ ne sont ni parallèles ni sécantes."],
               H_N9)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    "Vrai ou faux : deux plans sécants selon une droite, jamais en un point, 0 = 3 → strictement"
    " parallèles, droites non coplanaires", cours=True, delay=45))

# N10 — méthodes, TSPE-567
H_N10 = "Compare d'abord les directions : vecteurs directeurs, vecteurs normaux."
ajouter('N10-methode-positions-relatives', modele(
    "Méthode : quelle démarche pour une position relative ou une intersection ?", N_POS,
    'TSPE-567', 2,
    [choix(r"La droite $d$ a pour vecteur directeur $\vec{u}$ et le plan $" + P + r"$ pour vecteur"
           r" normal $\vec{n}$. Pour leur position relative, on…",
           r"calcule $\vec{u}\cdot\vec{n}$ ; s'il est nul, $d$ est parallèle à $" + P + r"$, et on"
           r" regarde si un point de $d$ est dans $" + P + r"$.",
           [r"calcule $\vec{u}\cdot\vec{n}$ ; s'il est nul, $d$ est orthogonale à $" + P + r"$.",
            r"regarde si $\vec{u}$ et $\vec{n}$ sont colinéaires : sinon, $d$ est parallèle à $" + P
            + r"$.",
            r"cherche si le point de $d$ obtenu pour $t=0$ est dans $" + P + r"$ : sinon, $d$"
            r" coupe $" + P + r"$."],
           [r"$\vec{u}\cdot\vec{n}=0$ : $\vec{u}$ est orthogonal au vecteur normal, donc $d$ est"
            r" **parallèle** au plan (contenue si un de ses points est dans $" + P + r"$).",
            r"$\vec{u}\cdot\vec{n}\neq0$ : $d$ coupe $" + P + r"$ en un point. $\vec{u}$ colinéaire"
            r" à $\vec{n}$ voudrait dire $d$ **orthogonale** à $" + P + r"$."], H_N10),
     choix(r"Pour la position relative de deux droites $d$ et $d'$ données par des représentations"
           r" paramétriques (paramètres $t$ et $s$), on…",
           r"regarde si leurs vecteurs directeurs sont colinéaires ; sinon, on résout le système"
           r" en $t$ et $s$ : une solution, elles sont sécantes ; aucune, non coplanaires.",
           [r"conclut qu'elles sont sécantes dès que leurs vecteurs directeurs ne sont pas"
            r" colinéaires.",
            r"calcule le produit scalaire des vecteurs directeurs : s'il est nul, elles sont"
            r" parallèles.",
            r"résout deux des trois équations en $t$ et $s$ : une solution, elles sont sécantes."],
           [r"Dans l'espace, deux droites non parallèles peuvent être **non coplanaires** : il faut"
            r" chercher un point commun.",
            r"Le couple $\left(t\,;\,s\right)$ trouvé avec deux équations doit vérifier la"
            r" **troisième**, sinon les droites n'ont pas de point commun."], H_N10),
     choix(r"Pour la position relative de deux plans donnés par leurs équations cartésiennes, on…",
           r"regarde si leurs vecteurs normaux sont colinéaires : oui, ils sont parallèles"
           r" (confondus s'ils ont un point commun) ; non, ils sont sécants selon une droite.",
           [r"regarde si leurs vecteurs normaux sont orthogonaux : oui, ils sont parallèles.",
            r"regarde si leurs vecteurs normaux sont colinéaires : non, ils se coupent en un point.",
            r"compare seulement les constantes $d$ des deux équations."],
           [r"Les vecteurs normaux donnent la direction des plans : **colinéaires** ↔ plans"
            r" **parallèles**.",
            r"Deux plans non parallèles se coupent selon une **droite**, jamais en un point."
            r" Des vecteurs normaux orthogonaux donnent des plans **perpendiculaires**."], H_N10),
     choix(r"Pour les coordonnées du point d'intersection de la droite $d$ (représentation"
           r" paramétrique) et du plan $" + P + r"$ (équation cartésienne), on…",
           r"remplace $x$, $y$, $z$ par la représentation de $d$ dans l'équation de $" + P
           + r"$, on résout en $t$, puis on remplace $t$ dans la représentation.",
           [r"résout l'équation de $" + P + r"$ en $x$, puis on remplace dans $d$.",
            r"égale les coefficients de $t$ aux coefficients de l'équation de $" + P + r"$.",
            r"prend $t=0$ dans la représentation de $d$."],
           [r"Le point cherché est sur $d$ (il a la forme donnée par la représentation) **et** sur"
            r" $" + P + r"$ (il vérifie l'équation) : une équation en $t$.",
            r"$t=0$ ne donne qu'un point de $d$, qui n'a aucune raison d'être dans $" + P + r"$."],
           H_N10)],
    specs_choix(0, 'u·n puis un point', ['orthogonale', 'colinéaires → parallèle', 't = 0'])
    + specs_choix(1, 'colinéaires puis système', ['non colinéaires → sécantes',
                                                  'produit scalaire', 'deux équations'])
    + specs_choix(2, 'normaux colinéaires', ['orthogonaux', 'un point', 'constantes'])
    + specs_choix(3, 'remplacer puis résoudre', ['résoudre en x', 'coefficients', 't = 0']),
    "Choisir la démarche : droite et plan par u·n, deux droites, deux plans, point d'intersection"
    " (pièges : orthogonale ↔ parallèle, droites non coplanaires, troisième équation oubliée, t = 0)",
    delay=45))


# =============================================================================================
# Partie 2 — Projeté orthogonal en coordonnées (nœud « projeté orthogonal »)
# =============================================================================================

# N11 — ranger les étapes, TSPE-369 (ordres affichés relevés par ranger-attendus.ts)
ORDRES = {'N11-0': ['3', '0', '1', '2'], 'N11-1': ['3', '0', '1', '2']}
ajouter('N11-methode-etapes-projete-en-coordonnees', modele(
    "Méthode : les étapes du calcul des coordonnées d'un projeté orthogonal", N_PROJ, 'TSPE-369', 2,
    [ranger(r"Dans un repère orthonormé, on connaît un point $M$ et le plan $" + P + r"$ d'équation"
            r" $ax+by+cz+d=0$. On veut les coordonnées du projeté orthogonal $H$ de $M$ sur $" + P
            + r"$. Remets les étapes dans l'ordre.",
            [r"Écrire une représentation paramétrique de la droite $\Delta$ passant par $M$ et de"
             r" vecteur directeur $\vec{n}\left(a\,;\,b\,;\,c\right)$.",
             r"Remplacer $x$, $y$, $z$ par cette représentation dans l'équation de $" + P + r"$.",
             r"Résoudre l'équation obtenue, d'inconnue $t$.",
             r"Remplacer $t$ dans la représentation de $\Delta$ : on obtient $H$."],
            [r"$H$ est le point d'intersection de $" + P + r"$ et de la droite $\Delta$ passant par"
             r" $M$ et orthogonale à $" + P + r"$, dirigée par le vecteur normal $\vec{n}$.",
             r"On écrit $\Delta$, on remplace dans l'équation du plan, on trouve $t$, puis $H$."],
            r"Commence par la droite qui passe par $M$ et qui est orthogonale au plan."),
     ranger(r"Dans un repère orthonormé, on connaît un point $M$ et la droite $d$ passant par"
            r" $A\left(x_A\,;\,y_A\,;\,z_A\right)$ et de vecteur directeur $\vec{u}\left(a\,;\,b\,;"
            r"\,c\right)$. On veut les coordonnées du projeté orthogonal $H$ de $M$ sur $d$. Remets"
            r" les étapes dans l'ordre.",
            [r"Écrire que $H$ est sur $d$ : $H\left(x_A+a\,t\,;\,y_A+b\,t\,;\,z_A+c\,t\right)$.",
             r"Exprimer les coordonnées de $" + V('MH') + r"$ en fonction de $t$.",
             r"Écrire $" + V('MH') + r"\cdot\vec{u}=0$ et résoudre cette équation d'inconnue $t$.",
             r"Remplacer $t$ : on obtient les coordonnées de $H$."],
            [r"$H$ est le point de $d$ tel que $" + V('MH') + r"$ est orthogonal à $d$ : d'abord sa"
             r" forme ($H$ est sur $d$), puis la condition $" + V('MH') + r"\cdot\vec{u}=0$, qui"
             r" donne $t$."],
            r"Commence par écrire que $H$ est sur la droite.")],
    specs_ranger(0, ORDRES['N11-0']) + specs_ranger(1, ORDRES['N11-1']),
    "Étapes à ranger : coordonnées du projeté orthogonal d'un point sur un plan (droite dirigée par"
    " le vecteur normal), sur une droite (MH·u = 0)", delay=60))


# =============================================================================================
# Partie 2 — Configurations dans un solide (problèmes)
# =============================================================================================

def frac(q):
    """LaTeX d'un rationnel."""
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    signe = '-' if q < 0 else ''
    return signe + r'\frac{' + str(abs(q.numerator)) + '}{' + str(q.denominator) + '}'


def racine(q):
    """LaTeX de √q pour un rationnel q ≥ 0, simplifié : k√m / n."""
    q = Fr(q)
    num, den = q.numerator * q.denominator, q.denominator
    k, m = 1, num
    for f in range(2, int(math.isqrt(num)) + 1):
        while m % (f * f) == 0:
            m //= f * f
            k *= f
    g = math.gcd(k, den)
    k, den = k // g, den // g
    haut = ('' if k == 1 and m != 1 else str(k)) + (r'\sqrt{' + str(m) + '}' if m != 1 else '')
    return haut if den == 1 else r'\frac{' + haut + '}{' + str(den) + '}'


def cases_distinctes(juste, erreurs):
    """Garde les erreurs différentes de la bonne réponse et entre elles (valeurs comparées)."""
    vues, gardees = {juste}, []
    for valeur, latex, message, label in erreurs:
        if valeur in vues:
            continue
        vues.add(valeur)
        gardees.append((latex, message, label))
    return gardees


def blank_fixe(attendue, erreurs):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = [erreur(l, m, lab) for (l, m, lab) in erreurs]
    return c


def specs_cases(vi, justes, par_case, choix_faux=()):
    """Une spec juste, une spec par erreur prévue (message attendu), une par mauvais choix."""
    out = [spec('Réponses justes', vi, justes, 'correct')]
    for i, errs in par_case.items():
        for (latex, msg, label) in errs:
            answers = list(justes)
            answers[i] = latex
            out.append(spec('Erreur : ' + label + ' (case ' + str(i + 1) + ')', vi, answers,
                            'incorrect', None, msg))
    for i, k, label in choix_faux:
        answers = list(justes)
        answers[i] = str(k)
        out.append(spec('Erreur : ' + label, vi, answers, 'incorrect'))
    return out


# N12 — cube : (EC) et le plan (BDG), TSPE-567
# E(0;0;1), C(1;1;0) : EC(1;1;−1), (EC) : x = t, y = t, z = 1 − t ; (BDG) : x + y − z − 1 = 0.
# t + t − (1 − t) − 1 = 0 ⇔ 3t − 2 = 0 ⇔ t = 2/3 ; K(2/3 ; 2/3 ; 1/3).
CUBE = '$ABCDEFGH$ est un cube (face $ABCD$ en bas, $E$ au-dessus de $A$).\n\n'
SOLIDE_N12 = ('```solide\nforme: cube 4\nsommets: A B C D E F G H\ndroites: (EC)\nplans: (BDG)\n'
              '```\n\n')
Q3 = r"\left(?\,;\,?\,;\,?\right)"
M_SENS = r"Ce sont les coordonnées de $" + V('CE') + r"$ : arrivée moins départ, $C$ moins $E$."
M_C_D = r"$C$ est au fond à droite : $C\left(1\,;\,1\,;\,0\right)$ ; son abscisse est $1$."
M_C_B = r"$C$ est au fond à droite : $C\left(1\,;\,1\,;\,0\right)$ ; son ordonnée est $1$."
M_E_A = r"$E$ est au-dessus de $A$ : $E\left(0\,;\,0\,;\,1\right)$, sa cote est $1$."
M_T_PAR = (r"Attention au signe devant la parenthèse : $-\left(1-t\right)=-1+t$.")
M_T_D = r"N'oublie pas la constante $-1$ de l'équation du plan."
M_T_SIGNE = r"Vérifie ta résolution : $3 t - 2 = 0$ donne $3 t = 2$."
M_K_T = (r"Remplace $t$ par la valeur trouvée dans la représentation de $\left( EC \right)$ : $x = t$,"
         r" $y = t$, $z = 1 - t$.")
M_K_Z = r"La cote d'un point de $\left( EC \right)$ est $z = 1 - t$, pas $1 + t$."
T_N12 = Fr(2, 3)
ERR_N12 = {
    0: cases_distinctes(1, [(-1, '-1', M_SENS, 'Sens inverse'), (0, '0', M_C_D, 'C pris pour D')]),
    1: cases_distinctes(1, [(-1, '-1', M_SENS, 'Sens inverse'), (0, '0', M_C_B, 'C pris pour B')]),
    2: cases_distinctes(-1, [(1, '1', M_SENS, 'Sens inverse'), (0, '0', M_E_A, 'E pris pour A')]),
    4: cases_distinctes(T_N12, [(Fr(2), '2', M_T_PAR, 'Parenthèse'),
                                (Fr(1, 3), frac(Fr(1, 3)), M_T_D, 'Constante oubliée'),
                                (Fr(-2, 3), frac(Fr(-2, 3)), M_T_SIGNE, 'Signe')]),
    5: cases_distinctes(T_N12, [(Fr(1, 3), frac(Fr(1, 3)), M_K_T, 'Mauvais t'),
                                (Fr(2), '2', M_K_T, 'Mauvais t (2)'),
                                (Fr(-2, 3), frac(Fr(-2, 3)), M_K_T, 'Mauvais t (signe)')]),
    6: cases_distinctes(T_N12, [(Fr(1, 3), frac(Fr(1, 3)), M_K_T, 'Mauvais t'),
                                (Fr(2), '2', M_K_T, 'Mauvais t (2)'),
                                (Fr(-2, 3), frac(Fr(-2, 3)), M_K_T, 'Mauvais t (signe)')]),
    7: cases_distinctes(1 - T_N12, [(Fr(2, 3), frac(Fr(2, 3)), M_K_T, 'Mauvais t'),
                                    (Fr(5, 3), frac(Fr(5, 3)), M_K_Z, 'z = 1 + t'),
                                    (Fr(-1), '-1', M_K_T, 'Mauvais t (2)')])}
ATT_N12 = ['1', '1', '-1', '0', frac(T_N12), frac(T_N12), frac(T_N12), frac(1 - T_N12)]
BON_N12 = r"Les points $B$, $D$ et $G$, non alignés, vérifient l'équation."
FAUX_N12 = [r"Le point $B$ vérifie l'équation.",
            r"Le vecteur $\left(1\,;\,1\,;\,-1\right)$ dirige la droite $(EC)$.",
            r"Les points $B$, $D$ et $G$ ont la même cote."]
ENONCE_N12 = (
    CUBE + SOLIDE_N12
    + r"On se place dans le repère $\left(A\,;\," + V('AB') + ',' + V('AD') + ',' + V('AE')
    + r"\right)$." + '\n\n'
    + r"Coordonnées de $" + V('EC') + r"$ : $" + V('EC') + Q3 + '$\n\n'
    + r"On en déduit une représentation paramétrique de $(EC)$ : $" + systeme('x=t', 'y=t', 'z=1-t')
    + r"$ ($t\in\mathbb{R}$)." + '\n\n'
    + r"Pourquoi le plan $(BDG)$ a-t-il pour équation $x+y-z-1=0$ ?" + '\n\n```choix\n- '
    + BON_N12 + ''.join('\n- ' + f for f in FAUX_N12) + '\n```\n\n'
    + r"La droite $(EC)$ coupe le plan $(BDG)$ au point $K$ de paramètre $t=?$" + '\n\n'
    + r"Coordonnées de $K$ : $K" + Q3 + '$')
STEPS_N12 = [
    r"$E\left(0\,;\,0\,;\,1\right)$ et $C\left(1\,;\,1\,;\,0\right)$, donc $" + V('EC') + PRIM
    + r"{\left(1\,;\,1\,;\,-1\right)}$ (arrivée moins départ).",
    r"$B\left(1\,;\,0\,;\,0\right)$ : $1+0-0-1=0$ ; $D\left(0\,;\,1\,;\,0\right)$ : $0+1-0-1=0$ ;"
    r" $G\left(1\,;\,1\,;\,1\right)$ : $1+1-1-1=0$. Trois points non alignés suffisent ; un seul"
    r" point ne fixe pas le plan.",
    r"On remplace : $t+t-\left(1-t\right)-1=0$, soit $3t-2=0$, donc $t=" + PRIM + r"{\frac{2}{3}}$.",
    r"$K\left(" + PRIM + r"{\frac{2}{3}}\,;\," + PRIM + r"{\frac{2}{3}}\,;\," + PRIM
    + r"{\frac{1}{3}}\right)$.",
    r"Remarque : $" + V('EC') + r"\left(1\,;\,1\,;\,-1\right)$ est aussi un vecteur normal à"
    r" $(BDG)$ : la droite $(EC)$ est orthogonale au plan $(BDG)$, et $K$ est le projeté orthogonal"
    r" de $E$ sur ce plan."]
ajouter('N12-probleme-cube-droite-ec-et-plan-bdg', modele(
    "Problème : intersection de la diagonale (EC) du cube et du plan (BDG)", N_POS, 'TSPE-567', 3,
    [{'statement': ENONCE_N12, 'variables': [], 'conditions': [],
      'blanks': [blank_fixe(ATT_N12[i], ERR_N12.get(i)) for i in range(8)],
      'correction': {'steps': STEPS_N12},
      'hint': r"Écris d'abord les coordonnées des sommets ; pour l'intersection, remplace $x$, $y$,"
              r" $z$ dans l'équation du plan."}],
    specs_cases(0, ATT_N12, ERR_N12, [(3, 1, 'un seul point'), (3, 2, 'vecteur directeur'),
                                      (3, 3, 'même cote')]),
    "Cube, repère (A ; AB, AD, AE) : coordonnées de EC, équation de (BDG) justifiée, intersection de"
    " (EC) et (BDG) (pièges : sens du vecteur, sommet mal lu, signe devant la parenthèse, constante"
    " oubliée)", delay=240))


# N13 — tétraèdre OABC, TSPE-369
# A(a;0;0), B(0;b;0), C(0;0;c), vecteur normal donné n(p;q;r) proportionnel à (bc ; ac ; ab).
# (ABC) : px + qy + rz + d = 0, d = −p·a ; H = t·n avec t = −d / ‖n‖² ; OH = |d| / ‖n‖.
TETRAS = [(2, 3, 6, (3, 2, 1)), (1, 2, 2, (2, 1, 1)), (4, 4, 2, (1, 1, 2))]
M_D_SIGNE = r"Le point $A$ vérifie l'équation : remplace par ses coordonnées et isole $d$ avec soin."
M_D_COEF = r"En remplaçant par $A$, le coefficient de $x$ multiplie l'abscisse de $A$."
M_D_UN = (r"Ici l'équation doit avoir les coefficients du vecteur normal donné : $d$ se trouve en"
          r" remplaçant par un point du plan.")
M_T_SIGNE = r"Vérifie le signe : $H$ est du côté du plan, et $t\,\|\vec{n}\|^2=-d$."
M_T_SOMME = (r"En remplaçant les coordonnées de $H$ dans l'équation, le coefficient de $t$ est la somme"
             r" des carrés des coordonnées de $\vec{n}$, pas leur somme.")
M_T_DIV = r"Il reste à diviser par le coefficient de $t$."
M_OH_CARRE = r"C'est $OH^2$ : il reste à prendre la racine carrée."
M_OH_T = r"$OH=\|t\,\vec{n}\|=|t|\times\|\vec{n}\|$ : il manque la norme de $\vec{n}$."
M_OH_OA = r"C'est la distance $OA$ : $A$ est dans le plan, mais ce n'est pas le point le plus proche de $O$."


def n13(a, b, c, n):
    p, q, r = n
    d = -p * a
    s = p * p + q * q + r * r
    t = Fr(-d, s)
    oh2 = Fr(d * d, s)
    err = {
        0: cases_distinctes(Fr(d), [(Fr(-d), str(-d), M_D_SIGNE, 'Signe'),
                                     (Fr(-a), str(-a), M_D_COEF, 'Coefficient oublié'),
                                     (Fr(-1), '-1', M_D_UN, 'Équation x/a + y/b + z/c = 1')]),
        1: cases_distinctes(t, [(-t, frac(-t), M_T_SIGNE, 'Signe'),
                                (Fr(-d, p + q + r), frac(Fr(-d, p + q + r)), M_T_SOMME,
                                 'Somme des coefficients'),
                                (Fr(-d), str(-d), M_T_DIV, 'Division oubliée')]),
        2: cases_distinctes(('r', oh2), [(('r', oh2 * oh2), frac(oh2), M_OH_CARRE, 'OH²'),
                                         (('r', t * t), frac(t), M_OH_T, 'Norme oubliée'),
                                         (('r', Fr(a * a)), str(a), M_OH_OA, 'Distance OA')])}
    justes = [str(d), frac(t), racine(oh2)]
    nv = r"\vec{n}\left(" + str(p) + r"\,;\," + str(q) + r"\,;\," + str(r) + r"\right)"
    eq = (f"{p if p != 1 else ''}x+{q if q != 1 else ''}y+{r if r != 1 else ''}z")
    enonce = (
        r"Dans un repère orthonormé $\left(O\,;\,\vec{\imath},\vec{\jmath},\vec{k}\right)$, on donne"
        r" $A\left(" + str(a) + r"\,;\,0\,;\,0\right)$, $B\left(0\,;\," + str(b) + r"\,;\,0\right)$ et"
        r" $C\left(0\,;\,0\,;\," + str(c) + r"\right)$. On admet que $" + nv + r"$ est normal au plan"
        r" $(ABC)$." + '\n\n'
        + r"Le plan $(ABC)$ a une équation $" + eq + r"+d=0$ avec $d=?$" + '\n\n'
        + r"Le projeté orthogonal $H$ de $O$ sur $(ABC)$ vérifie $" + V('OH') + r"=t\," + r"\vec{n}"
        + r"$ avec $t=?$" + '\n\n'
        + r"Distance du point $O$ au plan $(ABC)$, valeur exacte : $OH=?$")
    steps = [
        r"$A$ est dans le plan : $" + str(p) + r"\times" + str(a) + r"+d=0$, donc $d=" + PRIM + '{'
        + str(d) + '}$.',
        r"$H\left(" + str(p) + r"t\,;\," + str(q) + r"t\,;\," + str(r) + r"t\right)$ est dans le plan :"
        r" $" + str(s) + r"\,t" + str(d) + r"=0$, donc $t=" + PRIM + '{' + frac(t) + '}$.',
        r"$OH=|t|\times\|\vec{n}\|=" + frac(t) + r"\times\sqrt{" + str(s) + r"}=" + PRIM + '{'
        + racine(oh2) + '}$.']
    return enonce, steps, justes, err


VARIATIONS_N13, SPECS_N13 = [], []
for vi, (a, b, c, n) in enumerate(TETRAS):
    enonce, steps, justes, err = n13(a, b, c, n)
    VARIATIONS_N13.append({
        'statement': enonce, 'variables': [], 'conditions': [],
        'blanks': [blank_fixe(justes[i], err[i]) for i in range(3)],
        'correction': {'steps': steps},
        'hint': r"Le projeté $H$ est sur la droite passant par $O$ et dirigée par $\vec{n}$ :"
                r" remplace ses coordonnées dans l'équation du plan."})
    SPECS_N13 += specs_cases(vi, justes, err)
ajouter('N13-probleme-tetraedre-distance-de-o-au-plan-abc', modele(
    "Problème : distance du sommet O au plan (ABC) d'un tétraèdre trirectangle", N_PROJ, 'TSPE-369',
    3, VARIATIONS_N13, SPECS_N13,
    "Tétraèdre OABC trirectangle en O, vecteur normal donné : constante de l'équation de (ABC),"
    " paramètre du projeté H de O, distance OH (pièges : signe de d, somme des coefficients au lieu"
    " des carrés, OH², norme de n oubliée)", delay=240))


# ---------------------------------------------------------------------------------------------
# Écriture
# ---------------------------------------------------------------------------------------------


def sauts(x):
    """« \\n\\n » littéral d'une chaîne brute → saut de ligne (jamais un « \\n » seul : \\neq)."""
    if isinstance(x, str):
        return x.replace('\\n\\n', '\n\n')
    if isinstance(x, list):
        return [sauts(y) for y in x]
    if isinstance(x, dict):
        return {k: sauts(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sauts(m)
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

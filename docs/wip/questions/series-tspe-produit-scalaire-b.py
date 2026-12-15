"""Écrit les modèles N16 à N23 du chantier series-tspe-produit-scalaire (Terminale spécialité,
« Mesurer l'espace : le produit scalaire ») dans scripts/questions/tspe-series-produit-scalaire/.

Phase 0 validée par David le 2026-12-14 : docs/archive/wip/series-tspe-produit-scalaire-progress.md, section
« Lot des modèles : phase 0 », Partie 3 (projeté orthogonal, distances et angles). N01 à N15 sont écrits
par un autre générateur (series-tspe-produit-scalaire-a.py), dans le même dossier.

Formes (briques du lot series-tspe-vecteurs) :
- N16 : carte de cours (`courseCard`), modèle à part ; N17 : question de cours (`courseQuestion`), choix.
- N18 : étapes à ranger (`signe: aucun`, ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- N19 : cases (t, puis la distance) ; plan donné par un point et un vecteur normal, jamais d'équation.
- N20 : choix sur la figure du cube (bloc ```solide) ; N21 : choix de la démarche, sans calcul.
- N22, N23 : Problèmes sur le cube d'arête a tirée (cases, et un choix de conclusion pour N22).
Un coup de pouce par variation, qui ne donne pas la réponse. Hors chapitre : équation cartésienne,
représentation paramétrique, équation de sphère (ch. 10).

Cube ABCDEFGH : ABCD en bas (A devant à gauche, B devant à droite, C au fond à droite, D au fond à
gauche), EFGH au-dessus (E sur A). Repère orthonormé (A ; AB/a, AD/a, AE/a) : A(0;0;0) B(a;0;0) C(a;a;0)
D(0;a;0) E(0;0;a) F(a;0;a) G(a;a;a) H(0;a;a).

Pas de « \\' » dans les chaînes brutes (la barre resterait) : apostrophes dans des chaînes r"…" ou
ordinaires. Les « \\n\\n » littéraux d'une chaîne brute sont changés en sauts de ligne à l'écriture.

Usage : python3 docs/wip/questions/series-tspe-produit-scalaire-b.py scripts/questions/tspe-series-produit-scalaire
"""
import json
import os
import sys

DOSSIER = sys.argv[1]


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-tspe-vecteurs)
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
           carte=False, delay=30, shared=None):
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
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, figure='', pieges=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0). `pieges` : un
    (message, label) par mauvaise option, dans l'ordre de `autres` ; erreur prévue d'indice k+1
    (choice-from-errors.ts, `expectedErrorOfChoice`)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    blank = {'expectedAnswer': '0'}
    if pieges:
        assert len(pieges) == len(autres)
        blank['expectedErrors'] = [erreur(str(k), m, l) for k, (m, l) in enumerate(pieges, start=1)]
    return {'statement': figure + enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [blank], 'correction': {'steps': steps}, 'hint': hint}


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


def specs_choix(vi, juste, erreurs, pieges=None):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        message = pieges[k - 1][0] if pieges else None
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', None, message))
    return out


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


N_OD = "Géométrie > Orthogonalité et distances dans l'espace"
N_PROJ = N_OD + ' > projeté orthogonal'
N_ANG = N_OD + ' > angles'
N_ORTH = N_OD + ' > orthogonalité de droites et plans'

PRIM = r'\textcolor{{{color:primary.0}}}'


def V(xy):
    """Vecteur nommé par deux points : V('AB') → \\overrightarrow{AB}."""
    return r'\overrightarrow{' + xy + '}'


def col(*xs):
    """Coordonnées d'un vecteur en colonne."""
    return r'\begin{pmatrix}' + r'\\'.join(xs) + r'\end{pmatrix}'


def coord(*xs):
    return r'\left(' + r'\,;\,'.join(xs) + r'\right)'


def vert(x):
    return '$' + PRIM + '{ ' + x + ' }$'


CUBE = '$ABCDEFGH$ est un cube (face $ABCD$ en bas, $E$ au-dessus de $A$).\n\n'


def cube(*lignes):
    return ('```solide\nforme: cube 4\nsommets: A B C D E F G H\n' + ''.join(l + '\n' for l in lignes)
            + '```\n\n')


P = r'\mathcal{P}'


# =============================================================================================
# N16 — carte de cours, TSPE-350 (projeté orthogonal)
# =============================================================================================

VERSO_N16 = [
    r"Le **projeté orthogonal** de $M$ sur une droite $d$ de vecteur directeur $\vec{u}$ est le point"
    r" $H$ de $d$ tel que $" + V('MH') + r"$ soit orthogonal à $d$ : $H\in d$ et $" + V('MH')
    + r"\cdot\vec{u}=0$.",
    r"Le projeté orthogonal de $M$ sur un plan $" + P + r"$ est le point $H$ de $" + P + r"$ tel que $"
    + V('MH') + r"$ soit normal à $" + P + r"$ : colinéaire à un vecteur normal $\vec{n}$, ou"
    r" orthogonal à **deux** vecteurs non colinéaires de $" + P + "$.",
    r"$H$ est le point de $d$ (de $" + P + r"$) **le plus proche** de $M$ : pour tout point $A$ de $"
    + P + r"$, le triangle $MHA$ est rectangle en $H$, donc $MA^2=MH^2+HA^2\geqslant MH^2$.",
    r"La **distance** de $M$ à $d$ (à $" + P + r"$) est la longueur $MH$. Elle est nulle si et"
    r" seulement si $M$ est sur $d$ (sur $" + P + "$)."]
ajouter('N16-cours-carte-projete-orthogonal-et-distance', modele(
    "Cours : projeté orthogonal sur une droite, sur un plan, et distance", N_PROJ, 'TSPE-350', 1,
    [carte_v(r"Qu'est-ce que le projeté orthogonal d'un point $M$ sur une droite $d$ ? sur un plan $"
             + P + "$ ?", VERSO_N16, "Le vecteur qui va de $M$ à son projeté est orthogonal à la"
             " droite, ou au plan."),
     carte_v(r"Qu'appelle-t-on la distance d'un point $M$ à un plan $" + P + r"$ ? Pourquoi le projeté"
             r" orthogonal $H$ de $M$ est-il le point de $" + P + "$ le plus proche de $M$ ?", VERSO_N16,
             "Pense au théorème de Pythagore dans un triangle rectangle en $H$.")],
    [], "Carte de cours : projeté orthogonal d'un point sur une droite, sur un plan ; point le plus"
    " proche ; distance d'un point à une droite, à un plan", cours=True, carte=True))


# =============================================================================================
# N17 — choix de cours, TSPE-561
# =============================================================================================

H_N17 = "Le projeté appartient à la droite (au plan), et le vecteur qui y mène depuis $M$ lui est orthogonal."
# Pièges de N17, une entrée par mauvaise option : NON BRANCHÉS. Le générateur refuse une erreur
# prévue sur une case choix d'auteur (« ni choix, ni figure, ni case de tableau », 2026-12-14).
P17 = [
    [(r"Colinéaire à $\vec{u}$, $(MH)$ serait parallèle à $d$ : il faut qu'elle lui soit orthogonale.",
      'Colinéaire au directeur'),
     (r"Seule, cette condition décrit tout un plan de points : il faut aussi que $H$ soit sur $d$.",
      'Appartenance oubliée'),
     (r"C'est le vecteur qui part de $M$ qui doit être orthogonal à $d$, pas un vecteur de $d$.",
      'Mauvais vecteur')],
    [(r"Orthogonal à un seul vecteur du plan ne suffit pas : il en faut deux non colinéaires.",
      'Un seul vecteur du plan'),
     (r"Un produit nul avec $\vec{n}$ rendrait $(MH)$ parallèle au plan, pas orthogonale.",
      'Orthogonal à la normale'),
     (r"Cette condition décrit toute une droite : il faut aussi que $H$ soit dans le plan.",
      'Appartenance oubliée')],
    [(r"Un point quelconque du plan ne convient pas : la distance se mesure au point le plus proche.",
      'Point quelconque'),
     (r"La distance est la plus petite des longueurs, pas la plus grande (il n'y en a d'ailleurs pas).",
      'La plus grande'),
     (r"C'est le carré de la distance : une distance est une longueur, pas son carré.", 'Carré')]]
ajouter('N17-cours-caracteriser-le-projete-orthogonal', modele(
    "Cours : caractériser le projeté orthogonal et la distance à un plan", N_PROJ, 'TSPE-561', 1,
    [choix(r"$d$ est la droite passant par $A$ de vecteur directeur $\vec{u}$. Le point $H$ est le"
           r" projeté orthogonal du point $M$ sur $d$ si et seulement si…",
           r"$H\in d$ et $" + V('MH') + r"\cdot\vec{u}=0$.",
           [r"$H\in d$ et $" + V('MH') + r"$ est colinéaire à $\vec{u}$.",
            r"$" + V('MH') + r"\cdot\vec{u}=0$.",
            r"$H\in d$ et $" + V('AH') + r"\cdot\vec{u}=0$."],
           [r"Il faut les **deux** conditions : $H$ est sur $d$, et $" + V('MH')
            + r"$ est orthogonal à $d$.",
            r"Seule, $" + V('MH') + r"\cdot\vec{u}=0$ décrit tout un plan de points $H$. Et $" + V('MH')
            + r"$ colinéaire à $\vec{u}$ dirait que $(MH)$ est **parallèle** à $d$, pas orthogonale."],
           H_N17),
     choix(r"$" + P + r"$ est le plan passant par $A$ de vecteur normal $\vec{n}$. Le point $H$ est le"
           r" projeté orthogonal du point $M$ sur $" + P + "$ si et seulement si…",
           r"$H\in" + P + r"$ et $" + V('MH') + r"$ est colinéaire à $\vec{n}$.",
           [r"$H\in" + P + r"$ et $" + V('MH') + r"$ est orthogonal à un vecteur non nul de $" + P
            + "$.",
            r"$H\in" + P + r"$ et $" + V('MH') + r"\cdot\vec{n}=0$.",
            r"$" + V('MH') + r"$ est colinéaire à $\vec{n}$."],
           [r"$" + V('MH') + r"$ doit être **normal** au plan, c'est-à-dire colinéaire à $\vec{n}$, et $H$"
            r" doit être dans le plan.",
            r"Orthogonal à un seul vecteur du plan ne suffit pas (il en faut deux non colinéaires) ; $"
            + V('MH') + r"\cdot\vec{n}=0$ dirait au contraire que $(MH)$ est parallèle au plan."], H_N17),
     choix(r"$H$ est le projeté orthogonal du point $M$ sur le plan $" + P + r"$. La distance du point"
           r" $M$ au plan $" + P + "$ est…",
           r"la longueur $MH$.",
           [r"la longueur $MA$, pour n'importe quel point $A$ de $" + P + "$.",
            r"la plus grande des longueurs $MA$, pour $A$ dans $" + P + "$.",
            r"le carré $MH^2$."],
           [r"$H$ est le point de $" + P + r"$ le plus proche de $M$ : pour tout $A$ de $" + P
            + r"$, $MA^2=MH^2+HA^2\geqslant MH^2$.",
            r"La distance de $M$ à $" + P + r"$ est donc la **plus petite** des longueurs $MA$ : c'est $MH$."
            r" Un point $A$ quelconque du plan donne une longueur trop grande, sauf si $A=H$."], H_N17)],
    specs_choix(0, 'H ∈ d et MH·u = 0', ['MH colinéaire à u', 'sans H ∈ d', 'AH·u = 0'])
    + specs_choix(1, 'MH colinéaire à n', ['un seul vecteur du plan', 'MH·n = 0', 'sans H ∈ P'])
    + specs_choix(2, 'MH', ['MA quelconque', 'la plus grande', 'MH²']),
    "Choix : caractériser le projeté orthogonal sur une droite, sur un plan, et la distance d'un point"
    " à un plan (pièges : colinéaire au directeur, un seul vecteur du plan, MA quelconque)",
    cours=True, delay=45))


# =============================================================================================
# N18 — ranger les étapes, TSPE-356 (ordres affichés relevés par ranger-attendus.ts)
# =============================================================================================

ORDRES = {'N18-0': ['4', '0', '1', '2', '3'], 'N18-1': ['4', '0', '1', '2', '3']}
ajouter('N18-methode-etapes-distance-par-le-projete', modele(
    "Méthode : les étapes du calcul d'une distance par le projeté orthogonal", N_PROJ, 'TSPE-356', 2,
    [ranger(r"Dans un repère orthonormé de l'espace, on connaît un point $M$ et la droite $d$ passant par"
            r" $A$ de vecteur directeur $\vec{u}$. On veut la distance de $M$ à $d$. Remets les étapes"
            r" dans l'ordre.",
            [r"Écrire que $H$ est sur $d$ : $" + V('AH') + r"=t\,\vec{u}$ pour un réel $t$.",
             r"Traduire que $" + V('MH') + r"$ est orthogonal à $d$ : $" + V('MH') + r"\cdot\vec{u}=0$.",
             r"Résoudre cette équation d'inconnue $t$.",
             r"En déduire les coordonnées du projeté $H$.",
             r"Calculer la distance $MH$."],
            [r"On cherche le projeté orthogonal $H$ de $M$ sur $d$ : d'abord sa forme ($H$ est sur $d$),"
             r" puis la condition d'orthogonalité, qui donne $t$.",
             r"Avec $H$ connu, la distance de $M$ à $d$ est $MH$."],
            "Commence par écrire que $H$ est sur la droite ; finis par la distance."),
     ranger(r"Dans un repère orthonormé de l'espace, on connaît un point $M$ et le plan $" + P
            + r"$ passant par $A$ de vecteur normal $\vec{n}$. On veut la distance de $M$ à $" + P
            + r"$. Remets les étapes dans l'ordre.",
            [r"Écrire que $" + V('MH') + r"$ est normal au plan : $" + V('MH')
             + r"=t\,\vec{n}$ pour un réel $t$.",
             r"Traduire que $H$ est dans le plan : $" + V('AH') + r"\cdot\vec{n}=0$.",
             r"Résoudre cette équation d'inconnue $t$.",
             r"En déduire les coordonnées du projeté $H$.",
             r"Calculer la distance $MH=|t|\times\|\vec{n}\|$."],
            [r"Le projeté $H$ de $M$ est sur la droite passant par $M$ de vecteur directeur $\vec{n}$ :"
             r" $" + V('MH') + r"=t\,\vec{n}$. La condition $H\in" + P + r"$ donne $t$.",
             r"La distance cherchée est $MH=\|t\,\vec{n}\|=|t|\times\|\vec{n}\|$."],
            "Commence par la direction de $(MH)$ ; finis par la distance.")],
    specs_ranger(0, ORDRES['N18-0']) + specs_ranger(1, ORDRES['N18-1']),
    "Étapes à ranger : distance d'un point à une droite (point et vecteur directeur), à un plan (point"
    " et vecteur normal), par le projeté orthogonal", delay=60))


# =============================================================================================
# N19 — distance d'un point à un plan (point + vecteur normal), TSPE-562
# =============================================================================================
# H = M + t n ; M = A + w − t0 n avec w = (n2 ; −n1 ; 0) orthogonal à n : AM·n = −t0 ‖n‖², donc t = t0,
# MH = |t0| ‖n‖ et MA = √(‖w‖² + t0² ‖n‖²) > MH (w ≠ 0 car n1 ≠ 0).

VARS_N19 = [
    {'name': 'xa', 'expression': '-3..3'}, {'name': 'ya', 'expression': '-3..3'},
    {'name': 'za', 'expression': '-3..3'},
    {'name': 'n1', 'expression': '1..2;±'}, {'name': 'n2', 'expression': None},
    {'name': 'n3', 'expression': '1..2;±'}, {'name': 't0', 'expression': '1..2;±'},
    {'name': 'nn', 'expression': '{{eval:n1^2+n2^2+n3^2}}'},
    {'name': 'ux', 'expression': '{{eval:n2-t0*n1}}'},
    {'name': 'uy', 'expression': '{{eval:-n1-t0*n2}}'},
    {'name': 'uz', 'expression': '{{eval:-t0*n3}}'},
    {'name': 'xm', 'expression': '{{eval:xa+ux}}'}, {'name': 'ym', 'expression': '{{eval:ya+uy}}'},
    {'name': 'zm', 'expression': '{{eval:za+uz}}'},
    {'name': 'p', 'expression': '{{eval:-t0*nn}}'}]

T_N19 = '{{t0}}'
D_N19 = '{{eval:abs(t0)*sqrt(nn)}}'
M_N19_SIGNE = (r"Attention au signe : $" + V('AM') + r"\cdot\vec{n}+t\,\|\vec{n}\|^2=0$ donne $t=-\dfrac{"
               + V('AM') + r"\cdot\vec{n}}{\|\vec{n}\|^2}$.")
M_N19_DIV = (r"Il manque la division : $t\,\|\vec{n}\|^2=-" + V('AM')
             + r"\cdot\vec{n}$, divise par $\|\vec{n}\|^2$.")
M_N19_NORME = (r"Divise par $\vec{n}\cdot\vec{n}=\|\vec{n}\|^2$, pas par $\|\vec{n}\|$.")
M_N19_OUBLI = (r"C'est $\left| t \right|$. Or $" + V('MH') + r"=t\,\vec{n}$, donc $MH=|t|\times\|\vec{n}\|$.")
M_N19_MA = (r"C'est la distance $MA$ : $A$ est un point du plan, mais pas le plus proche de $M$.")
M_N19_CARRE = (r"Tu as multiplié par $\|\vec{n}\|^2$ : $MH=|t|\times\|\vec{n}\|$, sans le carré.")

ERR_T_N19 = [erreur('{{eval:-t0}}', M_N19_SIGNE, 'Signe'),
             erreur('{{eval:t0*nn}}', M_N19_DIV, 'Division oubliée'),
             erreur('{{eval:t0*sqrt(nn)}}', M_N19_NORME, 'Norme au lieu du carré')]
ERR_D_N19 = [erreur('{{eval:abs(t0)}}', M_N19_OUBLI, 'Norme oubliée'),
             erreur('{{eval:sqrt(n1^2+n2^2+t0^2*nn)}}', M_N19_MA, 'Distance MA'),
             erreur('{{eval:abs(t0)*nn}}', M_N19_CARRE, 'Norme au carré')]

ENONCE_N19 = (
    r"Dans un repère orthonormé de l'espace, $" + P + r"$ est le plan passant par $A"
    + coord('{{xa}}', '{{ya}}', '{{za}}') + r"$ de vecteur normal $\vec{n}" + col('{{n1}}', '{{n2}}', '{{n3}}')
    + r"$, et $M" + coord('{{xm}}', '{{ym}}', '{{zm}}') + r"$ est un point. On note $H$ le projeté"
    r" orthogonal de $M$ sur $" + P + r"$ : $" + V('MH') + r"=t\,\vec{n}$ pour un réel $t$."
    "\n\nCalcule $t$ : $t=?$\n\n"
    r"Calcule la distance du point $M$ au plan $" + P + r"$ (valeur exacte) : $MH=?$")

STEPS_N19 = [
    r"$" + V('AM') + col('{{ux}}', '{{uy}}', '{{uz}}') + r"$ et $" + V('AH') + '=' + V('AM') + '+'
    + V('MH') + '=' + V('AM') + r"+t\,\vec{n}$.",
    r"$H\in" + P + r"$, donc $" + V('AH') + r"\cdot\vec{n}=0$, soit $" + V('AM')
    + r"\cdot\vec{n}+t\,\|\vec{n}\|^2=0$.",
    r"$" + V('AM') + r"\cdot\vec{n}={{ux}}\times{{eval:n1;()}}+{{eval:uy;()}}\times{{eval:n2;()}}"
    r"+{{eval:uz;()}}\times{{eval:n3;()}}={{p}}$ et $\|\vec{n}\|^2={{nn}}$ : ${{p}}+{{nn}}\,t=0$,"
    r" donc $t=" + PRIM + '{ {{t0}} }$.',
    r"$MH=\|t\,\vec{n}\|=|t|\times\|\vec{n}\|={{eval:abs(t0)}}\times\sqrt{ {{nn}} }=" + PRIM
    + '{ ' + D_N19 + ' }$.']


def n19(n2, conditions, hint):
    vs = [dict(v) for v in VARS_N19]
    for v in vs:
        if v['name'] == 'n2':
            v['expression'] = n2
    return {'statement': ENONCE_N19, 'variables': vs, 'conditions': conditions,
            'blanks': [case(T_N19, ERR_T_N19), case(D_N19, ERR_D_N19)],
            'correction': {'steps': STEPS_N19}, 'hint': hint}


def specs_n19(vi, variables, justes, fausses):
    """`fausses` : [(case, k, réponse, label, message)]."""
    out = [spec('Réponses justes', vi, justes, 'correct', variables)]
    for (i, _k, reponse, label, message) in fausses:
        answers = list(justes)
        answers[i] = reponse
        out.append(spec('Erreur : ' + label, vi, answers, 'incorrect', variables, message))
    return out


V0_N19 = {'xa': 1, 'ya': 0, 'za': -1, 'n1': 1, 'n2': 2, 'n3': -2, 't0': 2}
V1_N19 = {'xa': 0, 'ya': 1, 'za': 2, 'n1': 1, 'n2': -1, 'n3': 2, 't0': -1}
ajouter('N19-espace-distance-d-un-point-a-un-plan-par-le-projete', modele(
    "Espace : distance d'un point au plan donné par un point et un vecteur normal", N_PROJ, 'TSPE-562', 3,
    [n19('1..2;±', ['n1^2+n2^2+n3^2 == 9'],
         r"Écris $" + V('AH') + '=' + V('AM') + r"+t\,\vec{n}$, puis traduis que $H$ est dans le plan :"
         r" $" + V('AH') + r"\cdot\vec{n}=0$."),
     n19('-2..2', ['n1^2+n2^2+n3^2 != 9'],
         r"$H$ est dans le plan : $" + V('AH') + r"\cdot\vec{n}=0$, avec $" + V('AH') + '='
         + V('AM') + r"+t\,\vec{n}$. Pense à développer.")],
    specs_n19(0, V0_N19, ['2', '6'],
              [(0, 0, '-2', 'signe', M_N19_SIGNE), (0, 1, '18', 'division oubliée', M_N19_DIV),
               (0, 2, '6', 'norme au lieu du carré', M_N19_NORME),
               (1, 0, '2', 'norme oubliée', M_N19_OUBLI),
               (1, 1, '\\sqrt{41}', 'distance MA', M_N19_MA),
               (1, 2, '18', 'norme au carré', M_N19_CARRE)])
    + specs_n19(1, V1_N19, ['-1', '\\sqrt{6}'],
                [(0, 0, '1', 'signe', M_N19_SIGNE), (0, 1, '-6', 'division oubliée', M_N19_DIV),
                 (0, 2, '-\\sqrt{6}', 'norme au lieu du carré', M_N19_NORME),
                 (1, 0, '1', 'norme oubliée', M_N19_OUBLI),
                 (1, 1, '2\\sqrt{2}', 'distance MA', M_N19_MA),
                 (1, 2, '6', 'norme au carré', M_N19_CARRE)]),
    "Distance d'un point au plan passant par A de vecteur normal n, sans équation : MH = t n, AH·n = 0"
    " donne t, puis MH = |t| ‖n‖ (pièges : signe de t, norme oubliée, MA au lieu de MH)", delay=180))


# =============================================================================================
# N20 — projeté d'un sommet du cube (choix sur la figure), TSPE-561
# =============================================================================================

H_N20 = ("Cherche dans le plan le point $H$ tel que le vecteur qui va du sommet à $H$ soit orthogonal à"
         " deux vecteurs non colinéaires du plan.")
REP_N20 = r"Dans le repère orthonormé $\left(A\,;\," + V('AB') + ',' + V('AD') + ',' + V('AE') + r"\right)$"
ajouter('N20-espace-projete-d-un-sommet-du-cube', modele(
    "Espace : projeté orthogonal d'un sommet du cube sur une face ou un plan diagonal", N_PROJ,
    'TSPE-561', 2,
    [choix("Quel est le projeté orthogonal du sommet $G$ sur le plan $(ABC)$ ?",
           "Le sommet $C$.",
           ["Le sommet $B$.", "Le milieu $I$ de l'arête $[BC]$.", "Le centre $O$ de la face $ABCD$."],
           [r"$C$ est dans le plan $(ABC)$, et $(CG)$ est une arête verticale : $" + V('CG')
            + r"$ est orthogonal à $" + V('AB') + '$ et à $' + V('AD')
            + r"$, deux vecteurs non colinéaires de la face $ABCD$.",
            r"Donc $" + V('GC') + r"$ est normal au plan $(ABC)$ : le projeté de $G$ est " + vert('C')
            + r". $B$, $I$ et $O$ sont dans le plan, mais $(GB)$, $(GI)$, $(GO)$ ne lui sont pas"
            r" perpendiculaires."], H_N20,
           CUBE + cube('points: I milieu BC, O centre ABCD', 'plans: (ABC)')),
     choix("Quel est le projeté orthogonal du sommet $B$ sur le plan $(ACG)$ ?",
           "Le centre $O$ de la face $ABCD$.",
           ["Le sommet $C$.", "Le milieu $J$ de l'arête $[CG]$.",
            "Le centre $K$ du cube (centre du rectangle $ACGE$)."],
           [REP_N20 + r", $B(1\,;\,0\,;\,0)$ et $O\left(\dfrac{1}{2}\,;\,\dfrac{1}{2}\,;\,0\right)$ :"
            r" $" + V('BO') + r"\left(-\dfrac{1}{2}\,;\,\dfrac{1}{2}\,;\,0\right)$.",
            r"$" + V('BO') + r"\cdot" + V('AC') + r"=-\dfrac{1}{2}+\dfrac{1}{2}+0=0$ et $" + V('BO')
            + r"\cdot" + V('AE') + r"=0$ : $" + V('BO') + r"$ est orthogonal à deux vecteurs non"
            r" colinéaires du plan $(ACG)$.",
            r"$O$, milieu de $[AC]$, est dans le plan : le projeté de $B$ est " + vert('O')
            + r". $C$ est seulement un sommet proche « à l'œil »."], H_N20,
           CUBE + cube('points: O centre ABCD, J milieu CG, K centre ABCDEFGH', 'plans: (ACG)')),
     choix("Quel est le projeté orthogonal du sommet $E$ sur le plan $(BDH)$ ?",
           "Le centre $L$ de la face $EFGH$.",
           ["Le sommet $H$.", "Le milieu $I$ de l'arête $[DH]$.", "Le centre $O$ de la face $ABCD$."],
           [REP_N20 + r", $E(0\,;\,0\,;\,1)$ et $L\left(\dfrac{1}{2}\,;\,\dfrac{1}{2}\,;\,1\right)$ :"
            r" $" + V('EL') + r"\left(\dfrac{1}{2}\,;\,\dfrac{1}{2}\,;\,0\right)$.",
            r"$" + V('BD') + r"(-1\,;\,1\,;\,0)$ et $" + V('BF') + r"(0\,;\,0\,;\,1)$ : $" + V('EL')
            + r"\cdot" + V('BD') + r"=0$ et $" + V('EL') + r"\cdot" + V('BF') + r"=0$.",
            r"$L$, milieu de $[FH]$, est dans le plan $(BDH)$ : le projeté de $E$ est " + vert('L')
            + r". $O$ est aussi dans le plan, mais c'est le centre de la face du bas : $" + V('EO')
            + r"$ n'est pas orthogonal à $" + V('BF') + "$."], H_N20,
           CUBE + cube('points: L centre EFGH, I milieu DH, O centre ABCD', 'plans: (BDH)'))],
    specs_choix(0, 'C', ['B (proche à l’œil)', 'milieu de [BC]', 'centre de ABCD'])
    + specs_choix(1, 'O', ['C (proche à l’œil)', 'milieu de [CG]', 'centre du cube'])
    + specs_choix(2, 'L', ['H (proche à l’œil)', 'milieu de [DH]', 'centre de la mauvaise face']),
    "Sur la figure du cube : projeté orthogonal d'un sommet sur une face, sur un plan diagonal (pièges :"
    " sommet le plus proche à l'œil, milieu d'une arête, centre de la mauvaise face)", delay=90))


# =============================================================================================
# N21 — quelle démarche ? (angle, longueur, distance, aire), TSPE-354
# =============================================================================================

H_N21 = "Regarde ce que l'on connaît : chaque formule demande des données précises."
SANS = ' (On ne fait pas le calcul.)'
ajouter('N21-methode-angle-longueur-distance-aire-quelle-demarche', modele(
    "Méthode : angle, longueur, distance ou aire dans l'espace : quelle démarche", N_ANG, 'TSPE-354', 2,
    [choix(r"Dans l'espace, on connaît $AB=3$, $AC=4$ et $" + V('AB') + r"\cdot" + V('AC')
           + r"=6$, mais pas $BC$. Pour obtenir une mesure de l'angle $\widehat{BAC}$, on peut…" + SANS,
           r"utiliser $\cos\widehat{BAC}=\dfrac{" + V('AB') + r"\cdot" + V('AC') + r"}{AB\times AC}$.",
           [r"appliquer la formule d'Al-Kashi dans le triangle $ABC$.",
            r"appliquer le théorème de Pythagore dans le triangle $ABC$.",
            r"utiliser $\cos\widehat{BAC}=\dfrac{AB}{AC}$."],
           [r"$" + V('AB') + r"\cdot" + V('AC') + r"=AB\times AC\times\cos\widehat{BAC}$ : avec le produit"
            r" scalaire et les deux longueurs, on a le cosinus.",
            r"Al-Kashi demande les **trois** longueurs ($BC$ manque) ; rien ne dit que $ABC$ est"
            r" rectangle ; $\dfrac{AB}{AC}$ ne vaut le cosinus que dans un triangle rectangle en $B$."],
           H_N21),
     choix(r"Dans l'espace, on connaît $OA=3$, $OB=5$ et $" + V('OA') + r"\cdot" + V('OB')
           + r"=4$. Pour calculer la longueur $AB$, on peut…" + SANS,
           r"écrire $AB^2=" + V('AB') + r"\cdot" + V('AB') + r"=\left(" + V('OB') + '-' + V('OA')
           + r"\right)^2$ et développer.",
           [r"appliquer le théorème de Pythagore : $AB^2=OA^2+OB^2$.",
            r"écrire $AB=OB-OA$.",
            r"écrire $AB=" + V('OA') + r"\cdot" + V('OB') + "$."],
           [r"$AB^2=OB^2-2\," + V('OA') + r"\cdot" + V('OB') + r"+OA^2$ : on utilise les trois données.",
            r"Pythagore exigerait $" + V('OA') + r"\cdot" + V('OB') + r"=0$ (triangle rectangle en $O$) :"
            r" ce n'est pas le cas ici."], H_N21),
     choix(r"Dans un repère orthonormé, on connaît un point $M$ et le plan $" + P + r"$ passant par $A$"
           r" de vecteur normal $\vec{n}$. Pour calculer la distance de $M$ à $" + P + "$, on peut…" + SANS,
           r"chercher le projeté orthogonal $H$ de $M$ sur $" + P + r"$ ($" + V('MH') + r"=t\,\vec{n}$ et $H\in"
           + P + r"$), puis calculer $MH$.",
           [r"calculer $MA$.", r"calculer $\|\vec{n}\|$.",
            r"calculer $" + V('AM') + r"\cdot\vec{n}$ : c'est la distance."],
           [r"La distance de $M$ au plan est $MH$, où $H$ est le projeté orthogonal de $M$ : le point"
            r" du plan le plus proche de $M$.",
            r"$MA$ est plus grande dès que $A\neq H$ ; $\|\vec{n}\|$ ne dépend pas de $M$."], H_N21),
     choix(r"Dans un repère orthonormé, on connaît les coordonnées de $A$, $B$ et $C$. Pour calculer"
           r" l'aire du triangle $ABC$, on peut…" + SANS,
           r"calculer $" + V('AB') + r"\cdot" + V('AC') + r"$ : s'il est nul, le triangle est rectangle"
           r" en $A$ et l'aire vaut $\dfrac{AB\times AC}{2}$.",
           [r"calculer directement $\dfrac{AB\times AC}{2}$, sans rien vérifier.",
            r"calculer $\dfrac{" + V('AB') + r"\cdot" + V('AC') + r"}{2}$.",
            r"calculer $\dfrac{AB^2+AC^2}{2}$."],
           [r"$\dfrac{AB\times AC}{2}$ n'est l'aire que si $[AB]$ et $[AC]$ sont perpendiculaires.",
            r"Un produit scalaire nul le prouve : $ABC$ est alors rectangle en $A$, de hauteur $AC$ sur"
            r" la base $AB$."], H_N21)],
    specs_choix(0, 'cos par le produit scalaire', ['Al-Kashi sans BC', 'Pythagore', 'AB/AC'])
    + specs_choix(1, 'développer AB·AB', ['Pythagore sans angle droit', 'OB − OA', 'produit scalaire'])
    + specs_choix(2, 'projeté orthogonal', ['MA quelconque', 'norme de n', 'AM·n'])
    + specs_choix(3, 'triangle rectangle par un produit nul', ['sans vérifier', 'produit / 2', 'carrés']),
    "Choisir la démarche : mesure d'un angle, longueur, distance d'un point à un plan, aire d'un"
    " triangle (pièges : Pythagore sans angle droit, Al-Kashi sans longueur, distance à un point"
    " quelconque)", delay=45))


# =============================================================================================
# N22 — (AG) orthogonale au plan (BDE), cube d'arête a, TSPE-563
# =============================================================================================

VARS_CUBE = [{'name': 'a', 'expression': '2..6'}]
ENONCE_CUBE = (
    r"$ABCDEFGH$ est un cube d'arête ${{a}}$ (face $ABCD$ en bas, $E$ au-dessus de $A$). On se place"
    r" dans le repère orthonormé $\left(A\,;\,\vec{\imath},\vec{\jmath},\vec{k}\right)$ où $" + V('AB')
    + r"={{a}}\,\vec{\imath}$, $" + V('AD') + r"={{a}}\,\vec{\jmath}$, $" + V('AE')
    + r"={{a}}\,\vec{k}$." + '\n\n')

# Messages
M_OUBLI_A = (r"Tu as pris un cube d'arête $1$ : dans ce repère, $B$, $D$ et $E$ ont une coordonnée"
             r" égale à l'arête, ${{a}}$.")
M_ENVERS = (r"Ce sont les coordonnées du vecteur dans l'autre sens : celles de l'arrivée moins celles du"
            r" départ.")
M_G_H = r"$G$ est au-dessus de $C$ : son abscisse est ${{a}}$, comme celle de $B$ et $C$."
M_G_F = r"$G$ est au fond, au-dessus de $C$ : son ordonnée est ${{a}}$, comme celle de $D$ et $C$."
M_G_C = r"$G$ est sur la face du dessus : sa cote est ${{a}}$, pas $0$."
M_D_C = r"$D$ est au fond à gauche : $D(0\,;\,{{a}}\,;\,0)$, son abscisse est $0$ ; ce n'est pas $C$."
M_B_C = r"$B$ est devant à droite : $B({{a}}\,;\,0\,;\,0)$, son ordonnée est $0$."
M_D_H = r"$D$ est sur la face du bas, sa cote est $0$ : ce n'est pas $H$."
M_B_F = r"$B$ est sur la face du bas, sa cote est $0$ : ce n'est pas $F$."
M_E_F = r"$E$ est au-dessus de $A$ : son abscisse est $0$, ce n'est pas $F$."
M_E_H = r"$E$ est au-dessus de $A$, devant : son ordonnée est $0$, ce n'est pas $H$."
M_E_A = r"$E$ est au-dessus de $A$ : sa cote est ${{a}}$, pas $0$."
M_PS_SIGNE = (r"Attention aux signes : $x\,x'+y\,y'+z\,z'$ avec $x = -{{a}}$ donne un produit négatif.")
M_PS_NORMES = (r"Le produit scalaire n'est pas le produit des longueurs : c'est $x\,x'+y\,y'+z\,z'$ dans"
               r" un repère orthonormé.")
M_PS_TERME = r"Il manque un terme : $x\,x'+y\,y'+z\,z'$ a trois produits."

A_, MA_, Z_ = '{{a}}', '{{eval:-a}}', '0'
# (case, attendue, [(réponse, message, label)])
CASES_N22 = [
    (A_, [('1', M_OUBLI_A, 'Arête 1'), (MA_, M_ENVERS, 'Sens inverse'), ('0', M_G_H, 'G pris pour H')]),
    (A_, [('1', M_OUBLI_A, 'Arête 1'), (MA_, M_ENVERS, 'Sens inverse'), ('0', M_G_F, 'G pris pour F')]),
    (A_, [('1', M_OUBLI_A, 'Arête 1'), (MA_, M_ENVERS, 'Sens inverse'), ('0', M_G_C, 'G pris pour C')]),
    (MA_, [(A_, M_ENVERS, 'Sens inverse'), ('-1', M_OUBLI_A, 'Arête 1'), ('0', M_D_C, 'D pris pour C')]),
    (A_, [(MA_, M_ENVERS, 'Sens inverse'), ('1', M_OUBLI_A, 'Arête 1'), ('0', M_B_C, 'B pris pour C')]),
    (Z_, [(A_, M_D_H, 'D pris pour H'), (MA_, M_B_F, 'B pris pour F')]),
    (MA_, [(A_, M_ENVERS, 'Sens inverse'), ('-1', M_OUBLI_A, 'Arête 1'), ('0', M_E_F, 'E pris pour F')]),
    (Z_, [(A_, M_E_H, 'E pris pour H'), (MA_, M_B_C, 'B pris pour C')]),
    (A_, [(MA_, M_ENVERS, 'Sens inverse'), ('1', M_OUBLI_A, 'Arête 1'), ('0', M_E_A, 'E pris pour A')]),
    (Z_, [('{{eval:2*a^2}}', M_PS_SIGNE, 'Signe perdu'), ('{{eval:a^2*sqrt(6)}}', M_PS_NORMES,
                                                         'Produit des longueurs'),
          ('{{eval:-a^2}}', M_PS_TERME, 'Terme oublié')]),
    (Z_, [('{{eval:2*a^2}}', M_PS_SIGNE, 'Signe perdu'), ('{{eval:a^2*sqrt(6)}}', M_PS_NORMES,
                                                         'Produit des longueurs'),
          ('{{eval:-a^2}}', M_PS_TERME, 'Troisième terme oublié')])]

OUI_N22 = (r"$(AG)$ est orthogonale au plan $(BDE)$ : $" + V('AG') + r"$ est orthogonal à $" + V('BD')
           + '$ et à $' + V('BE') + r"$, deux vecteurs non colinéaires du plan.")
UN_N22 = (r"$(AG)$ est orthogonale au plan $(BDE)$, car $" + V('AG') + r"\cdot" + V('BD')
          + r"=0$ suffit.")
NON_N22 = r"$(AG)$ n'est pas orthogonale au plan $(BDE)$ : elle ne passe par aucun des points $B$, $D$, $E$."
RIEN_N22 = r"On ne peut pas conclure sans une équation du plan $(BDE)$."
Q3 = r"(?\,;\,?\,;\,?)"
ENONCE_N22 = (
    ENONCE_CUBE + cube('droites: (AG)', 'plans: (BDE)')
    + r"Donne les coordonnées de $" + V('AG') + '$, $' + V('BD') + '$ et $' + V('BE') + '$.\n\n$'
    + V('AG') + Q3 + '$\n\n$' + V('BD') + Q3 + '$\n\n$' + V('BE') + Q3 + '$\n\n'
    + r"Calcule les produits scalaires : $" + V('AG') + r"\cdot" + V('BD') + r"=?$ et $" + V('AG')
    + r"\cdot" + V('BE') + r"=?$" + '\n\nQue peut-on en conclure ?\n\n```choix\n- ' + OUI_N22 + '\n- '
    + UN_N22 + '\n- ' + NON_N22 + '\n- ' + RIEN_N22 + '\n```')
STEPS_N22 = [
    r"$A(0\,;\,0\,;\,0)$, $B({{a}}\,;\,0\,;\,0)$, $D(0\,;\,{{a}}\,;\,0)$, $E(0\,;\,0\,;\,{{a}})$ et"
    r" $G({{a}}\,;\,{{a}}\,;\,{{a}})$.",
    r"$" + V('AG') + col('{{a}}', '{{a}}', '{{a}}') + r"$, $" + V('BD') + col('-{{a}}', '{{a}}', '0')
    + r"$, $" + V('BE') + col('-{{a}}', '0', '{{a}}') + "$ : arrivée moins départ.",
    r"$" + V('AG') + r"\cdot" + V('BD') + r"={{a}}\times(-{{a}})+{{a}}\times{{a}}+{{a}}\times0=" + PRIM
    + r"{0}$ et $" + V('AG') + r"\cdot" + V('BE') + r"={{a}}\times(-{{a}})+{{a}}\times0+{{a}}\times{{a}}="
    + PRIM + "{0}$.",
    r"$" + V('BD') + '$ et $' + V('BE') + r"$ ne sont pas colinéaires (la cote de l'un est nulle, pas"
    r" celle de l'autre) : $" + V('AG') + r"$ est orthogonal à deux vecteurs non colinéaires du plan"
    r" $(BDE)$, donc $(AG)$ est **orthogonale** au plan $(BDE)$. Un seul produit nul ne suffirait pas."]

SPEC_A = 3


def lat(x, a=SPEC_A):
    """Réponse LaTeX d'une expression de case sous a = 3 (pour les specs)."""
    table = {'{{a}}': str(a), '{{eval:-a}}': str(-a), '0': '0', '1': '1', '-1': '-1',
             '{{eval:2*a^2}}': str(2 * a * a), '{{eval:a^2*sqrt(6)}}': str(a * a) + '\\sqrt{6}',
             '{{eval:-a^2}}': str(-a * a)}
    return table[x]


def specs_n22():
    justes = [lat(c[0]) for c in CASES_N22] + ['0']
    v = {'a': SPEC_A}
    out = [spec('Réponses justes, conclusion par deux produits nuls', 0, justes, 'correct', v)]
    for i, (_att, errs) in enumerate(CASES_N22):
        for (rep, msg, label) in errs:
            answers = list(justes)
            answers[i] = lat(rep)
            out.append(spec('Erreur : ' + label + ' (case ' + str(i + 1) + ')', 0, answers,
                            'incorrect', v, msg.replace('{{a}}', str(SPEC_A))))
    for k, label in [(1, 'un seul produit nul'), (2, 'non orthogonale'), (3, 'équation exigée')]:
        answers = list(justes)
        answers[-1] = str(k)
        out.append(spec('Erreur : conclusion ' + label, 0, answers, 'incorrect', v))
    return out


ajouter('N22-probleme-grande-diagonale-orthogonale-au-plan-bde', modele(
    "Problème : la grande diagonale du cube orthogonale au plan (BDE)", N_ORTH, 'TSPE-563', 3,
    [{'statement': ENONCE_N22, 'variables': VARS_CUBE, 'conditions': [],
      'blanks': [case(att, [erreur(r, m, l) for (r, m, l) in errs]) for (att, errs) in CASES_N22]
      + [case('0')],
      'correction': {'steps': STEPS_N22},
      'hint': r"Écris d'abord les coordonnées de $B$, $D$, $E$ et $G$ ; pour un vecteur, arrivée moins"
              r" départ."}],
    specs_n22(),
    "Cube d'arête a, repère orthonormé : coordonnées de AG, BD, BE, produits scalaires, puis (AG)"
    " orthogonale au plan (BDE) (pièges : sommet mal lu, sens du vecteur, un seul produit nul)",
    delay=240))


# =============================================================================================
# N23 — volume, aire, distance dans le tétraèdre ABDE, TSPE-625
# =============================================================================================

V_N23 = '{{eval:a^3/6}}'
S_N23 = '{{eval:sqrt(3)*a^2/2}}'
D_N23 = '{{eval:a*sqrt(3)/3}}'
M_V_TIERS = (r"Le volume d'un tétraèdre est $\dfrac{1}{3}\times\text{aire de la base}\times\text{hauteur}$,"
             r" et la base $ABD$ est un demi-carré : son aire est $\dfrac{a^2}{2}$.")
M_V_SANS_TIERS = r"Il manque le $\dfrac{1}{3}$ : $V=\dfrac{1}{3}\times\text{aire de la base}\times\text{hauteur}$."
M_V_CUBE = r"C'est le volume du cube entier : le tétraèdre $ABDE$ n'en est qu'une partie."
M_S_COTE = (r"Le côté du triangle $BDE$ n'est pas l'arête : c'est une diagonale de face,"
            r" $BD = {{a}} \sqrt{2}$.")
M_S_DEMI = r"L'aire d'un triangle est $\dfrac{\text{base}\times\text{hauteur}}{2}$ : il manque la division par $2$."
M_S_RECT = (r"$BDE$ n'est pas rectangle : ses trois côtés sont égaux (diagonales de faces), il est"
            r" équilatéral.")
M_D_INV = r"${{a}} \sqrt{3}$ est la longueur de la grande diagonale $AG$, pas la distance de $A$ au plan."
M_D_TROIS = r"$V=\dfrac{1}{3}\times\text{aire}(BDE)\times d$, donc $d=\dfrac{3V}{\text{aire}(BDE)}$ : il manque le $3$."
M_D_AB = r"C'est la distance $AB$ : $B$ est un point du plan, mais pas le plus proche de $A$."

CASES_N23 = [
    (V_N23, True, [('{{eval:a^3/3}}', M_V_TIERS, 'Demi-carré oublié'),
                   ('{{eval:a^3/2}}', M_V_SANS_TIERS, 'Un tiers oublié'),
                   ('{{eval:a^3}}', M_V_CUBE, 'Volume du cube')]),
    (S_N23, False, [('{{eval:sqrt(3)*a^2/4}}', M_S_COTE, "Côté pris pour l'arête"),
                    ('{{eval:sqrt(3)*a^2}}', M_S_DEMI, 'Division par 2 oubliée'),
                    ('{{eval:a^2}}', M_S_RECT, 'Triangle rectangle')]),
    (D_N23, False, [('{{eval:a*sqrt(3)}}', M_D_INV, 'Grande diagonale'),
                    ('{{eval:a*sqrt(3)/9}}', M_D_TROIS, 'Facteur 3 oublié'),
                    ('{{a}}', M_D_AB, 'Distance AB')])]

ENONCE_N23 = (
    ENONCE_CUBE + cube('segments: [BD], [BE], [DE]', 'plans: (BDE)')
    + r"On étudie le tétraèdre $ABDE$. Les réponses sont des valeurs exactes." + '\n\n'
    + r"Volume du tétraèdre $ABDE$ : $V=?$" + '\n\n'
    + r"Aire du triangle $BDE$ : $?$" + '\n\n'
    + r"Distance du point $A$ au plan $(BDE)$ : $d=?$")
STEPS_N23 = [
    r"Base $ABD$ (demi-face, rectangle en $A$) d'aire $\dfrac{ {{a}}^2}{2}$, hauteur $AE={{a}}$ ($(AE)$"
    r" est orthogonale à la face $ABCD$) : $V=\dfrac{1}{3}\times\dfrac{ {{a}}^2}{2}\times{{a}}=" + PRIM
    + '{ ' + V_N23 + ' }$.',
    r"$BD=BE=DE={{a}}\sqrt{2}$ (diagonales de faces) : $BDE$ est équilatéral. Sa hauteur vaut"
    r" $\dfrac{\sqrt{3}}{2}\times{{a}}\sqrt{2}$, donc son aire vaut $\dfrac{\sqrt{3}}{4}\times\left({{a}}"
    r"\sqrt{2}\right)^2=" + PRIM + '{ ' + S_N23 + ' }$.',
    r"Avec la base $BDE$, la hauteur est la distance $d$ de $A$ au plan $(BDE)$ : $V=\dfrac{1}{3}\times"
    r"\text{aire}(BDE)\times d$, donc $d=\dfrac{3V}{\text{aire}(BDE)}=" + PRIM + '{ ' + D_N23 + ' }$.']


def lat23(x, a=SPEC_A):
    return {V_N23: '\\frac{9}{2}', '{{eval:a^3/3}}': '9', '{{eval:a^3/2}}': '\\frac{27}{2}',
            '{{eval:a^3}}': '27', S_N23: '\\frac{9\\sqrt{3}}{2}',
            '{{eval:sqrt(3)*a^2/4}}': '\\frac{9\\sqrt{3}}{4}', '{{eval:sqrt(3)*a^2}}': '9\\sqrt{3}',
            '{{eval:a^2}}': '9', D_N23: '\\sqrt{3}', '{{eval:a*sqrt(3)}}': '3\\sqrt{3}',
            '{{eval:a*sqrt(3)/9}}': '\\frac{\\sqrt{3}}{3}', '{{a}}': '3'}[x]


def specs_n23():
    v = {'a': SPEC_A}
    justes = [lat23(c[0]) for c in CASES_N23]
    out = [spec('Réponses justes', 0, justes, 'correct', v),
           spec('Volume en décimal accepté', 0, ['4,5'] + justes[1:], 'correct', v)]
    for i, (_att, _dec, errs) in enumerate(CASES_N23):
        for (rep, msg, label) in errs:
            answers = list(justes)
            answers[i] = lat23(rep)
            out.append(spec('Erreur : ' + label + ' (case ' + str(i + 1) + ')', 0, answers,
                            'incorrect', v, msg.replace('{{a}}', str(SPEC_A))))
    return out


ajouter('N23-probleme-volume-aire-distance-tetraedre-abde', modele(
    "Problème : volume, aire et distance dans le tétraèdre ABDE du cube", N_OD, 'TSPE-625', 3,
    [{'statement': ENONCE_N23, 'variables': VARS_CUBE, 'conditions': [],
      'blanks': [case(att, [erreur(r, m, l) for (r, m, l) in errs], dec)
                 for (att, dec, errs) in CASES_N23],
      'correction': {'steps': STEPS_N23},
      'hint': r"Calcule le volume de deux façons : avec la base $ABD$, puis avec la base $BDE$."}],
    specs_n23(),
    "Cube d'arête a : volume du tétraèdre ABDE, aire du triangle équilatéral BDE, distance de A au plan"
    " (BDE) par le volume (pièges : un tiers ou un demi oublié, côté pris pour l'arête, a√3 au lieu"
    " de a/√3)", delay=240))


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

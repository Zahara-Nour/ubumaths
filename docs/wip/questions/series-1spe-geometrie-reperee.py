"""Écrit les modèles neufs du chantier series-1spe-geometrie-reperee dans scripts/questions/1spe-series-geometrie-reperee/.

Phase 0 : docs/archive/wip/series-1spe-geometrie-reperee-progress.md, section « Lot des modèles : phase 0 (validation 3) »,
validée par David le 2026-12-13 (« oui ») : 15 modèles (A1 à D3).

- Marqueur « question de cours » (`options.courseQuestion`) sur les Cours et les Méthodes ; les cartes portent en
  plus `options.courseCard` (non évaluables, modèles à part).
- Case choix mélangée : la bonne proposition écrite en premier (index 0). Étapes à ranger : ```ranger,
  `signe: aucun`, étapes écrites dans le bon ordre ; réponses des specs = places dans l'ordre AFFICHÉ
  (ranger-attendus.ts).
- Problèmes D2, D3 : trois erreurs prévues par case d'écriture. Aucune variable `e` (Euler).
- Un coup de pouce par variation, qui ne donne jamais la réponse.

Usage : python3 docs/wip/questions/series-1spe-geometrie-reperee.py scripts/questions/1spe-series-geometrie-reperee
"""
import json
import os
import re
import sys

DOSSIER = sys.argv[1]

GR = 'Géométrie > Géométrie repérée'


def R(sous_notion, code):
    return {'noeud': GR + (' > ' + sous_notion if sous_notion else ''), 'point': code}


R_327 = R('vecteur normal et équation de droite', '1SPE-327')
R_417 = R('vecteur normal et équation de droite', '1SPE-417')
R_330 = R('vecteur normal et équation de droite', '1SPE-330')
R_328 = R('projeté orthogonal', '1SPE-328')
R_331 = R('projeté orthogonal', '1SPE-331')
R_329 = R('équation de cercle', '1SPE-329')
R_419 = R('équation de cercle', '1SPE-419')
R_332 = R('équation de cercle', '1SPE-332')
R_437 = R(None, '1SPE-437')

U, NV = '\\vec{u}', '\\vec{n}'


def VA(p):
    return '\\overrightarrow{' + p + '}'


def VC(x, y):
    return '\\begin{pmatrix}' + x + '\\\\' + y + '\\end{pmatrix}'


# ---------------------------------------------------------------------------------------------
# Briques (comme series-1spe-produit-scalaire.py)
# ---------------------------------------------------------------------------------------------

def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if status == 'bad_form':
        expected['constraintViolations'] = ['form']
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, description, variations, specs, rangement, level=1, delay=60, cours=True,
           carte=False, shared=None, options=None):
    m = {'rangement': rangement, 'title': title, 'description': description,
         'grades': ['1_SPE'], 'level': level, 'delay': delay, 'status': 'draft', 'shared': shared or {},
         'variations': variations, 'testSpecs': specs}
    options = dict(options or {})
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    if options:
        m['options'] = options
    return m


def carte(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint):
    return {'statement': statement, 'variables': variables, 'conditions': [], 'blanks': blanks,
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    arrondi = re.search(r';a(\d)}}$', attendue)
    if arrondi:
        c['precision'] = {'type': 'decimal', 'digits': int(arrondi.group(1))}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def specs_choix(vi, n, variables=None):
    out = [spec('Bonne réponse', vi, '0', 'correct', variables)]
    for k in range(1, n):
        out.append(spec('Erreur : proposition ' + str(k), vi, str(k), 'incorrect', variables))
    return out


def specs_ranger(vi, juste):
    """`juste` = places dans l'ordre affiché sous le tirage fixe (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct'),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect')]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect'))
    return out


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







# Places des étapes à ranger dans l'ordre AFFICHÉ, sous le tirage fixe des specs, relevées par
# scripts/questions/ranger-attendus.ts.
ORDRES = json.loads('{"A4-0":["3","0","1","2"],"A4-1":["3","0","1","2"],"B3-0":["3","0","1","2"],"B3-1":["3","0","1","2"],"C3-0":["3","0","1","2"],"C3-1":["3","0","1","2"]}')


def ordre(cle, n=4):
    return ORDRES.get(cle, [str(k) for k in range(n)])


AB, AC, AM, MH = VA('AB'), VA('AC'), VA('AM'), VA('MH')
NAB = '\\vec{n}\\begin{pmatrix}a\\\\b\\end{pmatrix}'

# =============================================================================================
# A. Vecteur normal et équation de droite
# =============================================================================================

a1 = [
    carte('Vecteur normal à une droite : définition ? Lien avec une équation cartésienne ?',
          ['Un **vecteur normal** à une droite $d$ est un vecteur **non nul** orthogonal à un vecteur '
           'directeur de $d$.',
           'Dans un repère orthonormé, la droite d\'équation $ax+by+c=0$ admet pour vecteur normal $'
           + NAB + '$ (et pour vecteur directeur $' + VC('-b', 'a') + '$).',
           'Réciproquement, une droite de vecteur normal $' + NAB + '$ a une équation de la forme '
           '$ax+by+c=0$.',
           'Tout vecteur non nul colinéaire à un vecteur normal est encore normal à $d$.'],
          'Orthogonal à la direction de la droite.'),
]
ecrire('A1-carte-vecteur-normal', modele(
    'Carte : vecteur normal à une droite',
    'Carte : vecteur normal (non nul, orthogonal à un vecteur directeur) ; n(a ; b) normal à ax + by + c = 0, '
    'et réciproquement.',
    a1, [], R_327, carte=True))

a2 = [
    choix('Dans un repère orthonormé, la droite $d$ a pour équation $ax+by+c=0$ (avec $a$ et $b$ non tous '
          'deux nuls). Un **vecteur normal** à $d$ est :',
          '$' + VC('a', 'b') + '$',
          ['$' + VC('-b', 'a') + '$', '$' + VC('b', 'a') + '$', '$' + VC('a', 'c') + '$'],
          ['Les coordonnées d\'un vecteur normal se lisent sur les coefficients de $x$ et de $y$ : $'
           + NAB + '$.',
           '$' + VC('-b', 'a') + '$ est un vecteur **directeur** de $d$ : il est orthogonal à $\\vec{n}$, '
           'car $a\\times(-b)+b\\times a=0$.'],
          'Quels coefficients de l\'équation accompagnent $x$ et $y$ ?'),
    choix('Soit $' + NV + '$ un vecteur normal à une droite $d$. Parmi ces affirmations, laquelle est vraie ?',
          'Tout vecteur non nul colinéaire à $' + NV + '$ est normal à $d$.',
          ['$' + NV + '$ est un vecteur directeur de $d$.',
           'Seul $' + NV + '$ est normal à $d$.',
           'Le vecteur nul est normal à $d$.'],
          ['Un vecteur normal est orthogonal à la direction de $d$ ; $k' + NV + '$ ($k\\neq0$) l\'est '
           'aussi : il est normal à $d$.',
           'Un vecteur normal est non nul par définition, et il n\'est jamais directeur : il est '
           'orthogonal à la droite.'],
          'Que devient l\'orthogonalité si on multiplie $' + NV + '$ par un réel non nul ?'),
    choix('Dans un repère orthonormé, $d$ a pour vecteur normal $' + NV + '$ et $d\'$ a pour vecteur '
          'normal $' + NV + '\'$. Les droites $d$ et $d\'$ sont **perpendiculaires** si et seulement si :',
          '$' + NV + '\\cdot' + NV + '\'=0$',
          ['$' + NV + '$ et $' + NV + '\'$ sont colinéaires', '$' + NV + '=' + NV + '\'$',
           '$\\lVert' + NV + '\\rVert=\\lVert' + NV + '\'\\rVert$'],
          ['Deux droites sont perpendiculaires si et seulement si leurs vecteurs normaux sont '
           '**orthogonaux** : $' + NV + '\\cdot' + NV + '\'=0$.',
           'Des vecteurs normaux **colinéaires** donnent au contraire des droites **parallèles**.'],
          'Un vecteur normal donne la direction perpendiculaire à la droite.'),
]
ecrire('A2-cours-vecteur-normal-ou-directeur', modele(
    'Cours : vecteur normal ou vecteur directeur ?',
    'Choix : n(a ; b) normal à ax + by + c = 0 (et non (−b ; a), directeur) ; vecteurs colinéaires à n ; '
    'droites perpendiculaires ⇔ vecteurs normaux orthogonaux.',
    a2, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_417))

a3 = [
    choix('Dans un repère orthonormé, on connaît les coordonnées de $A$, $B$ et $C$. Pour écrire une équation '
          'de la droite **perpendiculaire à $(AB)$ passant par $C$**, on prend comme vecteur normal :',
          '$' + AB + '$',
          ['$' + AC + '$', 'un vecteur directeur de $(AB)$ autre que $' + AB + '$', '$' + VA('BC') + '$'],
          ['La droite cherchée est perpendiculaire à $(AB)$ : $' + AB + '$ lui est orthogonal, c\'est un '
           'vecteur normal.',
           'Elle passe par $C$ : $M(x\\,;y)$ est sur la droite si et seulement si $' + VA('CM') + '\\cdot'
           + AB + '=0$.'],
          'La droite cherchée est perpendiculaire à quelle droite ?'),
    choix('Pour écrire une équation de la **médiatrice** du segment $[AB]$, on utilise :',
          'le vecteur normal $' + AB + '$ et le milieu $I$ de $[AB]$',
          ['le vecteur normal $' + AB + '$ et le point $A$', 'le vecteur directeur $' + AB
           + '$ et le milieu $I$ de $[AB]$', 'le vecteur normal $' + VA('OA') + '$ et le point $B$'],
          ['La médiatrice de $[AB]$ est la perpendiculaire à $(AB)$ passant par le milieu $I$ de $[AB]$.',
           'Son vecteur normal est donc $' + AB + '$, et elle passe par $I$ (pas par $A$).'],
          'Par quel point passe la médiatrice ? À quelle droite est-elle perpendiculaire ?'),
    choix('Dans le triangle $ABC$, pour écrire une équation de la **hauteur issue de $A$**, on prend comme '
          'vecteur normal :',
          '$' + VA('BC') + '$',
          ['$' + AB + '$', '$' + AC + '$', '$' + VA('AI') + '$, avec $I$ milieu de $[BC]$'],
          ['La hauteur issue de $A$ est la droite passant par $A$ et perpendiculaire au côté opposé, '
           '$(BC)$.',
           'Son vecteur normal est donc $' + VA('BC') + '$.'],
          'La hauteur issue de $A$ est perpendiculaire à quel côté ?'),
    choix('Un cercle a pour centre $\\Omega$ et passe par le point $A$. Pour écrire une équation de la '
          '**tangente au cercle en $A$**, on prend comme vecteur normal :',
          '$' + VA('\\Omega A') + '$',
          ['un vecteur directeur de $(\\Omega A)$ tourné d\'un quart de tour', '$' + VA('OA')
           + '$, avec $O$ l\'origine du repère', 'le vecteur nul'],
          ['La tangente en $A$ est perpendiculaire au rayon $[\\Omega A]$.',
           'Son vecteur normal est donc $' + VA('\\Omega A') + '$, et elle passe par $A$.'],
          'La tangente en $A$ est perpendiculaire à quel segment ?'),
]
ecrire('A3-methode-quel-vecteur-normal', modele(
    'Méthode : quel vecteur normal prendre ?',
    'Choix simple : perpendiculaire à (AB) par C → AB ; médiatrice → AB et le milieu ; hauteur issue de A → '
    'BC ; tangente en A au cercle de centre Ω → ΩA.',
    a3, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4) + specs_choix(3, 4), R_330))

a4 = [
    ranger('Dans un repère orthonormé, on cherche une équation de la droite $d$ passant par $A(2\\,;-1)$ et de '
           'vecteur normal $' + NV + VC('3', '4') + '$. Range les étapes dans l\'ordre.',
           ['$M(x\\,;y)$ est sur $d$ si et seulement si $' + AM + '\\cdot' + NV + '=0$',
            'Coordonnées : $' + AM + VC('x-2', 'y+1') + '$',
            'Produit scalaire : $3(x-2)+4(y+1)=0$',
            'Développer : $3x+4y-2=0$'],
           ['$' + AM + '$ est orthogonal à $' + NV + '$ exactement pour les points $M$ de $d$.',
            'On écrit les coordonnées de $' + AM + '$, puis le produit scalaire $xx\'+yy\'$, que l\'on '
            'développe.'],
           'Quelle condition sur $' + AM + '$ caractérise les points de $d$ ?'),
    ranger('Dans un repère orthonormé, on cherche une équation de la droite $d$ passant par $A(1\\,;3)$ et de '
           'vecteur normal $' + NV + VC('2', '-5') + '$, sans produit scalaire. Range les étapes dans l\'ordre.',
           ['$' + NV + '$ est normal à $d$ : $d$ a une équation de la forme $2x-5y+c=0$',
            '$A$ est sur $d$ : $2\\times1-5\\times3+c=0$',
            'Résoudre : $c=13$',
            'Conclure : $d$ a pour équation $2x-5y+13=0$'],
           ['Le vecteur normal donne les coefficients de $x$ et de $y$.',
            'Les coordonnées de $A$ vérifient l\'équation : elles donnent $c$.'],
           'Que donne le vecteur normal dans l\'équation $ax+by+c=0$ ?'),
]
ecrire('A4-methode-equation-point-et-vecteur-normal', modele(
    'Méthode : équation par un point et un vecteur normal',
    'Étapes à ranger : AM·n = 0, coordonnées de AM, produit scalaire, développer ; ou ax + by + c = 0, puis c '
    'par le point.',
    a4, specs_ranger(0, ordre('A4-0')) + specs_ranger(1, ordre('A4-1')), R_330, level=2))

# =============================================================================================
# B. Projeté orthogonal
# =============================================================================================

b1 = [
    carte('Projeté orthogonal d\'un point $M$ sur une droite $d$ : définition ? À quoi sert-il ?',
          ['Le **projeté orthogonal** de $M$ sur $d$ est le point $H$ de $d$ tel que $(MH)$ soit '
           'perpendiculaire à $d$ (si $M$ est sur $d$, $H=M$).',
           'Avec un vecteur directeur $' + U + '$ de $d$ : $H\\in d$ et $' + MH + '\\cdot' + U + '=0$.',
           'La longueur $MH$ est la **distance du point $M$ à la droite $d$** : c\'est la plus courte des '
           'distances de $M$ à un point de $d$.'],
          'Le pied de la perpendiculaire.'),
]
ecrire('B1-carte-projete-orthogonal', modele(
    'Carte : projeté orthogonal d\'un point sur une droite',
    'Carte : H ∈ d et (MH) ⊥ d ; MH·u = 0 ; MH est la distance de M à d, la plus courte.',
    b1, [], R_328, carte=True))

b2 = [
    choix('Soit $d$ une droite de vecteur directeur $' + U + '$, $M$ un point et $H$ un point. $H$ est le '
          'projeté orthogonal de $M$ sur $d$ si et seulement si :',
          '$H\\in d$ et $' + MH + '\\cdot' + U + '=0$',
          ['$' + MH + '\\cdot' + U + '=0$', '$H\\in d$', '$H\\in d$ et $' + MH + '$ colinéaire à $' + U + '$'],
          ['Il faut les **deux** conditions : $H$ est sur $d$, et $(MH)$ est perpendiculaire à $d$, '
           'c\'est-à-dire $' + MH + '\\cdot' + U + '=0$.',
           '$' + MH + '$ colinéaire à $' + U + '$ voudrait dire $(MH)$ parallèle à $d$.'],
          'Le projeté est sur la droite, et le segment $[MH]$ est perpendiculaire à la droite.'),
    choix('Soit $d$ une droite de vecteur normal $' + NV + '$, $M$ un point et $H$ un point de $d$. $H$ est '
          'le projeté orthogonal de $M$ sur $d$ si et seulement si :',
          '$' + MH + '$ est colinéaire à $' + NV + '$',
          ['$' + MH + '\\cdot' + NV + '=0$', '$MH=\\lVert' + NV + '\\rVert$',
           '$' + MH + '$ est orthogonal à $' + NV + '$'],
          ['$' + NV + '$ dirige les perpendiculaires à $d$ : $(MH)$ est perpendiculaire à $d$ si et '
           'seulement si $' + MH + '$ est colinéaire à $' + NV + '$.',
           '$' + MH + '\\cdot' + NV + '=0$ dirait au contraire que $(MH)$ est parallèle à $d$.'],
          'Le vecteur normal est perpendiculaire à la droite, comme $(MH)$.'),
    choix('Le point $M$ est **sur** la droite $d$. Son projeté orthogonal $H$ sur $d$ est :',
          'le point $M$ lui-même',
          ['il n\'existe pas', 'le point de $d$ le plus proche de l\'origine', 'le symétrique de $M$ par '
           'rapport à $d$'],
          ['$M$ est sur $d$, et $' + VA('MM') + '=\\vec{0}$ est orthogonal à tout vecteur.',
           'Donc $H=M$ : la distance de $M$ à $d$ est nulle.'],
          'Quel point de $d$ est le plus proche de $M$ ?'),
]
ecrire('B2-cours-caracteriser-le-projete', modele(
    'Cours : caractériser le projeté orthogonal',
    'Choix : H ∈ d et MH·u = 0 ; H ∈ d et MH colinéaire à n ; M ∈ d ⇒ H = M.',
    b2, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_328))

b3 = [
    ranger('Dans un repère orthonormé, on cherche les coordonnées du projeté orthogonal $H$ du point $M(4\\,;1)$ '
           'sur la droite $d$ d\'équation $x+2y-1=0$. Range les étapes dans l\'ordre.',
           ['Un vecteur normal de $d$ est $' + NV + VC('1', '2') + '$ : il dirige la perpendiculaire $\\Delta$ '
            'à $d$ passant par $M$',
            'Équation de $\\Delta$ : $2x-y-7=0$',
            'Résoudre le système formé par les équations de $d$ et de $\\Delta$',
            'Sa solution donne $H(3\\,;-1)$'],
           ['$H$ est l\'intersection de $d$ et de la perpendiculaire à $d$ passant par $M$.',
            'On écrit l\'équation de cette perpendiculaire, puis on résout le système.'],
           '$H$ est sur $d$ et sur une autre droite : laquelle ?'),
    ranger('Dans un repère orthonormé, on cherche les coordonnées du projeté orthogonal $H$ du point $M(4\\,;1)$ '
           'sur la droite $d$ d\'équation $x+2y-1=0$, sans écrire une deuxième équation. Range les étapes dans '
           'l\'ordre.',
           ['$' + MH + '$ est colinéaire au vecteur normal $' + NV + VC('1', '2') + '$ : $' + MH + '=k' + NV
            + '$',
            'Donc $H(4+k\\,;1+2k)$',
            '$H$ est sur $d$ : $(4+k)+2(1+2k)-1=0$, d\'où $k=-1$',
            'Conclure : $H(3\\,;-1)$'],
           ['$(MH)$ est perpendiculaire à $d$ : $' + MH + '$ est colinéaire à $' + NV + '$.',
            'On écrit $H$ en fonction de $k$, puis on traduit $H\\in d$.'],
           'Quelle est la direction de $(MH)$ ?'),
]
ecrire('B3-methode-coordonnees-du-projete', modele(
    'Méthode : coordonnées du projeté orthogonal',
    'Étapes à ranger : perpendiculaire Δ par M (vecteur normal de d), équation, système, H ; ou MH = kn, '
    'H en fonction de k, H ∈ d, conclure.',
    b3, specs_ranger(0, ordre('B3-0')) + specs_ranger(1, ordre('B3-1')), R_331, level=2))

b4 = [
    choix('Dans un repère orthonormé, on connaît une équation de la droite $d$ et les coordonnées du point '
          '$M$. Pour obtenir la **distance du point $M$ à la droite $d$**, on calcule :',
          'la longueur $MH$, où $H$ est le projeté orthogonal de $M$ sur $d$',
          ['la longueur $MA$, où $A$ est un point quelconque de $d$', 'la norme d\'un vecteur normal à $d$',
           'la distance $OM$, où $O$ est l\'origine du repère'],
          ['La distance de $M$ à $d$ est la plus courte des distances de $M$ à un point de $d$.',
           'Elle est atteinte au projeté orthogonal $H$ : on calcule $MH$.'],
          'Parmi les points de $d$, lequel est le plus proche de $M$ ?'),
    choix('Dans un repère orthonormé, $H$ est le projeté orthogonal de $M$ sur la droite $d$, et $A$ est un autre '
          'point de $d$. Que peut-on dire ?',
          '$MH<MA$',
          ['$MH=MA$', '$MH>MA$', 'on ne peut pas comparer $MH$ et $MA$'],
          ['Le triangle $MHA$ est rectangle en $H$ : par Pythagore, $MA^2=MH^2+HA^2>MH^2$.',
           'Donc $MH<MA$ : $MH$ est bien la plus courte distance de $M$ à un point de $d$.'],
          'Quel est le type du triangle $MHA$ ?'),
]
ecrire('B4-methode-distance-point-droite', modele(
    'Méthode : distance d\'un point à une droite',
    'Choix simple : la distance de M à d est MH, H projeté de M sur d ; MH < MA pour tout autre point A de d.',
    b4, specs_choix(0, 4) + specs_choix(1, 4), R_331))

# =============================================================================================
# C. Équation de cercle
# =============================================================================================

c1 = [
    carte('Équation du cercle de centre $\\Omega(a\\,;b)$ et de rayon $r$, dans un repère orthonormé ? Une '
          'équation $x^2+y^2+\\alpha x+\\beta y+\\gamma=0$ est-elle toujours celle d\'un cercle ?',
          ['$M(x\\,;y)$ est sur le cercle si et seulement si $\\Omega M^2=r^2$, c\'est-à-dire '
           '$(x-a)^2+(y-b)^2=r^2$.',
           'En développant, on obtient une équation de la forme $x^2+y^2+\\alpha x+\\beta y+\\gamma=0$.',
           'Réciproquement, en complétant les carrés on écrit $(x-a)^2+(y-b)^2=k$ : si $k>0$, c\'est le cercle '
           'de centre $(a\\,;b)$ et de rayon $\\sqrt{k}$ ; si $k=0$, un point ; si $k<0$, aucun point.'],
          'Un point du cercle est à la distance $r$ du centre.'),
]
ecrire('C1-carte-equation-de-cercle', modele(
    'Carte : équation d\'un cercle',
    'Carte : (x − a)² + (y − b)² = r² ; forme développée ; complétée, (x − a)² + (y − b)² = k : cercle, point '
    'ou vide.',
    c1, [], R_329, carte=True))

c2 = [
    choix('Dans un repère orthonormé, l\'ensemble des points $M(x\\,;y)$ tels que $(x+2)^2+(y-5)^2=9$ est :',
          'le cercle de centre $(-2\\,;5)$ et de rayon $3$',
          ['le cercle de centre $(2\\,;-5)$ et de rayon $3$', 'le cercle de centre $(-2\\,;5)$ et de rayon $9$',
           'le cercle de centre $(2\\,;5)$ et de rayon $3$'],
          ['$(x+2)^2=\\left(x-(-2)\\right)^2$ : l\'abscisse du centre est $-2$ ; l\'ordonnée est $5$.',
           '$9=3^2$ : le rayon est $3$, pas $9$.'],
          'Écris $(x+2)^2$ sous la forme $(x-a)^2$.'),
    choix('Dans un repère orthonormé, l\'ensemble des points $M(x\\,;y)$ tels que $(x-1)^2+y^2=7$ est :',
          'le cercle de centre $(1\\,;0)$ et de rayon $\\sqrt{7}$',
          ['le cercle de centre $(1\\,;0)$ et de rayon $7$', 'le cercle de centre $(1\\,;0)$ et de rayon '
           '$\\dfrac{7}{2}$', 'le cercle de centre $(-1\\,;0)$ et de rayon $\\sqrt{7}$'],
          ['$y^2=(y-0)^2$ : le centre est $(1\\,;0)$.',
           'Le second membre est le carré du rayon : $r^2=7$, donc $r=\\sqrt{7}$.'],
          'Le second membre est-il le rayon, ou son carré ?'),
    choix('Dans un repère orthonormé, l\'ensemble des points $M(x\\,;y)$ tels que $(x-3)^2+(y+1)^2=-4$ est :',
          'l\'ensemble vide',
          ['le cercle de centre $(3\\,;-1)$ et de rayon $2$', 'le cercle de centre $(3\\,;-1)$ et de rayon $4$',
           'le point $(3\\,;-1)$'],
          ['Une somme de deux carrés est toujours positive ou nulle.',
           'Elle ne peut pas valoir $-4$ : aucun point ne vérifie l\'équation.'],
          'Quel est le signe d\'une somme de carrés ?'),
]
ecrire('C2-cours-lire-centre-et-rayon', modele(
    'Cours : lire le centre et le rayon d\'un cercle',
    'Choix : (x + 2)² + (y − 5)² = 9 → centre (−2 ; 5), rayon 3 ; second membre 7 → rayon √7 ; second membre '
    'négatif → aucun point.',
    c2, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_329))

c3 = [
    ranger('Dans un repère orthonormé, on cherche le centre et le rayon de l\'ensemble $\\mathcal{C}$ d\'équation '
           '$x^2+y^2-4x+6y-3=0$. Range les étapes dans l\'ordre.',
           ['Regrouper : $(x^2-4x)+(y^2+6y)-3=0$',
            'Compléter les carrés : $x^2-4x=(x-2)^2-4$ et $y^2+6y=(y+3)^2-9$',
            'Écrire : $(x-2)^2+(y+3)^2=16$',
            'Conclure : $16>0$, $\\mathcal{C}$ est le cercle de centre $(2\\,;-3)$ et de rayon $4$'],
           ['On regroupe les termes en $x$ et en $y$, puis on écrit chaque groupe comme un carré moins une '
            'constante.',
            'On obtient $(x-a)^2+(y-b)^2=k$ et on conclut selon le signe de $k$.'],
           'Quelle forme d\'équation fait voir le centre et le rayon ?'),
    ranger('Dans un repère orthonormé, on cherche la nature de l\'ensemble $\\mathcal{E}$ d\'équation '
           '$x^2+y^2+2x-8y+21=0$. Range les étapes dans l\'ordre.',
           ['Regrouper : $(x^2+2x)+(y^2-8y)+21=0$',
            'Compléter les carrés : $x^2+2x=(x+1)^2-1$ et $y^2-8y=(y-4)^2-16$',
            'Écrire : $(x+1)^2+(y-4)^2=-4$',
            'Conclure : $-4<0$, $\\mathcal{E}$ est l\'ensemble vide'],
           ['On regroupe, on complète les carrés, puis on regarde le signe du second membre.',
            'Une somme de carrés ne peut pas être négative : aucun point.'],
           'Quelle forme d\'équation fait voir le centre et le rayon ?'),
]
ecrire('C3-methode-centre-et-rayon', modele(
    'Méthode : centre et rayon d\'une équation développée',
    'Étapes à ranger : regrouper, compléter les carrés, écrire (x − a)² + (y − b)² = k, conclure selon le '
    'signe de k.',
    c3, specs_ranger(0, ordre('C3-0')) + specs_ranger(1, ordre('C3-1')), R_419, level=2))

c4 = [
    choix('Dans un repère orthonormé, on connaît les coordonnées du centre $\\Omega$ d\'un cercle et d\'un point '
          '$A$ du cercle. Pour écrire son équation $(x-a)^2+(y-b)^2=r^2$, il reste à calculer :',
          '$r^2=\\Omega A^2$',
          ['$r=\\Omega A^2$', '$r^2=OA^2$, avec $O$ l\'origine', 'le milieu de $[\\Omega A]$'],
          ['Le rayon est la distance du centre à un point du cercle : $r=\\Omega A$.',
           'L\'équation demande $r^2=\\Omega A^2=(x_A-x_\\Omega)^2+(y_A-y_\\Omega)^2$ : pas de racine à '
           'prendre.'],
          'Quelle distance est égale au rayon ?'),
    choix('Dans un repère orthonormé, on connaît les coordonnées de $A$ et $B$. Pour écrire l\'équation du cercle '
          'de **diamètre $[AB]$**, on calcule :',
          'le milieu $I$ de $[AB]$ (le centre) et $r^2=\\dfrac{AB^2}{4}$',
          ['le milieu $I$ de $[AB]$ et $r^2=AB^2$', 'le point $A$ (le centre) et $r^2=AB^2$',
           'le milieu $I$ de $[AB]$ et $r^2=\\dfrac{AB^2}{2}$'],
          ['Le centre est le milieu $I$ du diamètre, et le rayon vaut la moitié du diamètre : '
           '$r=\\dfrac{AB}{2}$.',
           'Donc $r^2=\\dfrac{AB^2}{4}$ (on peut aussi calculer $IA^2$).'],
          'Le rayon est quelle fraction du diamètre ?'),
    choix('Dans un repère orthonormé, un cercle de centre $\\Omega$ connu est **tangent** à une droite $d$ dont '
          'on connaît une équation. Pour obtenir son rayon, on calcule :',
          'la distance $\\Omega H$, où $H$ est le projeté orthogonal de $\\Omega$ sur $d$',
          ['la distance de $\\Omega$ à l\'origine', 'la distance de $\\Omega$ à un point quelconque de $d$',
           'la norme d\'un vecteur normal à $d$'],
          ['Le cercle touche $d$ en un seul point $H$, et la tangente est perpendiculaire au rayon $[\\Omega H]$.',
           '$H$ est donc le projeté orthogonal de $\\Omega$ sur $d$, et le rayon est la distance $\\Omega H$ de '
           '$\\Omega$ à $d$.'],
          'Le rayon au point de contact est perpendiculaire à la tangente.'),
]
ecrire('C4-methode-equation-du-cercle-que-calculer', modele(
    'Méthode : équation d\'un cercle, que calculer ?',
    'Choix simple : centre et point → r² = ΩA² ; diamètre [AB] → milieu et AB²/4 ; centre et tangente → '
    'distance du centre à la droite (projeté).',
    c4, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_332))

# =============================================================================================
# D. Configurations dans un repère
# =============================================================================================

d1 = [
    choix('$ABCD$ est un **carré**. Pour étudier la figure dans un repère orthonormé, on choisit :',
          'le repère $\\left(A\\,;' + AB + ',' + VA('AD') + '\\right)$',
          ['le repère $\\left(A\\,;' + AB + ',' + AC + '\\right)$', 'le repère $\\left(A\\,;' + AC + ','
           + VA('BD') + '\\right)$', 'le repère $\\left(A\\,;' + AB + ',' + VA('BC') + '\\right)$ avec '
           '$B$ pour origine'],
          ['$' + AB + '$ et $' + VA('AD') + '$ sont orthogonaux et de même norme (le côté du carré) : le repère '
           'est orthonormé, et les sommets ont des coordonnées simples.',
           '$A(0\\,;0)$, $B(1\\,;0)$, $C(1\\,;1)$, $D(0\\,;1)$.'],
          'Il faut deux vecteurs orthogonaux et de même norme.'),
    choix('$ABCD$ est un **rectangle** avec $AB=4$ et $AD=3$. Pour étudier la figure dans un repère '
          '**orthonormé**, on choisit :',
          'l\'origine $A$, l\'axe des abscisses $(AB)$, l\'axe des ordonnées $(AD)$, et l\'unité $1$',
          ['le repère $\\left(A\\,;' + AB + ',' + VA('AD') + '\\right)$',
           'le repère $\\left(A\\,;' + AB + ',' + AC + '\\right)$',
           'l\'origine $C$ et l\'unité $AB$'],
          ['$' + AB + '$ et $' + VA('AD') + '$ sont orthogonaux mais n\'ont pas la même norme ($4$ et $3$) : '
           'le repère $\\left(A\\,;' + AB + ',' + VA('AD') + '\\right)$ n\'est pas orthonormé.',
           'Avec l\'unité $1$ sur les axes $(AB)$ et $(AD)$ : $A(0\\,;0)$, $B(4\\,;0)$, $C(4\\,;3)$, $D(0\\,;3)$.'],
          'Les deux vecteurs d\'un repère orthonormé ont la même norme.'),
    choix('$ABC$ est un triangle **rectangle en $A$**. Pour étudier la figure dans un repère orthonormé, on prend :',
          'l\'origine en $A$, les axes portés par $(AB)$ et $(AC)$',
          ['l\'origine en $B$, les axes portés par $(AB)$ et $(BC)$', 'l\'origine au milieu de $[BC]$, les axes '
           'portés par $(BC)$ et $(AB)$', 'l\'origine en $A$, les axes portés par $(AB)$ et $(BC)$'],
          ['Les côtés de l\'angle droit, $(AB)$ et $(AC)$, sont perpendiculaires : ils font de bons axes.',
           'Alors $A(0\\,;0)$, $B(AB\\,;0)$ et $C(0\\,;AC)$.'],
          'Où sont les deux droites perpendiculaires de la figure ?'),
]
ecrire('D1-methode-choisir-un-repere', modele(
    'Méthode : choisir un repère pour étudier une figure',
    'Choix simple : carré → (A ; AB, AD) ; rectangle 4 × 3 → axes (AB), (AD) d\'unité 1 (pas orthonormé '
    'sinon) ; triangle rectangle en A → origine A, axes sur les côtés de l\'angle droit.',
    d1, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_437))

# --- D2 · Phare et bateau ------------------------------------------------------------------------

SH_PB = {'blankDefaults': {'acceptDecimal': True}, 'cleanCoefficients': True}
OPT_PB = {'constraints': {'spaces': 'off'}}

M_D2_XP = ('Tu as gardé l\'abscisse du phare : $H$ est sur la route, et le trajet de $P$ à $H$ est perpendiculaire '
           'à la route, pas vertical.')
M_D2_YP = ('Tu as gardé l\'ordonnée du phare : $H$ est sur la route, et le trajet de $P$ à $H$ est perpendiculaire '
           'à la route, pas horizontal.')
M_D2_ECHANGE = 'Tu as échangé l\'abscisse et l\'ordonnée de $H$.'
M_D2_SENS = ('Tu es parti dans le mauvais sens le long du vecteur normal : vérifie que ton point $H$ est bien sur '
             'la route.')
M_D2_CARRE = 'Tu as donné $PH^2$ : il reste à prendre la racine carrée.'
M_D2_OH = ('Tu as calculé la distance de $H$ à l\'origine du repère : on cherche la distance du phare $P$ au '
           'point $H$.')
M_D2_VERTICALE = ('Tu as mesuré l\'écart vertical entre le phare et la route : la plus courte distance se mesure '
                  'perpendiculairement à la route, jusqu\'au projeté $H$.')

V_D2 = [var('a', '1..3;±'), var('b', '1..3;±'), var('xH', '-4..4'), var('yH', '-4..4'), var('t', '1..2;±'),
        var('r', '3..9'), var('xP', 'eval:xH+t*a'), var('yP', 'eval:yH+t*b'), var('c', 'eval:-(a*xH+b*yH)'),
        var('S', 'eval:a*a+b*b'), var('z', 'eval:(1+sign(t*t*S-r*r))/2')]
C_D2 = ['c != 0', 't*t*S != r*r', 'xH != yH', 'yH != xP', 'xH != yP', 'xH*xH+yH*yH != t*t*S',
        'abs(xP) <= 7', 'abs(yP) <= 7']


def d2_cases():
    return [
        case('{{xH}}', [erreur('{{xP}}', M_D2_XP, 'Abscisse du phare'),
                        erreur('{{yH}}', M_D2_ECHANGE, 'Coordonnées échangées'),
                        erreur('{{eval:xH+2*t*a}}', M_D2_SENS, 'Mauvais sens')]),
        case('{{yH}}', [erreur('{{yP}}', M_D2_YP, 'Ordonnée du phare'),
                        erreur('{{xH}}', M_D2_ECHANGE, 'Coordonnées échangées'),
                        erreur('{{eval:yH+2*t*b}}', M_D2_SENS, 'Mauvais sens')]),
        case('{{eval:abs(t)*sqrt(S)}}', [erreur('{{eval:t*t*S}}', M_D2_CARRE, 'PH²'),
                                         erreur('{{eval:sqrt(xH*xH+yH*yH)}}', M_D2_OH, 'Distance OH'),
                                         erreur('{{eval:abs(t)*S/abs(b)}}', M_D2_VERTICALE, 'Écart vertical')]),
        case('{{z}}'),
    ]


Q_D2 = ('\n\n**1.** Détermine les coordonnées du point $H$ de la route le plus proche du phare.\n\n'
        '$H(?\\,;\\,?)$\n\n**2.** Calcule la distance $PH$, en valeur exacte.\n\n$PH=?~\\unit{km}$\n\n'
        '**3.** Le bateau capte-t-il le signal du phare à un moment de sa route ?\n\n'
        '```choix\nmelanger: non\n- Oui\n- Non\n```')
ETAPES_D2 = [
    'Un vecteur normal à la route est $' + NV + VC('{{a}}', '{{b}}') + '$. $H$ est le projeté orthogonal de $P$ '
    'sur la route : $' + VA('PH') + '=k' + NV + '$, soit $H\\left({{xP}}{{a;+}}k\\,;\\,{{yP}}{{b;+}}k\\right)$.',
    '$H$ est sur la route : on remplace dans l\'équation et on trouve $k={{eval:-t}}$, d\'où '
    '$H\\left(\\mathbf{ {{xH}} }\\,;\\,\\mathbf{ {{yH}} }\\right)$.',
    '$PH=\\lvert k\\rvert\\times\\lVert' + NV + '\\rVert={{eval:abs(t)}}\\sqrt{ {{S}} }=\\mathbf{ '
    '{{eval:abs(t)*sqrt(S)}} }~\\unit{km}$.',
    'On compare à la portée : $PH^2={{eval:t*t*S}}$ et ${{r}}^2={{eval:r*r}}$. '
    '{{if:z==0|$PH$ est plus petite que la portée : le bateau capte le signal (**oui**).|$PH$ est plus grande '
    'que la portée : le bateau ne capte jamais le signal (**non**).}}',
]
d2 = [
    variation('Dans un repère orthonormé (unité : le kilomètre), un phare est placé au point $P({{xP}}\\,;\\,{{yP}})$ ; '
              'son signal porte à ${{r}}~\\unit{km}$. Un bateau suit une route rectiligne d\'équation '
              '${{a}}x{{b;+}}y{{c;+}}=0$.' + Q_D2,
              V_D2, d2_cases(), ETAPES_D2,
              'Le point de la route le plus proche du phare est son projeté orthogonal sur la route.'),
    variation('Dans un repère orthonormé (unité : le kilomètre), un phare est placé au point $P({{xP}}\\,;\\,{{yP}})$ ; '
              'son signal porte à ${{r}}~\\unit{km}$. Un bateau suit une route rectiligne qui passe par le point '
              '$Q({{eval:xH-s*b}}\\,;\\,{{eval:yH+s*a}})$, dans la direction du vecteur $' + U
              + VC('{{eval:-b}}', '{{a}}') + '$.' + Q_D2,
              V_D2 + [var('s', '1..2;±')], d2_cases(),
              ['Un vecteur normal à la route est orthogonal à $' + U + '$ : $' + NV + VC('{{a}}', '{{b}}')
               + '$ convient.'] + ETAPES_D2,
              'Commence par un vecteur normal à la route : il est orthogonal à $' + U + '$.'),
]
for v in d2:
    v['conditions'] = list(C_D2)
d2[1]['conditions'] += ['abs(xH-s*b) <= 7', 'abs(yH+s*a) <= 7']
X2 = {'a': 2, 'b': 1, 'xH': 1, 'yH': 2, 't': 2, 'r': 5}
X2b = dict(X2, s=1)
JUSTE2 = ['1', '2', '2\\sqrt{5}', '0']


def faux(juste, k, val):
    r = list(juste)
    r[k] = val
    return r


d2s = []
for vi, X in ((0, X2), (1, X2b)):
    d2s += [
        spec('H(1 ; 2), PH = 2√5, capté', vi, JUSTE2, 'correct', X),
        spec('Pas capté', vi, faux(JUSTE2, 3, '1'), 'incorrect', X),
        spec('Abscisse du phare', vi, faux(JUSTE2, 0, '5'), 'incorrect', X, M_D2_XP),
        spec('Échange (abscisse)', vi, faux(JUSTE2, 0, '2'), 'incorrect', X, M_D2_ECHANGE),
        spec('Mauvais sens (abscisse)', vi, faux(JUSTE2, 0, '9'), 'incorrect', X, M_D2_SENS),
        spec('Ordonnée du phare', vi, faux(JUSTE2, 1, '4'), 'incorrect', X, M_D2_YP),
        spec('Échange (ordonnée)', vi, faux(JUSTE2, 1, '1'), 'incorrect', X, M_D2_ECHANGE),
        spec('Mauvais sens (ordonnée)', vi, faux(JUSTE2, 1, '6'), 'incorrect', X, M_D2_SENS),
        spec('PH²', vi, faux(JUSTE2, 2, '20'), 'incorrect', X, M_D2_CARRE),
        spec('Distance OH', vi, faux(JUSTE2, 2, '\\sqrt{5}'), 'incorrect', X, M_D2_OH),
        spec('Écart vertical', vi, faux(JUSTE2, 2, '10'), 'incorrect', X, M_D2_VERTICALE),
    ]
ecrire('D2-probleme-phare-et-bateau', modele(
    'Problème : le phare et le bateau',
    'Un phare en P, une route droite (équation, ou point et direction) : point H de la route le plus proche '
    '(projeté), distance PH exacte, le bateau capte-t-il le signal ?',
    d2, d2s, R_437, level=2, delay=300, cours=False, shared=SH_PB, options=OPT_PB))

# --- D3 · Route tangente à un rond-point ----------------------------------------------------------

M_D3_OA = ('Ta droite passe par $\\Omega$ et par $A$ : la route est perpendiculaire au rayon, donc '
           '$' + VA('\\Omega A') + '$ en est un vecteur normal.')
M_D3_CENTRE = 'Ta droite passe par le centre $\\Omega$ : la route passe par le point de contact $A$.'
M_D3_SIGNE = 'Le point $A$ ne vérifie pas ton équation : vérifie le signe du terme constant.'
M_D3_ORD = ('Tu as cherché où la route coupe l\'axe des ordonnées : sur l\'axe des abscisses, c\'est l\'ordonnée '
            'qui est nulle.')
M_D3_SIGNE_X = 'Vérifie le signe : on remplace $y$ par $0$ dans l\'équation de la route, puis on résout.'
M_D3_XA = ('Tu as donné l\'abscisse du point de contact $A$ : on cherche le point de la route qui est sur l\'axe '
           'des abscisses.')

V_D3 = [var('p', '1..4;±'), var('q', '1..4;±'), var('xO', '-3..3'), var('yO', '-3..3'),
        var('xA', 'eval:xO+p'), var('yA', 'eval:yO+q'), var('c', 'eval:-(p*xA+q*yA)'),
        var('R2', 'eval:p*p+q*q')]
C_D3 = ['c != 0', 'p != q', 'yA != 0']


def d3_cases():
    return [
        {'answerKind': 'equation', 'expectedAnswer': '{{p}}x{{q;+}}y{{c;+}}=0', 'expectedErrors': [
            erreur('{{q}}x{{eval:-p;+}}y{{eval:p*yA-q*xA;+}}=0', M_D3_OA, 'Droite (ΩA)'),
            erreur('{{p}}x{{q;+}}y{{eval:-(p*xO+q*yO);+}}=0', M_D3_CENTRE, 'Passe par le centre'),
            erreur('{{p}}x{{q;+}}y{{eval:-c;+}}=0', M_D3_SIGNE, 'Signe du terme constant')]},
        case('{{eval:-c/p}}', [erreur('{{eval:-c/q}}', M_D3_ORD, 'Axe des ordonnées'),
                               erreur('{{eval:c/p}}', M_D3_SIGNE_X, 'Signe'),
                               erreur('{{xA}}', M_D3_XA, 'Abscisse de A')]),
    ]


Q_D3 = ('\n\n**1.** Donne une équation cartésienne de la route.\n\n$?$\n\n'
        '**2.** La route coupe l\'axe des abscisses en un point. Quelle est son abscisse ?\n\n$x=?$')
ETAPES_D3 = [
    'La route est tangente au cercle en $A$ : elle est perpendiculaire au rayon $[\\Omega A]$, donc $'
    + VA('\\Omega A') + VC('{{p}}', '{{q}}') + '$ est un vecteur normal.',
    'Elle a une équation de la forme ${{p}}x{{q;+}}y+c=0$ ; $A$ est sur la route, d\'où $c={{c}}$ : '
    '$\\mathbf{ {{p}}x{{q;+}}y{{c;+}}=0 }$.',
    'Sur l\'axe des abscisses, $y=0$ : ${{p}}x{{c;+}}=0$, d\'où $x=\\mathbf{ {{eval:-c/p}} }$.',
]
d3 = [
    variation('Dans un repère orthonormé (unité : la dizaine de mètres), un rond-point circulaire a pour centre '
              '$\\Omega({{xO}}\\,;\\,{{yO}})$. Une route rectiligne touche le rond-point en un seul point, '
              '$A({{xA}}\\,;\\,{{yA}})$ : elle est tangente au cercle en $A$.' + Q_D3,
              V_D3, d3_cases(), ETAPES_D3,
              'La tangente en $A$ est perpendiculaire au rayon $[\\Omega A]$.'),
    variation('Dans un repère orthonormé (unité : la dizaine de mètres), le bord d\'un rond-point a pour équation '
              '$(x{{eval:-xO;+}})^2+(y{{eval:-yO;+}})^2={{R2}}$. Une route rectiligne touche le rond-point en un '
              'seul point, $A({{xA}}\\,;\\,{{yA}})$ : elle est tangente au cercle en $A$.' + Q_D3,
              V_D3, d3_cases(),
              ['Le centre du rond-point se lit sur l\'équation : $\\Omega({{xO}}\\,;\\,{{yO}})$.'] + ETAPES_D3,
              'Lis le centre sur l\'équation, puis pense au rayon $[\\Omega A]$.'),
]
for v in d3:
    v['conditions'] = list(C_D3)
d3[1]['conditions'] += ['xO != 0', 'yO != 0']
X3 = {'p': 2, 'q': 3, 'xO': 1, 'yO': 1}
JUSTE3 = ['2x+3y-18=0', '9']
d3s = []
for vi in (0, 1):
    d3s += [
        spec('A(3 ; 4) : 2x + 3y − 18 = 0, x = 9', vi, JUSTE3, 'correct', X3),
        spec('Multiple de l\'équation', vi, ['-4x-6y+36=0', '9'], 'correct', X3),
        spec('Droite (ΩA)', vi, faux(JUSTE3, 0, '3x-2y-1=0'), 'incorrect', X3, M_D3_OA),
        spec('Passe par le centre', vi, faux(JUSTE3, 0, '2x+3y-5=0'), 'incorrect', X3, M_D3_CENTRE),
        spec('Signe du terme constant', vi, faux(JUSTE3, 0, '2x+3y+18=0'), 'incorrect', X3, M_D3_SIGNE),
        spec('Axe des ordonnées', vi, faux(JUSTE3, 1, '6'), 'incorrect', X3, M_D3_ORD),
        spec('Signe', vi, faux(JUSTE3, 1, '-9'), 'incorrect', X3, M_D3_SIGNE_X),
        spec('Abscisse de A', vi, faux(JUSTE3, 1, '3'), 'incorrect', X3, M_D3_XA),
    ]
ecrire('D3-probleme-route-tangente-au-rond-point', modele(
    'Problème : la route tangente au rond-point',
    'Rond-point de centre Ω (donné, ou lu sur l\'équation du cercle), route tangente en A : équation de la '
    'route (vecteur normal ΩA), abscisse du point où elle coupe l\'axe des abscisses.',
    d3, d3s, R_437, level=2, delay=240, cours=False, shared=SH_PB, options=OPT_PB))

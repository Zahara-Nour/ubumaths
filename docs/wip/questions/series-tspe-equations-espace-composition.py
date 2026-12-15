# Découpage et composition des séries de « De la figure aux calculs : représenter les objets de l'espace par des
# équations » (Tle spé, chapitre 10)
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (N1…N13, phase 0 du lot) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni démonstration,
# ni « Pour aller plus loin »), plus une question de chaque neuf évaluable.
# t = 'Préparation' : section « Préparation » (niveauxPreparation ["1_SPE", "2"]).
import json
import sys

P1 = 'Représenter droites et plans'
P2 = "Systèmes et configurations dans l'espace"
RP = 'représentation paramétrique'
EQ = 'vecteur normal et équation cartésienne'
PR = 'positions relatives et intersections'
OD = "Orthogonalité et distances dans l'espace"
S = [
 # --- Partie 1 : Représenter droites et plans ----------------------------------------------------------------
 dict(p=P1, g="Représentation paramétrique d'une droite", r=RP, t='Cours', m=[], ecrire=[
  "N1 Carte : représentation paramétrique de la droite passant par A de vecteur directeur u⃗ (x = x_A + at, y = y_A + bt, z = z_A + ct, t ∈ ℝ) ; un point de la droite ↔ une valeur de t ; une droite a une infinité de représentations — TSPE-363",
  "N2 Vrai ou faux (4 var. : une droite a une seule représentation paramétrique — faux ; les coefficients de t donnent un vecteur directeur — vrai ; t = 0 donne le point A — vrai ; un point de d correspond à deux valeurs de t — faux) ×2 — TSPE-366"],
  note="3 questions. Aucun Cours aujourd'hui sur les représentations paramétriques."),
 dict(p=P1, g="Représentation paramétrique d'une droite", r=RP, t='Méthodes', m=[], ecrire=[
  "N3 « Quelle démarche ? » (choix simple, 4 var. : M appartient-il à d ? → trouver t avec une équation, vérifier les deux autres ; représentation de (AB) → le point A et le vecteur AB⃗ ; droite par A parallèle à d′ → le point A et le vecteur directeur lu sur d′ ; deux représentations décrivent-elles la même droite ? → vecteurs directeurs colinéaires et un point de l'une sur l'autre) ×3 — TSPE-365"],
  note="3 questions : choisir sans calculer. Aucune Méthode aujourd'hui."),
 dict(p=P1, g="Représentation paramétrique d'une droite", r=RP, t='Applications',
  m=[('6c2e48c3', 3), ('33be404b', 5)], ecrire=[],
  note="8 questions : écrire une représentation (point et vecteur, deux points, parallèle à une droite) ; lire un vecteur directeur, un point de paramètre donné, le paramètre d'un point, des coordonnées manquantes, quels points sont sur d. 0003deae (vecteur directeur de (AB)) écarté : 6c2e48c3 v2 le demande déjà."),
 dict(p=P1, g="Équation cartésienne d'un plan", r=EQ, t='Cours', m=[('86efd357', 2, [0, 1])], ecrire=[
  "N4 Carte : un plan de vecteur normal n⃗(a ; b ; c) a une équation ax + by + cz + d = 0 ; réciproquement, ax + by + cz + d = 0 avec (a, b, c) ≠ (0, 0, 0) est l'équation d'un plan de vecteur normal n⃗(a ; b ; c) ; plans x = k, y = k, z = k — TSPE-364",
  "N5 Vrai ou faux (4 var. : dans l'espace, 2x − y + 3 = 0 est l'équation d'une droite — faux, c'est un plan ; un plan a une infinité d'équations cartésiennes — vrai ; (1 ; 2 ; 3) est normal au plan x + 2y + 3z = 4 — vrai ; le vecteur (a ; b ; d) est normal au plan ax + by + cz + d = 0 — faux) ×2 — TSPE-565"],
  note="5 questions : la carte, deux vrai ou faux, et les deux « À savoir » de 86efd357 (nature d'un ensemble défini par une équation, plan x = k parallèle à quel plan de coordonnées), choix sur le cours : Cours, pas Applications."),
 dict(p=P1, g="Équation cartésienne d'un plan", r=EQ, t='Méthodes', m=[], ecrire=[
  "N6 « Quelle démarche ? » pour une équation de plan (choix simple, 4 var. : un point et un vecteur normal → ax + by + cz + d = 0 puis d par le point ; plan parallèle à un plan donné → même vecteur normal ; plan médiateur de [AB] → vecteur normal AB⃗ et le milieu de [AB] ; plan orthogonal à une droite donnée → vecteur directeur de la droite comme vecteur normal) ×3 — TSPE-367"],
  note="3 questions. Aucune Méthode aujourd'hui."),
 dict(p=P1, g="Équation cartésienne d'un plan", r=EQ, t='Applications',
  m=[('d192da3e', 4, [0, 1, 2, 3, 5]), ('35697e01', 1), ('91c7b083', 2), ('86efd357', 1, [2])], ecrire=[],
  note="8 questions : équation par un point et un vecteur normal (d seul, puis l'équation entière), plan médiateur, plan parallèle, plan contenant une droite ; coordonnée manquante d'un point du plan ; vecteur normal lu sur une équation ; d d'une équation écrite autrement. d192da3e v4 (doublon de v3) écarté, v6 et v7 (plan (ABC), plan dirigé par deux vecteurs : il faut un vecteur orthogonal à deux vecteurs, approfondissement) en « Pour aller plus loin »."),
 dict(p=P1, g="Équation cartésienne d'un plan", r=EQ, t='Démonstrations', m=[('0dacdcc5', 4)], ecrire=[],
  note="4 questions : la seule démonstration du BO du chapitre (TSPE-373), en quatre étapes. Hors bilan."),
 dict(p=P1, g=None, r='Géométrie', t='Bilan', m='BILAN', ecrire=[], note=''),
 dict(p=P1, g='Pour aller plus loin', r=OD, t='Problèmes',
  m=[('2b240d8c', 3, [0, 2, 3]), ('d192da3e', 2, [6, 7]), ('646b4cd3', 2), ('bf13ac32', 1), ('d6eebe08', 2, [0, 1])],
  ecrire=[],
  note="10 questions, hors bilan : vecteur orthogonal à deux vecteurs non colinéaires et vecteur normal à (ABC) (TSPE-375), équation du plan (ABC), équation d'une sphère (centre et rayon, centre et rayon lus sur une équation développée), point d'une sphère, plan tangent à une sphère par son équation (TSPE-376)."),
 # --- Partie 2 : Systèmes et configurations dans l'espace ----------------------------------------------------
 dict(p=P2, g='Bases et coordonnées', r='Espace', t='Méthodes', m=[], ecrire=[
  "N7 « Quel système écrire ? » (choix simple, 3 var. : trois vecteurs forment-ils une base ? → au⃗ + bv⃗ + cw⃗ = 0⃗ n'a que la solution (0, 0, 0) ; coordonnées de t⃗ dans la base → au⃗ + bv⃗ + cw⃗ = t⃗ ; quatre points coplanaires ? → AD⃗ = aAB⃗ + bAC⃗ a une solution) ×2 — TSPE-371"],
  note="2 questions : traduire par un système, sans le résoudre."),
 dict(p=P2, g='Bases et coordonnées', r='Espace', t='Applications', m=[('68b13d33', 1), ('0027cea7', 2)], ecrire=[],
  note="3 questions : trois vecteurs forment-ils une base ? coordonnées d'un vecteur dans une base (système triangulaire, puis système quelconque). Courte : c'est tout ce que ces deux points demandent."),
 dict(p=P2, g='Positions relatives et intersections', r=PR, t='Cours', m=[], ecrire=[
  "N8 Carte : intersection d'une droite et d'un plan, de deux plans : on remplace ou on résout le système ; une solution → un point, une infinité dépendant d'un paramètre → une droite, d'une équation toujours vraie → la droite est dans le plan, aucune → parallèles — TSPE-568",
  "N9 Vrai ou faux (4 var. : deux plans non parallèles se coupent selon une droite — vrai ; deux plans peuvent se couper en un seul point — faux ; si l'équation en t donne 0 = 3, la droite est strictement parallèle au plan — vrai ; deux droites non parallèles de l'espace sont sécantes — faux) ×2 — TSPE-568"],
  note="3 questions. Aucun Cours aujourd'hui sur l'interprétation des solutions."),
 dict(p=P2, g='Positions relatives et intersections', r=PR, t='Méthodes', m=[], ecrire=[
  "N10 « Quelle démarche ? » (choix simple, 4 var. : position d'une droite et d'un plan → u⃗·n⃗ ; nul : un point de la droite est-il dans le plan ? ; position de deux droites → vecteurs directeurs colinéaires ? sinon système en t et s ; position de deux plans → vecteurs normaux colinéaires ? ; point d'intersection d'une droite et d'un plan → remplacer x, y, z par la représentation dans l'équation) ×3 — TSPE-567"],
  note="3 questions. bca34573 (méthode : parallélisme et intersection, sans repère) est déjà dans les séries du ch. 4."),
 dict(p=P2, g='Positions relatives et intersections', r=PR, t='Applications',
  m=[('35c6fad0', 3), ('3bace561', 2), ('0808e518', 3), ('833cf1f1', 3)], ecrire=[],
  note="11 questions, un peu plus qu'une dizaine : chacune est une configuration du BO (deux droites, droite et plan, deux plans, trois plans), et l'interprétation (833cf1f1) est la seconde moitié du point TSPE-568. À couper en deux séries si tu préfères (« Positions relatives » / « Intersections »)."),
 dict(p=P2, g='Orthogonalité en repère', r='orthogonalité de droites et plans', t='Applications',
  m=[('23644a9c', 1), ('536db399', 1), ('c22cea08', 1), ('dcabc409', 1, [1]), ('8767110f', 1, [1])], ecrire=[],
  note="5 questions : droite orthogonale à un plan, plans perpendiculaires, direction d'une droite orthogonale à un plan, deux droites orthogonales en représentation paramétrique, équation du plan médiateur. Les modèles et variations laissés par le ch. 8 parce qu'ils demandent des équations (TSPE-567, orthogonalité)."),
 dict(p=P2, g='Projeté orthogonal en coordonnées', r='projeté orthogonal', t='Méthodes', m=[], ecrire=[
  "N11 Ranger les étapes (2 var. : coordonnées du projeté de M sur le plan ax + by + cz + d = 0 : droite passant par M de vecteur directeur n⃗, représentation paramétrique, remplacer dans l'équation, t, H ; sur la droite donnée par A et u⃗ : H = A + tu⃗, MH⃗·u⃗ = 0, t, H) ×2 — TSPE-369"],
  note="2 questions : la démarche, sans les calculs. fa5d969f (étapes du calcul d'une distance, sans équation) est dans la série du ch. 8."),
 dict(p=P2, g='Projeté orthogonal en coordonnées', r='projeté orthogonal', t='Applications',
  m=[('eae25eba', 3), ('95f04c3e', 2), ('31b49cdf', 2), ('4f056eb3', 1, [1])], ecrire=[],
  note="8 questions : projeté sur une droite (point et vecteur, représentation paramétrique, deux points), sur un plan d'équation donnée (quelconque, z = h), distance d'un point à un plan d'équation donnée (exacte, arrondie), distance d'un point à une droite en représentation paramétrique (4f056eb3 v2, laissée par le ch. 8)."),
 dict(p=P2, g='Configurations dans un solide', r='Géométrie', t='Problèmes', m=[('aaa16821', 1, [2])], ecrire=[
  "N12 Cube ABCDEFGH, repère (A ; AB⃗, AD⃗, AE⃗) : représentation paramétrique de (EC) (cases), équation du plan (BDG) donnée, vérifier un point (choix), point d'intersection de (EC) et (BDG) (cases : t = 2/3 et les coordonnées) ×1 — TSPE-567",
  "N13 Tétraèdre OABC, A(a ; 0 ; 0), B(0 ; b ; 0), C(0 ; 0 ; c) : vecteur normal à (ABC), équation de (ABC), coordonnées du projeté H de O, distance OH (cases) ×1 — TSPE-369"],
  note="3 questions : volume d'un tétraèdre par la hauteur (aaa16821 v3, plan d'équation donnée, laissée par le ch. 8), deux problèmes de bac sur un solide."),
 dict(p=P2, g=None, r='Géométrie', t='Bilan', m='BILAN', ecrire=[], note=''),
 dict(p=P2, g='Pour aller plus loin', r='Géométrie', t='Problèmes',
  m=[('b9696ffd', 3), ('2b240d8c', 1, [1]), ('15f1bdd0', 2), ('34b03dee', 2), ('8767110f', 1, [2])], ecrire=[],
  note="9 questions, hors bilan : intersection de deux plans (TSPE-374 : la droite d'intersection, plans parallèles, un point de la droite, vecteur directeur), sphère et droite (TSPE-377), sphère et plan (TSPE-360, laissé par le ch. 8 : équation de sphère), ensemble des M tels que MA⃗·MB⃗ = 0."),
 # --- Préparation (1re spé, 2de) --------------------------------------------------------------------------------
 dict(p='Préparation', g='Équations de droites dans le plan', r=None, t='Préparation',
  m=[('53fbdece', 1), ('36c21f21', 1), ('d8a958ba', 2), ('71d10661', 2), ('e710f32f', 2), ('ecb6c280', 1)], ecrire=[],
  note="9 questions de 2de et de 1re spé : vecteur directeur d'une droite donnée par une équation, équation par un point et un vecteur directeur, vecteur normal lu sur une équation, équation par un point et un vecteur normal, vecteur normal ou directeur : ce que le chapitre reprend avec une coordonnée de plus (le plan ax + by + cz + d = 0)."),
 dict(p='Préparation', g='Systèmes de deux équations', r=None, t='Préparation', m=[('17ebe187', 3)], ecrire=[],
  note="3 questions de 2de : substitution (deux var.) et combinaison, ce que demandent les intersections et les coordonnées dans une base."),
]

ECARTES = {
 '0003deae': "vecteur directeur de (AB) : 6c2e48c3 v2 le demande déjà, avec la représentation entière",
 'bca34573': "méthode « parallélisme et intersection » : sans repère, déjà dans les séries du ch. 4",
 'fa5d969f': "étapes du calcul d'une distance (sans équation) : série du ch. 8",
}

# Modèles publiés repris sans erreur prévue sur une case d'écriture (variations retenues) : complétés au lot.
SANS_ERREUR = {}  # rempli par sans_erreur() depuis l'export de prod

CARTES = set()  # aucune carte publiée retenue : les trois cartes sont des neufs (N1, N4, N8)


def bilans():
    """Remplit chaque bilan : un exemplaire de chaque modèle évaluable des séries de sa partie, plus les neufs."""
    for b in S:
        if b['m'] != 'BILAN':
            continue
        vus, items, neufs = set(), [], []
        for s in S:
            if s['p'] != b['p'] or s['m'] == 'BILAN' or s['t'] in ('Démonstrations', 'Algorithmes') \
                    or s['g'] == 'Pour aller plus loin':
                continue
            for m in s['m']:
                if m[0] in CARTES:
                    continue
                if m[0] in vus:  # même modèle dans deux séries de la partie : variations réunies
                    i = next(k for k, it in enumerate(items) if it[0] == m[0])
                    if len(items[i]) > 2 and len(m) > 2:
                        items[i] = (m[0], 1, sorted(set(items[i][2]) | set(m[2])))
                    continue
                vus.add(m[0])
                items.append((m[0], 1, m[2]) if len(m) > 2 else (m[0], 1))
            neufs += [e.split(' ')[0] for e in s['ecrire'] if 'Carte' not in e.split(':')[0]]
        b['m'], b['neufs'] = items, neufs
        b['note'] = f"{len(items) + len(neufs)} questions : un exemplaire de chaque modèle évaluable de la partie" \
            + (f", plus {', '.join(neufs)}" if neufs else '') + '. Ni démonstration, ni programme.'


def sans_erreur(dossiers):
    """Cases d'écriture sans erreur prévue, variation par variation (case choix : ni erreur ni avertissement)."""
    import glob
    import os
    fichiers = {os.path.basename(f)[:8]: f for d in dossiers for f in glob.glob(os.path.join(d, '*.json'))}
    for s in S:
        if s['t'] == 'Bilan':
            continue
        for m in s['m']:
            d = json.load(open(fichiers[m[0]]))
            retenues = m[2] if len(m) > 2 else range(len(d['variations']))
            manque = []
            for i in retenues:
                v = d['variations'][i]
                if '```choix' in v.get('statement', '') or '```ranger' in v.get('statement', ''):
                    continue
                if any(isinstance(b, dict) and not b.get('expectedErrors') for b in v.get('blanks') or []):
                    manque.append(f'v{i + 1}')
            if manque:
                SANS_ERREUR.setdefault(m[0], set()).update(manque)


bilans()
if __name__ == '__main__':
    if '--sans-erreur' in sys.argv:
        sans_erreur(sys.argv[sys.argv.index('--sans-erreur') + 1:])
        for k, v in sorted(SANS_ERREUR.items()):
            print(k, ', '.join(sorted(v, key=lambda x: int(x[1:]))))
    if '--json' in sys.argv:
        json.dump(dict(series=S, ecartes=ECARTES), sys.stdout, ensure_ascii=False, indent=1)
    if '--resume' in sys.argv:
        tot = 0
        for s in S:
            n = sum(m[1] for m in s['m']) + sum(int(e.split('×')[-1].split(' ')[0]) if '×' in e else 1
                                                for e in s['ecrire'])
            if s['t'] == 'Bilan':
                n = len(s['m']) + len(s['neufs'])
            tot += n
            print(f"{s['p'][:12]:12} | {str(s['g'])[:38]:38} | {s['t']:14} | {n}")
        print('total', tot, 'séries', len(S))

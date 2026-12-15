# Découpage et composition des séries de « Mesurer l'espace : le produit scalaire » (Tle spé, chapitre 8)
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (N1…N23, phase 0 du lot) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni démonstration,
# ni « Pour aller plus loin »), plus une question de chaque neuf évaluable.
# t = 'Préparation' : section « Préparation » (niveauxPreparation ["1_SPE"]).
# Règle propre au chapitre : rien qui demande une équation cartésienne de plan, une représentation paramétrique
# ou une équation de sphère (chapitre 10, « De la figure aux calculs ») ; les variations qui en demandent sont
# écartées par `variations`.
import json
import sys

P1 = "Le produit scalaire dans l'espace"
P2 = "Orthogonalité dans l'espace"
P3 = 'Projeté orthogonal, distances et angles'
PS = "produit scalaire dans l'espace"
S = [
 # --- Partie 1 : Le produit scalaire dans l'espace ------------------------------------------------------------
 dict(p=P1, g='Définition et propriétés', r=PS, t='Cours', m=[('f727b567', 1, [0])], ecrire=[
  "N1 Carte : produit scalaire de deux vecteurs de l'espace (calculé dans un plan qui les contient : mêmes expressions que dans le plan), u⃗·u⃗ = ‖u⃗‖², symétrie, bilinéarité, u⃗ ⊥ v⃗ ⇔ u⃗·v⃗ = 0 — TSPE-342",
  "N2 Vrai ou faux sur les règles de calcul (4 var. : u⃗·v⃗ = v⃗·u⃗ — vrai ; (2u⃗)·(3v⃗) = 6 u⃗·v⃗ — vrai ; u⃗·v⃗ = 0 ⇒ u⃗ = 0⃗ ou v⃗ = 0⃗ — faux ; u⃗·(v⃗ + w⃗) = u⃗·v⃗ + w⃗ — faux) ×2 — TSPE-555"],
  note="4 questions : la carte, « orthogonaux ⇔ produit scalaire nul » (f727b567 v1), deux vrai ou faux. Aucun Cours aujourd'hui sur la définition ni sur les règles de calcul (TSPE-342 sans modèle)."),
 dict(p=P1, g='Définition et propriétés', r=PS, t='Applications',
  m=[('f42d3f90', 3), ('49b2182f', 2), ('f727b567', 1, [1])], ecrire=[],
  note="6 questions : bilinéarité (3 var.), symétrie et (u⃗ + v⃗)·(u⃗ − v⃗) (2 var.), vecteurs orthogonaux par les coordonnées (f727b567 v2). Rien à écrire."),
 dict(p=P1, g='Coordonnées en base orthonormée', r=PS, t='Cours', m=[], ecrire=[
  "N3 Carte : base orthonormée de l'espace (trois vecteurs unitaires deux à deux orthogonaux), repère orthonormé ; u⃗·v⃗ = xx′ + yy′ + zz′, ‖u⃗‖ = √(x² + y² + z²), AB = √((x_B − x_A)² + …), cos de l'angle = u⃗·v⃗ / (‖u⃗‖‖v⃗‖) — TSPE-344",
  "N4 Choix sur les formules (4 var. : expression de u⃗·v⃗ — piège xy′ + yx′… ; norme — piège oubli de la racine, x + y + z ; distance AB — piège somme des coordonnées ; base orthonormée — piège « deux à deux orthogonaux » sans « unitaires ») ×2 — TSPE-345"],
  note="3 questions. Aucun Cours aujourd'hui."),
 dict(p=P1, g='Coordonnées en base orthonormée', r=PS, t='Applications',
  m=[('1277a5b6', 2), ('119b9148', 1), ('62e446cb', 1), ('49fc94d2', 1)], ecrire=[],
  note="5 questions : produit scalaire par les coordonnées (vecteurs, puis AB⃗·AC⃗), norme, distance, base orthonormée ? Rien à écrire."),
 dict(p=P1, g='Normes et polarisation', r=PS, t='Cours', m=[], ecrire=[
  "N5 Carte : ‖u⃗ + v⃗‖² = ‖u⃗‖² + 2u⃗·v⃗ + ‖v⃗‖², ‖u⃗ − v⃗‖², formules de polarisation (u⃗·v⃗ = ½(‖u⃗ + v⃗‖² − ‖u⃗‖² − ‖v⃗‖²), …) — TSPE-347",
  "N6 Vrai ou faux (4 var. : ‖u⃗ + v⃗‖² = ‖u⃗‖² + ‖v⃗‖² — faux, sauf si orthogonaux ; ‖u⃗ + v⃗‖ = ‖u⃗‖ + ‖v⃗‖ — faux ; (u⃗ + v⃗)·(u⃗ − v⃗) = ‖u⃗‖² − ‖v⃗‖² — vrai ; polarisation — vrai) ×2 — TSPE-558"],
  note="3 questions."),
 dict(p=P1, g='Normes et polarisation', r=PS, t='Applications',
  m=[('2af3814b', 3), ('7c8bd127', 1)], ecrire=[],
  note="4 questions : ‖u⃗ + v⃗‖², ‖u⃗ − v⃗‖², ‖u⃗ + v⃗‖, produit scalaire par polarisation. Courte : c'est tout ce que ces deux points demandent."),
 dict(p=P1, g='Calculer un produit scalaire', r=PS, t='Méthodes', m=[], ecrire=[
  "N7 « Quelle expression du produit scalaire ? » (choix simple, 4 var. : coordonnées dans un repère orthonormé → formule analytique ; ‖u⃗‖, ‖v⃗‖, ‖u⃗ + v⃗‖ → polarisation ; vecteurs sur un cube → décomposer avec Chasles sur des arêtes orthogonales ; normes et angle → cosinus) ×3 — TSPE-342"],
  note="3 questions : choisir sans calculer. Aucune Méthode aujourd'hui."),
 dict(p=P1, g=None, r=PS, t='Bilan', m='BILAN', ecrire=[], note=''),
 # --- Partie 2 : Orthogonalité dans l'espace ----------------------------------------------------------------
 dict(p=P2, g='Droites et plans orthogonaux', r='orthogonalité de droites et plans', t='Cours', m=[], ecrire=[
  "N8 Carte : droites orthogonales (vecteurs directeurs orthogonaux ; pas forcément coplanaires), perpendiculaires (orthogonales et sécantes) ; droite orthogonale à un plan ⇔ orthogonale à deux droites sécantes du plan ⇔ orthogonale à toute droite du plan — TSPE-348",
  "N9 Vrai ou faux (4 var. : deux droites orthogonales sont sécantes — faux ; une droite orthogonale à deux droites sécantes d'un plan est orthogonale au plan — vrai ; orthogonale à une seule droite du plan, elle l'est au plan — faux ; une droite orthogonale à un plan est orthogonale à toutes ses droites — vrai) ×2 — TSPE-559"],
  note="3 questions. Aucun Cours aujourd'hui (TSPE-348 sans modèle)."),
 dict(p=P2, g='Droites et plans orthogonaux', r='orthogonalité de droites et plans', t='Méthodes', m=[], ecrire=[
  "N10 « Quelle démarche ? » (choix simple, 4 var. : (AB) ⊥ (CD) → AB⃗·CD⃗ = 0 ; (d) ⊥ P → un vecteur directeur orthogonal à deux vecteurs non colinéaires de P ; (d) orthogonale à une droite de P → montrer (d) ⊥ P ; triangle rectangle en A → AB⃗·AC⃗ = 0) ×3 — TSPE-352"],
  note="3 questions."),
 dict(p=P2, g='Droites et plans orthogonaux', r='orthogonalité de droites et plans', t='Applications',
  m=[('294206b9', 2), ('dcabc409', 1, [0])], ecrire=[
  "N11 Sur le cube (bloc solide) : la droite (…) est-elle orthogonale au plan (…) ? (choix avec la raison, 3 var. : (AE) et (ABC) — oui ; (AG) et (BDE) — oui, AG⃗·BD⃗ = AG⃗·BE⃗ = 0 ; (AF) et (BCG) — non) ×2 — TSPE-563"],
  note="5 questions : paramètre pour l'orthogonalité (vecteurs, droites), deux droites orthogonales ? (dcabc409 v1 ; v2 est en représentation paramétrique, ch. 10), et le neuf : 23644a9c (droite orthogonale à un plan) est en équations, ch. 10."),
 dict(p=P2, g='Vecteur normal à un plan', r='vecteur normal et équation cartésienne', t='Cours',
  m=[('f81bbacb', 1, [0])], ecrire=[
  "N12 Carte : vecteur normal à un plan (directeur d'une droite orthogonale au plan ; orthogonal à deux vecteurs non colinéaires du plan) ; le plan passant par A de vecteur normal n⃗ = ensemble des M tels que AM⃗·n⃗ = 0 ; plans perpendiculaires ⇔ vecteurs normaux orthogonaux ; plan médiateur de [AB] — TSPE-349",
  "N13 Choix (3 var. : n⃗ normal à P ⇔ orthogonal à deux vecteurs non colinéaires de P — pièges : un seul vecteur, deux vecteurs colinéaires ; ensemble des M tels que AM⃗·n⃗ = 0 — plan, piège droite ou sphère ; plans parallèles ⇔ vecteurs normaux colinéaires) ×2 — TSPE-560"],
  note="4 questions : la carte, deux choix, « plans perpendiculaires ⇔ vecteurs normaux orthogonaux » (f81bbacb v1)."),
 dict(p=P2, g='Vecteur normal à un plan', r='vecteur normal et équation cartésienne', t='Applications',
  m=[('f81bbacb', 1, [1]), ('8767110f', 1, [0])], ecrire=[
  "N14 n⃗ est-il normal au plan (ABC) ? (coordonnées : cases n⃗·AB⃗ et n⃗·AC⃗, puis choix oui / non, 2 var. : oui ; non, un seul produit nul) ×2 — TSPE-349",
  "N15 M appartient-il au plan passant par A de vecteur normal n⃗ ? (case AM⃗·n⃗, puis choix ; 2 var. : M donné ; trouver la coordonnée manquante de M) ×2 — TSPE-560"],
  note="6 questions : les deux neufs, plans perpendiculaires par les vecteurs normaux (f81bbacb v2), M sur le plan médiateur de [AB] par les distances (8767110f v1 ; v2 et v3 demandent une équation, ch. 10). 536db399 et c22cea08 (plans perpendiculaires, droite orthogonale) sont en équations : ch. 10."),
 dict(p=P2, g=None, r="Orthogonalité et distances dans l'espace", t='Bilan', m='BILAN', ecrire=[], note=''),
 # --- Partie 3 : Projeté orthogonal, distances et angles ----------------------------------------------------
 dict(p=P3, g='Projeté orthogonal et distances', r='projeté orthogonal', t='Cours', m=[], ecrire=[
  "N16 Carte : projeté orthogonal H de M sur une droite d (H ∈ d et MH⃗ orthogonal à d), sur un plan P (H ∈ P et MH⃗ normal à P) ; H est le point le plus proche de M ; distance de M à d, à P = MH — TSPE-350",
  "N17 Choix (3 var. : caractériser le projeté sur une droite — piège MH⃗ colinéaire au vecteur directeur ; sur un plan — piège « MH⃗ orthogonal à un vecteur du plan » ; la distance de M à P — piège MA pour un A quelconque de P) ×2 — TSPE-561"],
  note="3 questions. Aucun Cours aujourd'hui (TSPE-350 et 561 sans modèle)."),
 dict(p=P3, g='Projeté orthogonal et distances', r='projeté orthogonal', t='Méthodes', m=[], ecrire=[
  "N18 Ranger les étapes (2 var. : distance de M à la droite passant par A de vecteur directeur u⃗ : H = A + t u⃗, MH⃗·u⃗ = 0, t, H, MH ; distance de M au plan passant par A de vecteur normal n⃗ : H = M + t n⃗, AH⃗·n⃗ = 0, t, H, MH) ×2 — TSPE-356"],
  note="2 questions : la démarche du projeté, sans les calculs."),
 dict(p=P3, g='Projeté orthogonal et distances', r='projeté orthogonal', t='Applications',
  m=[('4f056eb3', 1, [0])], ecrire=[
  "N19 Distance de M au plan passant par A de vecteur normal n⃗, sans équation (cases t, puis distance ; 2 var.) ×2 — TSPE-562",
  "N20 Sur le cube : projeté orthogonal d'un sommet sur une face, sur un plan diagonal (choix sur la figure, 3 var.) ×2 — TSPE-561"],
  note="5 questions : distance d'un point à une droite (4f056eb3 v1 ; v2 est en représentation paramétrique), les deux neufs. 31b49cdf (distance à un plan) est en équation de plan, eae25eba et 95f04c3e (coordonnées du projeté, TSPE-369, 370) sont du ch. 10."),
 dict(p=P3, g='Projeté orthogonal et distances', r='projeté orthogonal', t='Démonstrations',
  m=[('274804ba', 4)], ecrire=[],
  note="4 questions : la seule démonstration du BO du chapitre (TSPE-359, le projeté est le point du plan le plus proche), en quatre étapes. Hors bilan."),
 dict(p=P3, g='Angles et longueurs', r='angles', t='Méthodes', m=[], ecrire=[
  "N21 « Quelle démarche ? » (choix simple, 4 var. : mesure d'un angle → cos = u⃗·v⃗ / (‖u⃗‖‖v⃗‖) ; longueur d'une diagonale → AG² = AG⃗·AG⃗ en décomposant ; distance d'un point à un plan → projeté orthogonal ; aire d'un triangle → montrer qu'il est rectangle par un produit scalaire nul) ×3 — TSPE-354"],
  note="3 questions."),
 dict(p=P3, g='Angles et longueurs', r='angles', t='Applications',
  m=[('ca36b9c4', 2), ('2edf8213', 2)], ecrire=[],
  note="4 questions : angle par le produit scalaire (2 var.), longueur (diagonale du pavé, AB connaissant OA, OB, OA⃗·OB⃗). Rien à écrire."),
 dict(p=P3, g='Grandeurs et configurations', r="Orthogonalité et distances dans l'espace", t='Problèmes',
  m=[('aaa16821', 2, [0, 1])], ecrire=[
  "N22 Cube d'arête a, repère (A ; AB⃗/a, AD⃗/a, AE⃗/a) : coordonnées de AG⃗, BD⃗, BE⃗ (cases), produits scalaires (cases), conclusion (AG) ⊥ (BDE) (choix) ×1 — TSPE-563",
  "N23 Même cube : volume du tétraèdre ABDE (a³/6), aire du triangle équilatéral BDE, distance de A au plan (BDE) (cases) ×1 — TSPE-625"],
  note="4 questions : triangle rectangle et aire, volume d'un tétraèdre (aaa16821 v1, v2 ; v3 demande une équation de plan), deux problèmes sur le cube."),
 dict(p=P3, g=None, r="Orthogonalité et distances dans l'espace", t='Bilan', m='BILAN', ecrire=[], note=''),
 dict(p=P3, g='Pour aller plus loin', r="Orthogonalité et distances dans l'espace", t='Problèmes',
  m=[('b6392aeb', 4), ('31d52b00', 4), ('d6eebe08', 1, [2])], ecrire=[],
  note="9 questions, hors bilan : fonction scalaire de Leibniz (TSPE-362), sphère circonscrite à un tétraèdre (TSPE-361), plan tangent à une sphère (TSPE-564, v3 seule, sans équation). 34b03dee (intersection d'une sphère et d'un plan, TSPE-360) part d'une équation de sphère (ch. 10) : écarté."),
 # --- Préparation (1re spé) -------------------------------------------------------------------------------------
 dict(p='Préparation', g='Le produit scalaire dans le plan', r=None, t='Préparation',
  m=[('7bf472bc', 1), ('ba8ae428', 2), ('fe407c88', 2), ('d520539a', 2), ('74363137', 2)], ecrire=[],
  note="9 questions de 1re spé : projection, normes et angle, coordonnées, bilinéarité, norme d'une somme : les expressions que le chapitre reprend dans l'espace."),
 dict(p='Préparation', g='Orthogonalité et projeté dans le plan', r=None, t='Préparation',
  m=[('52a3ad9b', 2), ('f2cc01fc', 2), ('e0f35980', 2), ('ecb6c280', 2), ('f7c15433', 1)], ecrire=[],
  note="9 questions de 1re spé : caractériser l'orthogonalité, orthogonaux ou non, caractériser le projeté orthogonal, vecteur normal ou directeur d'une droite, un angle par Al-Kashi."),
]

ECARTES = {
 '23644a9c': "droite orthogonale à un plan (TSPE-563) : plan en équation, droite en représentation paramétrique (ch. 10)",
 '31b49cdf': "distance d'un point à un plan (TSPE-562) : plan en équation (ch. 10)",
 '536db399': "plans perpendiculaires ? (TSPE-353) : plans en équations (ch. 10)",
 'c22cea08': "direction d'une droite orthogonale à un plan (TSPE-559) : plan en équation (ch. 10)",
 '34b03dee': "intersection d'une sphère et d'un plan (TSPE-360, approfondissement) : équation de sphère (ch. 10)",
 'eae25eba': "coordonnées du projeté sur une droite (TSPE-370) : ch. 10",
 '95f04c3e': "coordonnées du projeté sur un plan (TSPE-369) : ch. 10",
 '646b4cd3': "équation d'une sphère (TSPE-376) : ch. 10",
 '15f1bdd0': "sphère et droite (TSPE-377) : ch. 10",
 'bf13ac32': "point d'une sphère d'équation donnée (TSPE-376) : ch. 10",
 '0dacdcc5': "démonstration de l'équation cartésienne (TSPE-373) : ch. 10",
 'd192da3e': "équation cartésienne d'un plan (TSPE-367) : ch. 10",
 '35697e01': "point d'un plan d'équation donnée (TSPE-364) : ch. 10",
 '86efd357': "reconnaître un plan par son équation (TSPE-368) : ch. 10",
 '2b240d8c': "vecteur directeur ou normal lu sur des équations (TSPE-375) : ch. 10",
 '91c7b083': "vecteur normal lu sur une équation (TSPE-565) : ch. 10",
}

# Modèles publiés repris sans erreur prévue sur une case d'écriture (variations retenues) : complétés au lot.
SANS_ERREUR = {
 'f42d3f90': 'v1 à v3', '49b2182f': 'v1, v2', '1277a5b6': 'v1, v2', '119b9148': 'v1', '62e446cb': 'v1',
 '2af3814b': 'v1 à v3', '7c8bd127': 'v1', '294206b9': 'v1, v2', '4f056eb3': 'v1', '274804ba': 'v1',
 'ca36b9c4': 'v1, v2', '2edf8213': 'v1, v2', 'aaa16821': 'v1, v2', 'b6392aeb': 'v2, v3', '31d52b00': 'v1, v2, v4',
 # Préparation (1re spé)
 'ba8ae428': 'v1 à v4', 'fe407c88': 'v1 à v4', 'd520539a': 'v1 à v3', '74363137': 'v1 à v3', 'f7c15433': 'v1 à v4',
}

CARTES = set()  # aucune carte publiée retenue : les six cartes sont des neufs (N1, N3, N5, N8, N12, N16)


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


bilans()
if __name__ == '__main__' and '--json' in sys.argv:
    json.dump(dict(series=S, ecartes=ECARTES, sans_erreur=SANS_ERREUR), sys.stdout, ensure_ascii=False, indent=1)

# Découpage et composition des séries de « Trouver un sommet : les fonctions du second degré » (1re générale)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation ; dans les notes, les variations sont numérotées depuis 1, comme dans l'appli.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-15) : 11 points reliés au modèle de chapitre 3c92b11e.
#   Fonctions (b138aafc) › Second degré (d5dc9b32) › parabole (0bd9281a) : 022, 024, 025, 052, 053, 054 ;
#   › racines (b428ad5b) : 023, 026 ; › signe (c0113c26) : 027, 055 ;
#   Fonctions › Généralités sur les fonctions (acb6a17e) › signe (72117e2f) : 062 (automatisme).
# BO 1re générale, « Modélisation quadratique » : ni démonstration ni algorithme ; formes ax², ax² + c,
# a(x − x1)(x − x2) ; ax² + bx + c « aucune formule n'est attendue », axe par f(x) = c ; pas de discriminant ;
# pas de forme canonique. Chapitre voisin déjà fait : 1_SPE-second-degre.json (1re spé), dont on reprend ce qui
# ne demande ni discriminant, ni forme canonique, ni -b/2a.
import json
import sys

P1, P2 = 'La parabole', 'Racines et signe'
NIVEAU = '1ère G'
S = [
 # ── Partie 1 : La parabole ────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Allure de la parabole', r='parabole', t='Cours',
  m=[('a0592dec', 2, [0, 1]), ('f8ccc8b6', 2, [0, 6, 9])], ecrire=[
  "C1 · « Carte : parabole, axe, sommet, orientation (sans formule) » (carte : la courbe de x ↦ ax² + bx + c est "
  "une parabole ; tournée vers le haut si a > 0, vers le bas si a < 0 ; un axe de symétrie vertical, qui passe par "
  "le sommet ; l'ordonnée du sommet est le minimum ou le maximum ; ax² et ax² + c : sommet sur l'axe des ordonnées ; "
  "a(x − x1)(x − x2) : coupe l'axe des abscisses en x1 et x2) ×1 — 1GEN-022",
  "C2 · « Cours : expression et parabole, vrai ou faux » (vrai/faux, 4 var. : la courbe de x ↦ ax² passe par "
  "l'origine (V) ; la courbe de x ↦ ax² + c a pour sommet (0 ; c) (V) ; la courbe de x ↦ a(x − x1)(x − x2) coupe "
  "l'axe des abscisses en −x1 et −x2 (F) ; la courbe de x ↦ −3x² + 5 est tournée vers le haut (F)) ×3 — 1GEN-024"],
  note="a0592dec v1, v2 (1re spé) : orientation selon a, minimum ou maximum (v3, forme canonique, écartée) ; "
       "f8ccc8b6 v1, v7, v10 (1re spé) : une parabole, pas une droite ; un axe de symétrie ; a < 0 → maximum. "
       "7 questions + 1 carte."),
 dict(p=P1, g='Allure de la parabole', r='parabole', t='Applications',
  m=[('129067e4', 3), ('7efa9e79', 3), ('1acb6d47', 2, [0, 1, 3, 4]), ('39154ac5', 1, [0, 1])], ecrire=[],
  note="Vers le haut ou vers le bas, pour les quatre formes (1re G) ; associer une courbe à ax², ax² + c, "
       "a(x − x1)(x − x2) (1re G, 1GEN-024) ; minimum ou maximum (1re spé, sans la v3, forme canonique) ; "
       "extremum lu sur une parabole (2de, v1, v2). 9 questions."),
 dict(p=P1, g='Axe de symétrie et sommet', r='parabole', t='Cours',
  m=[], ecrire=[
  "C3 · « Cours : axe de symétrie et sommet, vrai ou faux » (vrai/faux, 4 var. : l'axe de la parabole de "
  "a(x − x1)(x − x2) passe par le milieu des racines (V) ; deux points de la parabole de même ordonnée sont "
  "symétriques par rapport à l'axe (V) ; le sommet est sur l'axe des abscisses (F) ; l'abscisse du sommet donne "
  "l'extremum de f (F : c'est son ordonnée)) ×3 — 1GEN-052"],
  note="Les Cours de 1re spé (e1fece38, c6480426) passent par la forme canonique ou par −b/2a : hors BO de 1re G "
       "(« aucune formule n'est attendue »). 3 questions."),
 dict(p=P1, g='Axe de symétrie et sommet', r='parabole', t='Méthodes',
  m=[], ecrire=[
  "M1 · « Méthode : comment trouver l'axe de symétrie ? » (choix simple, 4 var. : f(x) = a(x − x1)(x − x2) → le "
  "milieu des racines ; f(x) = ax² + c → l'axe des ordonnées ; f(x) = ax² + bx + c → résoudre f(x) = c, puis le "
  "milieu des deux solutions ; une courbe tracée → l'abscisse du sommet ; pièges : −b/2a « hors programme » n'est "
  "pas proposé, mais « le milieu de x1 et de 0 », « résoudre f(x) = 0 » pour ax² + bx + c) ×2 — 1GEN-052",
  "M2 · « Méthode : axe et sommet de ax² + bx + c en résolvant f(x) = c, étapes » (étapes à ranger, 2 var. : écrire "
  "f(x) = c ; factoriser x(ax + b) = 0 ; les solutions 0 et −b/a (nombres tirés) ; l'axe passe par leur milieu ; "
  "l'ordonnée du sommet est l'image de ce milieu) ×2 — 1GEN-025"],
  note="La démarche de f95f05a0, sans le calcul ; la capacité « axe de symétrie en résolvant f(x) = c » du BO. "
       "4 questions."),
 dict(p=P1, g='Axe de symétrie et sommet', r='parabole', t='Applications',
  m=[('f81b8735', 3), ('493adeb4', 2), ('f95f05a0', 2), ('56b1803f', 2, [2, 3])], ecrire=[],
  note="Axe par le milieu des racines et pour ax² + c (1re G) ; sommet par la symétrie (1re G) ; axe et sommet "
       "de ax² + bx + c en résolvant f(x) = c (1re G, 1GEN-025) ; sommet de a(x − x1)(x − x2) et sommet lu sur une "
       "courbe (1re spé, v3, v4 ; v1, v2 demandent la forme canonique ou −b/2a). 9 questions."),
 dict(p=P1, g='Tableau de variation', r='parabole', t='Applications',
  m=[('e539088a', 2), ('0113c53d', 2), ('8a7e39b7', 1, [1]), ('f900ea05', 1, [0, 1])], ecrire=[],
  note="Compléter le tableau de a(x − x1)(x − x2) et de ax² + c (1re G, 1GEN-054) ; variations et extremum de "
       "ax² + bx + c, sommet entier (1re spé, faisable par f(x) = c) ; décroissante puis croissante selon a (1re spé, "
       "v2) ; extremum sur un intervalle (1re spé, v1, v2). 6 questions. Pas de Cours à part : la carte C1 et "
       "a0592dec disent le sens de variation."),
 dict(p=P1, g='Modéliser par une parabole', r='parabole', t='Problèmes',
  m=[('fc2ea534', 2)], ecrire=[
  "P1 · « Problème : atteindre un maximum » (saisie, 3 var., contextes du BO : chiffre d'affaires R(p) = p(a − bp) "
  "selon le prix unitaire ; hauteur d'un projectile h(t) = −5t(t − T) ; population N(t) = −k(t − t1)(t − t2) sur "
  "un intervalle de temps restreint ; case 1 : la valeur qui donne le maximum (le milieu des racines), case 2 : le "
  "maximum) ×3 — 1GEN-053",
  "P2 · « Problème : la parabole d'une arche » (saisie, 2 var., contexte du BO : arche d'un viaduc "
  "h(x) = a(x − x1)(x − x2), sa largeur au sol et sa hauteur ; filin d'un pont suspendu y = ax² + c, sa hauteur au "
  "milieu et en un point donné) ×2 — 1GEN-024"],
  note="fc2ea534 (1re spé) : aire d'un enclos A(x) = x(L − 2x), forme factorisée, le sommet au milieu des racines. "
       "5ca0aac5 (balle lancée) écarté : l'instant où elle touche le sol demande de factoriser ax² + bx + c. "
       "7 questions."),
 dict(p=P1, g=None, r='parabole', t='Bilan',
  m=[('a0592dec', 1, [0, 1]), ('f8ccc8b6', 1, [0, 6, 9]), ('129067e4', 1), ('7efa9e79', 1),
     ('1acb6d47', 1, [0, 1, 3, 4]), ('39154ac5', 1, [0, 1]), ('f81b8735', 1), ('493adeb4', 1), ('f95f05a0', 1),
     ('56b1803f', 1, [2, 3]), ('e539088a', 1), ('0113c53d', 1), ('f900ea05', 1, [0, 1]), ('fc2ea534', 1)],
  ecrire=[],
  note="Une question par modèle, plus une par modèle neuf (C2, C3, M1, M2, P1, P2), sans carte. Notion : "
       "« parabole » (tous les groupes de la partie y sont rangés). Aucun programme, aucune démonstration."),
 # ── Partie 2 : Racines et signe ──────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Racines', r='racines', t='Cours',
  m=[('52633514', 2, [0, 2]), ('f8ccc8b6', 2, [1, 2, 3, 4, 7]), ('aab8e41c', 1, [2])], ecrire=[
  "C4 · « Carte : racines et forme factorisée » (carte : r est racine de f si f(r) = 0 ; les racines de "
  "a(x − x1)(x − x2) sont x1 et x2 (produit nul) ; elles sont les abscisses des points où la parabole coupe l'axe "
  "des abscisses ; un polynôme de degré 2 a au plus deux racines ; sans discriminant) ×1 — 1GEN-023"],
  note="52633514 v1, v3 (1re spé) : définition d'une racine, racines de a(x − x1)(x − x2) (v2, « si f a deux "
       "racines, alors f(x) = a(x − x1)(x − x2) », écartée : théorème de 1re spé) ; f8ccc8b6 v2 à v5, v8 (1re spé) ; "
       "aab8e41c v3 (1re G) : tous les polynômes qui s'annulent en r et s, une notation (Cours). 5 questions + 1 carte."),
 dict(p=P2, g='Racines', r='racines', t='Applications',
  m=[('18e26873', 2), ('1b1a6d7b', 2), ('a0089728', 1), ('aab8e41c', 2, [0, 1, 3]), ('9adefa88', 1, [0])],
  ecrire=[],
  note="Racines lues sur une forme factorisée ou sur une parabole (1re G, 1GEN-026) ; un nombre est-il racine "
       "(1re spé, 1re techno) ; polynôme qui s'annule en deux réels, coefficient a par un point (1re G, 1GEN-023) ; "
       "forme factorisée connaissant les racines (1re techno, v1 ; v2, v3 demandent une racine évidente). "
       "8 questions. Pas de Méthodes : aucune démarche à choisir (produit nul)."),
 dict(p=P2, g='Signe', r='signe', t='Cours',
  m=[('82e40d16', 1, [0])], ecrire=[
  "C5 · « Carte : signe de a(x − x1)(x − x2) » (carte : du signe de a à l'extérieur des racines, du signe contraire "
  "entre elles ; nul en x1 et x2 ; le tableau de signes et la parabole, côte à côte) ×1 — 1GEN-055",
  "C6 · « Cours : signe d'un polynôme factorisé, vrai ou faux » (vrai/faux, 4 var. : a(x − x1)(x − x2) s'annule "
  "en x1 et x2 (V) ; il est du signe de a entre les racines (F) ; −2(x − 1)(x − 3) est négatif pour x > 3 (V) ; "
  "si a > 0, a(x − x1)(x − x2) est positif pour tout x (F)) ×2 — 1GEN-055"],
  note="82e40d16 v1 (1re G) : la règle du signe, en choix. Les Cours de 1re spé (38085177, 4925f0a6) parlent du "
       "discriminant. 3 questions + 1 carte."),
 dict(p=P2, g='Signe', r='signe', t='Méthodes',
  m=[('389d8354', 2)], ecrire=[
  "M3 · « Méthode : étudier le signe de a(x − x1)(x − x2), étapes » (étapes à ranger, 2 var. : lire les racines "
  "x1 et x2 ; les ranger dans l'ordre ; lire le signe de a ; signe de a à l'extérieur, contraire entre ; conclure "
  "(tableau de signes, ou ensemble des solutions d'une inéquation)) ×2 — 1GEN-027"],
  note="389d8354 (1re spé) : solutions entre les racines ou à l'extérieur, selon a, sans discriminant ; "
       "4392675d (étapes de 1re spé) écarté : il calcule Δ ou une racine évidente. 4 questions."),
 dict(p=P2, g='Signe', r='signe', t='Applications',
  m=[('82e40d16', 2, [1, 2]), ('afe51ac4', 4), ('568c7bee', 2)], ecrire=[],
  note="Compléter le tableau de signes (1re G) ; signe sur un intervalle, inéquation P(x) ≤ 0 (1re G, 1re spé, "
       "1GEN-055, 027) ; signe de ax² + bx + c dont on donne les racines (1re spé). 8 questions."),
 dict(p=P2, g='Signe lu sur une courbe', r='signe (Généralités sur les fonctions)', t='Applications',
  m=[('33dffa7a', 2), ('5397c20f', 2)], ecrire=[],
  note="L'automatisme 1GEN-062 (1re G) : signe et tableau de signes lus sur une courbe. Série à part : rangée "
       "sous « Généralités sur les fonctions › signe », pas sous le second degré ; ses courbes ne sont pas toutes "
       "des paraboles. 4 questions."),
 dict(p=P2, g='Signe en situation', r='signe', t='Problèmes',
  m=[], ecrire=[
  "P3 · « Problème : quand la grandeur est-elle positive ? » (saisie, 3 var., contextes du BO : bénéfice "
  "B(x) = −k(x − x1)(x − x2) selon la quantité ; hauteur d'un projectile au-dessus d'un mur ; modèle simple de "
  "fiscalité (solde positif) ; case : l'intervalle où la grandeur est positive, dans le domaine du contexte) ×3 — "
  "1GEN-027"],
  note="32a83509 (1re spé, « quand le bénéfice est-il positif ? ») écarté : il donne ax² + bx + c, à factoriser. "
       "3 questions."),
 dict(p=P2, g=None, r='Fonctions', t='Bilan',
  m=[('52633514', 1, [0, 2]), ('f8ccc8b6', 1, [1, 2, 3, 4, 7]), ('aab8e41c', 1), ('18e26873', 1),
     ('1b1a6d7b', 1), ('a0089728', 1), ('9adefa88', 1, [0]), ('82e40d16', 1), ('389d8354', 1), ('afe51ac4', 1),
     ('568c7bee', 1), ('33dffa7a', 1), ('5397c20f', 1)], ecrire=[],
  note="Une question par modèle, plus une par modèle neuf (C6, M3, P3), sans carte. Notion : « Fonctions » (nœud "
       "commun de « Second degré » et de « Généralités sur les fonctions », lu en base)."),
]

PREPARATION = [
 dict(titre=f'{NIVEAU} · Préparation · Fonction carré',
  m=[('88e0b0b9', 1), ('f4fd3a1a', 2, [0, 2, 4]), ('602bd8d7', 1, [0]), ('a1cd5403', 2, [0, 1, 3]),
     ('71c7933f', 1, [1, 2])],
  note="La première parabole : carte, vrai/faux, courbe, variations, signe de −kx² et de (x − a)² (2de)."),
 dict(titre=f'{NIVEAU} · Préparation · Produit nul et signe d\'un produit',
  m=[('3cf9da89', 1, [0, 3]), ('bb3b8e76', 2, [0, 1, 2]), ('f0163416', 1, [2]), ('6bb5ff09', 2)],
  note="Équation produit nul (racines) et signe d'un produit de deux facteurs (signe) : ce que la partie 2 "
       "réinvestit (2de). niveauxPreparation : 2."),
]

ECARTES = {
 'discriminant (1f18a1b9, 043bcf7b, b09c430a, …), 38085177, 4925f0a6, 80489c90': "hors programme de 1re G",
 'forme canonique (a9aece33, 87140df3, d5d54cf5, 8b6ea8d6, 4bbc0109, b280b04b, 9e5c79e3, f199b3c7, e1fece38, '
 'c6480426, 44b58fce, 6ea9ece7)': "hors BO de 1re G",
 '9f00da01, 56b1803f v1, v2, f8ccc8b6 v12': "−b/2a : « aucune formule n'est attendue »",
 'somme et produit des racines (3a30c7e2, 0dee4515, 88a4432e, f6219e5a, a408fd96, 6ace8b95, 8cd7d55d)':
  "1re spé",
 'racine évidente (2dd2b712, 34833ca9, 9adefa88 v2, v3), db7bb314, 604f83b7': "factoriser ax² + bx + c : 1re spé",
 '5ca0aac5, 32a83509, 345fb23d, 9e1d084e': "demandent de factoriser ou de résoudre ax² + bx + c = 0",
 '8a7e39b7 v1, v3': "v1 : choisir la courbe de ax² + bx + c demande le sommet ; v3 doublon de 129067e4",
 '52633514 v2': "« deux racines ⇒ forme factorisée » : théorème de 1re spé",
}

NEUFS = {'C1': 1, 'C2': 3, 'C3': 3, 'M1': 2, 'M2': 2, 'P1': 3, 'P2': 2,
         'C4': 1, 'C5': 1, 'C6': 2, 'M3': 2, 'P3': 3}
CARTES = {'88e0b0b9', 'C1', 'C4', 'C5'}


def neufs_de(s):
    return [e.split(' ·')[0] for e in s['ecrire']]


def total_serie(s):
    existants = sum(q for i, q, *_ in s['m'] if i not in CARTES)
    if s['t'] == 'Bilan':
        neufs = [n for x in S if x['p'] == s['p'] for n in neufs_de(x) if n not in CARTES]
        return existants + len(neufs)
    return existants + sum(NEUFS[n] for n in neufs_de(s) if n not in CARTES)


def titre(s):
    if s['t'] == 'Bilan':
        return f"{NIVEAU} · {s['p']} · Bilan"
    return f"{NIVEAU} · {s['g']} · {s['t']}"


def pour_la_page():
    series = [dict(s, n=total_serie(s)) for s in S]
    for p in PREPARATION:
        series.append(dict(p='Préparation', g=p['titre'].split(' · ')[-1], r=None, t='Préparation', m=p['m'],
                           ecrire=[], note=p['note'],
                           n=sum(q for i, q, *_ in p['m'] if i not in CARTES)))
    return series


if __name__ == '__main__':
    if len(sys.argv) > 1:
        json.dump({'series': pour_la_page(), 'ecartes': ECARTES}, open(sys.argv[1], 'w'),
                  ensure_ascii=False, indent=1)
    tot = 0
    for s in S:
        k = total_serie(s)
        tot += k
        cartes = sum(q for i, q, *_ in s['m'] if i in CARTES) + sum(1 for n in neufs_de(s) if n in CARTES)
        print(f"{titre(s):62} {k:3}" + (f" (+{cartes} carte)" if cartes else ''))
    prep = sum(q for p in PREPARATION for i, q, *_ in p['m'] if i not in CARTES)
    print('Préparation', prep, '(+1 carte) — total', tot + prep, '— séries', len(S) + len(PREPARATION),
          '— à écrire', sum(len(s['ecrire']) for s in S))

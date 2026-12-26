# Découpage et composition des séries de « Mesurer une aire, mesurer une variation : le calcul intégral » (Tle spé).
# Point de départ : la composition de Tle comp. (series-tcomp-integration-composition.py), à laquelle la Tle spé
# ajoute la linéarité, la positivité, l'existence des primitives, cos et sin, l'intégration par parties, les suites
# d'intégrales, les méthodes des milieux et de Brouncker, la programmation de Monte-Carlo et deux approfondissements.
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (N1…N4, décrits dans ECRIRE, une question chacun sauf mention « ×n ») ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni programme, ni
# démonstration, ni « Pour aller plus loin »).
P1 = 'Intégrale et aire'
P2 = 'Intégrale et primitives'
P3 = 'Calcul intégral'
P4 = 'Valeur moyenne'
S = [
 # --- Partie 1 : Intégrale et aire ---
 dict(p=P1, g="L'intégrale, une aire", r='aire algébrique', t='Cours',
  m=[('54b8bd27', 1), ('2378be0c', 4)], ecrire=[],
  note="5 questions (TSPE-475, 479) : la carte, puis en choix : ∫ d'une fonction positive = aire en u.a. ; u.a. d'un repère de 2 cm sur 1 cm ; f négative → intégrale négative ; variable muette. Modèles de Tle comp."),
 dict(p=P1, g="L'intégrale, une aire", r='aire algébrique', t='Applications',
  m=[('6ed907d7', 4), ('a32e6d38', 3)], ecrire=[],
  note="7 questions (TSPE-475, 479) : aire d'un rectangle, d'un triangle, d'un trapèze, d'une figure composée ; aire algébrique d'une fonction qui change de signe."),
 dict(p=P1, g='Estimer et encadrer une intégrale', r='Intégration', t='Méthodes',
  m=[('caa5cd6f', 4)], ecrire=[],
  note="4 questions, sans calcul : primitive connue → F(b) − F(a) ; e^(−x²) → rectangles ; courbe seule → carreaux ; f croissante → encadrer. Modèle de Tle comp."),
 dict(p=P1, g='Estimer et encadrer une intégrale', r='Intégration', t='Applications',
  m=[('affbbde3', 2), ('dd0ee69a', 2)], ecrire=[],
  note="4 questions (TSPE-485, 608) : compter les carreaux, encadrer par m(b − a) et M(b − a). Rangement : la racine (un modèle sous « aire algébrique », l'autre sous « positivité et inégalités »)."),
 dict(p=P1, g='Méthode des rectangles', r='méthode des rectangles', t='Cours',
  m=[('272e09a9', 1)], ecrire=[],
  note="1 question : la carte de Tle comp. (h, sommes à gauche et à droite, encadrement, trapèzes)."),
 dict(p=P1, g='Méthode des rectangles', r='méthode des rectangles', t='Applications',
  m=[('822d0318', 3)], ecrire=[],
  note="3 questions (TSPE-498) : la somme des rectangles à la main pour n petit. Sans programme : elle peut aller au bilan."),
 dict(p=P1, g='Méthode des rectangles', r='méthode des rectangles', t='Algorithmes',
  m=[('894e6a02', 3), ('4625cdec', 3), ('6d82f15f', 3)], ecrire=[],
  note="9 questions, exemples d'algorithme du BO (TSPE-498, 611) : écrire les rectangles ; faire tourner, compléter, puis écrire les trapèzes. Lire puis écrire : une progression, comme en Tle comp."),
 dict(p=P1, g='Méthode des milieux', r='méthode des rectangles', t='Algorithmes',
  m=[('c9cd3e4e', 3), ('49aaf323', 3)], ecrire=[],
  note="6 questions (TSPE-610) : faire tourner, compléter, limite ; puis l'écrire (×3 : générale, approcher π, seuil pour ln 2)."),
 dict(p=P1, g='Méthode de Monte-Carlo', r='aire algébrique', t='Algorithmes',
  m=[('4cf87b77', 3), ('dc5ae580', 3)], ecrire=[],
  note="6 questions (TSPE-499) : valeur renvoyée, condition y <= f(x), limite ; puis l'écrire (×3)."),
 dict(p=P1, g='Algorithme de Brouncker', r='méthode des rectangles', t='Algorithmes',
  m=[('baf6dc34', 3), ('4f95bcc7', 3)], ecrire=[],
  note="6 questions (TSPE-500) : la somme de Brouncker, faire tourner, compléter, limite ln 2 ; puis l'écrire (somme, seuil)."),
 dict(p=P1, g='Pour aller plus loin', r='méthode des rectangles', t='Problèmes',
  m=[('22f0fe4b', 4)], ecrire=[],
  note="4 questions, approfondissement du BO (TSPE-496), hors bilan : aire sous x² approchée par deux suites adjacentes (sommes à gauche et à droite, écart, limite)."),
 dict(p=P1, g=None, r='Intégration', t='Bilan',
  m=[('2378be0c', 1), ('6ed907d7', 1), ('a32e6d38', 1), ('caa5cd6f', 1), ('affbbde3', 1), ('dd0ee69a', 1), ('822d0318', 1)],
  ecrire=[],
  note="7 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte, ni programme (894e6a02, 4625cdec, 6d82f15f, c9cd3e4e, 49aaf323, 4cf87b77, dc5ae580, baf6dc34, 4f95bcc7), ni « Pour aller plus loin » (22f0fe4b)."),
 # --- Partie 2 : Intégrale et primitives ---
 dict(p=P2, g='Fonction intégrale', r="dérivée d'une fonction intégrale", t='Cours',
  m=[('6153f201', 1), ('a497be81', 3), ('31defbfe', 2)], ecrire=[],
  note="6 questions (TSPE-476, 478) : la carte et les choix de Tle comp. (F′ = f, F(a) = 0, f positive → F croissante), puis l'existence de primitives d'une fonction continue (31defbfe, déjà au ch. 12 ; sa maîtrise compte dans les deux)."),
 dict(p=P2, g='Fonction intégrale', r="dérivée d'une fonction intégrale", t='Applications',
  m=[('95ee8348', 2), ('5e702745', 2)], ecrire=[],
  note="4 questions (TSPE-476) : F′(x) sans calculer l'intégrale, F′(2) ; sens de variation de F, F(a). Courte : rien d'autre à vérifier."),
 dict(p=P2, g='Fonction intégrale', r="dérivée d'une fonction intégrale", t='Démonstrations',
  m=[('0b85dc50', 4)], ecrire=[],
  note="4 questions (TSPE-494, démonstration du BO) : encadrement par croissance, limite du taux, F(a) = 0, l'ordre à ranger."),
 dict(p=P2, g='Calculer avec une primitive', r='par une primitive', t='Cours',
  m=[('cbf68747', 2, [0, 4]), ('a5965651', 1)], ecrire=[],
  note="3 questions (TSPE-477) : la carte de Tle comp., la formule F(b) − F(a), une autre primitive donne le même résultat."),
 dict(p=P2, g='Calculer avec une primitive', r='par une primitive', t='Applications',
  m=[('cbf68747', 3, [1, 2, 3]), ('b52c53d8', 7), ('1093da29', 3)], ecrire=[],
  note="13 questions (TSPE-477, 487) : 3 de plus qu'une dizaine, chacune une forme de primitive que la série ne vérifie pas autrement : F donnée (×3), puis affine, e^(ax), a/x, u′/u, 2uu′, polynôme, c/(cx + p) (×7), puis cos, sin et cos(wx) (×3, propres à la Tle spé). Voir la question 3."),
 dict(p=P2, g="Propriétés de l'intégrale", r="Calcul d'intégrales", t='Cours',
  m=[('34e6278f', 1), ('74da1cd6', 4)], ecrire=['N1'],
  note="6 questions (TSPE-480, 481, 482) : les cartes de Chasles (Tle comp.) et de N1 (linéarité, positivité), puis les choix de 74da1cd6 : f ⩾ 0 → ∫ ⩾ 0 ; f ⩽ g → ∫ f ⩽ ∫ g ; bornes inversées ; la réciproque est fausse. Un « À savoir » en choix : Cours."),
 dict(p=P2, g="Propriétés de l'intégrale", r="Calcul d'intégrales", t='Applications',
  m=[('e68152f7', 3), ('3b396d9c', 3), ('fafe2d94', 3)], ecrire=[],
  note="9 questions (TSPE-480, 482, 489) : linéarité (∫(kf + mg), retrouver ∫ g, ∫(kf + c)) ; Chasles (ajouter, retrancher, inverser les bornes) ; majorer ou minorer une intégrale par une autre fonction."),
 dict(p=P2, g='Pour aller plus loin', r='positivité et inégalités', t='Problèmes',
  m=[('a4fab858', 5)], ecrire=[],
  note="5 questions, approfondissement du BO (TSPE-497), hors bilan : encadrer Hₙ par des intégrales (inégalité intégrée, sommes télescopiques, limite, étapes à ranger)."),
 dict(p=P2, g=None, r='Intégration', t='Bilan',
  m=[('a497be81', 1), ('31defbfe', 1), ('95ee8348', 1), ('5e702745', 1), ('cbf68747', 1, [1, 2, 3]), ('b52c53d8', 1),
     ('1093da29', 1), ('74da1cd6', 1), ('e68152f7', 1), ('3b396d9c', 1), ('fafe2d94', 1)],
  ecrire=[],
  note="11 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte, ni démonstration (0b85dc50), ni « Pour aller plus loin » (a4fab858)."),
 # --- Partie 3 : Calcul intégral ---
 dict(p=P3, g='Intégration par parties', r='intégration par parties', t='Cours',
  m=[('b4554528', 3)], ecrire=['N2'],
  note="4 questions (TSPE-484) : la carte N2, puis en choix : la formule, ses hypothèses (dérivées continues), l'écrire pour x eˣ."),
 dict(p=P3, g='Intégration par parties', r='intégration par parties', t='Méthodes',
  m=[], ecrire=[('N3', 5)],
  note="5 questions, sans calcul : que poser pour u et v′ (x eˣ, ln x, x ln x, x cos x), et quand l'IPP ne sert pas (2x e^(x²) : forme u′eᵘ)."),
 dict(p=P3, g='Intégration par parties', r='intégration par parties', t='Applications',
  m=[('fc2ea212', 5, [1, 2, 4, 5, 6])], ecrire=[],
  note="5 questions (TSPE-488) : ∫ ln, ∫ x ln x, ∫ (ax + b)e^(kx), ∫ (ax + b)cos x, ∫ (ax + b)ln x. Écartées : v0 (x eˣ) et v3 (x e⁻ˣ), cas particuliers de v4."),
 dict(p=P3, g='Intégration par parties', r='intégration par parties', t='Démonstrations',
  m=[('6e4e779c', 4)], ecrire=[],
  note="4 questions (TSPE-495, démonstration du BO) : dérivée de uv, intégrer, isoler, l'ordre à ranger."),
 dict(p=P3, g='Aire sous une courbe, entre deux courbes', r='Intégrale et aire', t='Méthodes',
  m=[('2bab4895', 4)], ecrire=[],
  note="4 questions, sans calcul (Tle comp.) : ∫(f − g), −∫ f, couper par Chasles, × 2 cm²."),
 dict(p=P3, g='Aire sous une courbe, entre deux courbes', r='Intégrale et aire', t='Applications',
  m=[('2c643669', 5), ('164edf6b', 3)], ecrire=[],
  note="8 questions (TSPE-490) : aire sous 3x² + 1, eˣ, 1/x, 2x + 1, x² en cm² ; aire entre une droite et une parabole, entre exp et y = x, entre deux paraboles."),
 dict(p=P3, g="Suites d'intégrales", r="suites d'intégrales", t='Méthodes',
  m=[], ecrire=[('N4', 3)],
  note="3 questions, sans calcul : sens de variation → signe de Iₙ₊₁ − Iₙ par la positivité ; limite → encadrer puis gendarmes ; relation entre Iₙ et Iₙ₊₁ → intégration par parties."),
 dict(p=P3, g="Suites d'intégrales", r="suites d'intégrales", t='Applications',
  m=[('6035aa61', 5)], ecrire=[],
  note="5 questions (TSPE-491) : calculer Iₖ, sens de variation (×2), terme par la relation de récurrence (×2)."),
 dict(p=P3, g=None, r='Intégration', t='Bilan',
  m=[('b4554528', 1), ('fc2ea212', 1, [1, 2, 4, 5, 6]), ('2bab4895', 1), ('2c643669', 1), ('164edf6b', 1), ('6035aa61', 1)],
  ecrire=['N3', 'N4'],
  note="8 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte, ni démonstration (6e4e779c)."),
 # --- Partie 4 : Valeur moyenne ---
 dict(p=P4, g='Valeur moyenne', r='Valeur moyenne', t='Cours',
  m=[('c537dba8', 4), ('3e7d47c6', 4), ('74a9a876', 1)], ecrire=[],
  note="9 questions (TSPE-483), comme en Tle comp. : la carte, la formule, le rectangle de même aire, m ⩽ μ ⩽ M."),
 dict(p=P4, g='Valeur moyenne', r='Valeur moyenne', t='Applications',
  m=[('76843d15', 4), ('b9d542d5', 1), ('7a0b795c', 1)], ecrire=[],
  note="6 questions (TSPE-483, 486, 609) : calculer, estimer sur une courbe, encadrer."),
 dict(p=P4, g='Interpréter en contexte', r='Intégration', t='Problèmes',
  m=[('f26151ff', 2), ('298e2335', 1), ('ef513335', 5)], ecrire=[],
  note="8 questions (TSPE-492, 493) : distance, volume, vitesse moyenne ; coût marginal, concentration moyenne, énergie, température moyenne, indice de Gini. Rangement : la racine (intégrale et valeur moyenne)."),
 dict(p=P4, g=None, r='Intégration', t='Bilan',
  m=[('c537dba8', 1), ('3e7d47c6', 1), ('76843d15', 1), ('b9d542d5', 1), ('7a0b795c', 1), ('f26151ff', 1), ('298e2335', 1), ('ef513335', 1)],
  ecrire=[],
  note="8 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["5", "1_SPE"]) : modèles publiés de 5e et de 1re spé.
PREPARATION = [
 dict(titre='Aires des figures usuelles (rappels)',
  m=[('f3ae46e9', 1), ('72ac333e', 1), ('dc220b3b', 3), ('e206964d', 3), ('e05ecec7', 2, [0, 2])],
  note="10 questions, la Préparation de Tle comp. : aire d'un triangle (5e), figures composées (5e), Monte-Carlo sous la parabole (1re spé). L'intégrale d'une fonction positive se lit d'abord comme l'aire de ces figures."),
 dict(titre='Dériver un produit (rappels de 1re)',
  m=[('821df556', 2), ('8997f7c6', 2, [0, 2]), ('2f0add65', 3)],
  note="7 questions (1re spé) : la formule (uv)′ = u′v + uv′ en choix, dériver un produit de polynômes, avec une racine, avec une exponentielle. Sert l'intégration par parties. Écarté : 496f958d (une spec rouge, sans erreur prévue)."),
]

# Niveaux empruntés : T_COMP (modèles écrits au chapitre d'intégration de Tle comp.).
NIVEAUX_ACCEPTES = ['T_COMP']

# Modèles retenus sans erreur prévue (question:specs, 2026-12-15) : à compléter dans le lot (variations depuis 0).
SANS_ERREUR = {
 'fc2ea212': [0, 1, 2, 3], 'e68152f7': [0, 1, 2], 'fafe2d94': [0, 1, 2], '6035aa61': [0, 2, 3],
 'c9cd3e4e': [0], '22f0fe4b': [1, 2, 3], 'a4fab858': [1, 2, 3],
}

ECRIRE = {
 'N1': "Carte « linéarité et positivité de l'intégrale » : ∫(αf + βg) = α∫f + β∫g ; a ⩽ b et f ⩾ 0 → ∫ₐᵇ f ⩾ 0 ; f ⩽ g → ∫ f ⩽ ∫ g ; la réciproque est fausse — TSPE-480",
 'N2': "Carte « intégration par parties » : u, v dérivables, de dérivées continues sur [a ; b] → ∫ₐᵇ u v′ = [uv]ₐᵇ − ∫ₐᵇ u′ v ; d'où elle vient : (uv)′ = u′v + uv′ ; exemple ∫₀¹ x eˣ dx = 1 — TSPE-484",
 'N3': "Méthode « intégration par parties : que poser ? » (choix simple, 5 var.) : x eˣ → u = x, v′ = eˣ ; ln x → u = ln x, v′ = 1 ; x ln x → u = ln x, v′ = x ; x cos x → u = x, v′ = cos x ; 2x e^(x²) → pas d'IPP, forme u′eᵘ — TSPE-488",
 'N4': "Méthode « étudier une suite d'intégrales » (choix simple, 3 var.) : sens de variation → signe de Iₙ₊₁ − Iₙ = ∫(…) par la positivité ; limite → encadrer Iₙ puis théorème des gendarmes ; relation entre Iₙ₊₁ et Iₙ → intégration par parties — TSPE-491",
}


def total():
    """Nombre de questions : bloc, Préparation, et par série."""
    def n(s):
        return sum(x[1] for x in s['m']) + sum(e[1] if isinstance(e, tuple) else 1 for e in s['ecrire'])
    bloc = sum(n(s) for s in S)
    prep = sum(sum(x[1] for x in p['m']) for p in PREPARATION)
    return bloc, prep, [(s['p'], s['g'], s['t'], n(s)) for s in S]


if __name__ == '__main__':
    bloc, prep, detail = total()
    for d in detail:
        print(d)
    print(f'{len(S)} séries du bloc, {bloc} questions ; {len(PREPARATION)} Préparations, {prep} questions')

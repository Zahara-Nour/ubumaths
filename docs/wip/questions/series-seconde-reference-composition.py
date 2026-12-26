# Découpage et composition des séries de « Se faire un répertoire de courbes : les fonctions de référence » (2de)
# m = (id8, quantité[, variations retenues, depuis 0]) ; « ecrire » = modèles à écrire (nom, quantité, texte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# « compléter » = modèle publié retenu sans erreur prévue sur une case d'écriture (complété dans le lot).
P1, P2, P3 = 'Fonction carré', 'Fonction inverse', 'Fonction valeur absolue'
P4, P5 = 'Fonctions racine carrée et cube', 'Comparer et modéliser'
S = [
 # ── Partie 1 : fonction carré ─────────────────────────────────────────────────────────────
 dict(p=P1, g='Fonction carré : courbe, signe, variations', r='Fonction carré', t='Cours',
  m=[('602bd8d7', 1, [0]), ('71c7933f', 1, [0]), ('a1cd5403', 1, [3])], ecrire=[
  ('C1', 1, "Carte « La fonction carré » : définie sur ℝ par f(x) = x² ; courbe = parabole de sommet l'origine, symétrique par rapport à l'axe des ordonnées ((−x)² = x²) ; x² ⩾ 0, nul seulement en 0 ; décroissante sur ]−∞ ; 0], croissante sur [0 ; +∞[, minimum 0 en 0 ; sur [0 ; 1], x² ⩽ x, au-delà x² ⩾ x — 2-334"),
  ('C2', 2, "Vrai ou faux : « (−3)² = −9 » (faux) ; « si a < b, alors a² < b² » (faux : −3 < 1 et 9 > 1) ; « la fonction carré est décroissante sur ]−∞ ; 0] » (vrai) ; « pour tout réel x, x² ⩾ x » (faux sur ]0 ; 1[) ; « deux nombres opposés ont le même carré » (vrai) (vrai/faux, 5 var.) — 2-355")],
  note="6 questions : la carte et le vrai/faux (2) sont neufs ; les trois « à savoir » à choix (reconnaître la parabole, tableau de signes, tableau de variations) vont en Cours."),
 dict(p=P1, g='Fonction carré : courbe, signe, variations', r='Fonction carré', t='Démonstrations',
  m=[('a3f25691', 3), ('d28706b9', 3)], ecrire=[],
  note="6 questions, les deux démonstrations du BO sur le carré : variations (2-359) et position de y = x et y = x² pour x ⩾ 0 (2-358), à trous puis étapes à ranger. À compléter : a3f25691 v0, d28706b9 v0 (case de factorisation)."),
 dict(p=P1, g='Fonction carré : courbe, signe, variations', r='Fonction carré', t='Applications',
  m=[('602bd8d7', 2, [1, 2]), ('a1cd5403', 2, [0, 1, 2]), ('71c7933f', 2, [1, 2]), ('70828a15', 3)], ecrire=[],
  note="9 questions : image d'un négatif, d'un décimal ; intervalles de variation, minimum ; signe de −kx² et de (x − a)² ; encadrer x² (bornes positives, négatives, de part et d'autre de 0, 2-355). À compléter : 602bd8d7 v1, v2 ; a1cd5403 v0 à v2 ; 71c7933f v2."),
 dict(p=P1, g='x² = k et x² < k', r='x² = k, x² < k', t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« x² = k, x² < k : que faire ? » : k > 0 → deux solutions opposées −√k et √k ; k < 0 → aucune solution (un carré est positif) ; x² < k avec k > 0 → entre −√k et √k ; x² > k → en dehors ; résoudre graphiquement → tracer la droite y = k et lire les abscisses des points d'intersection (pièges : √k seul, ]−∞ ; √k[ pour x² < k) (choix simple, 5 var.) — 2-463")],
  note="2 questions, sans calcul."),
 dict(p=P1, g='x² = k et x² < k', r='x² = k, x² < k', t='Applications',
  m=[('9c4f6b4f', 2), ('08c059b8', 3), ('37f39db3', 3, [0, 1, 3, 4]), ('8bc8159f', 3)], ecrire=[],
  note="11 questions, les quatre points : graphiquement (2-341, 2-462) puis algébriquement (2-461, 2-463), k positif, nul ou négatif, les quatre sens. Une de plus qu'une dizaine : les inéquations graphiques et algébriques valent chacune trois tirages (sens et signe de k). ac9579d6 (x² = a) déjà au ch. 7. À compléter : 9c4f6b4f v0, v1 ; 08c059b8 v0, v1 ; 37f39db3 v0, v1 ; 8bc8159f v0 à v3."),
 dict(p=P1, g=None, r='Fonction carré', t='Bilan',
  m=[('602bd8d7', 1, [1, 2]), ('a1cd5403', 1, [0, 1, 2]), ('71c7933f', 1, [1, 2]), ('70828a15', 1),
     ('9c4f6b4f', 1), ('08c059b8', 1), ('37f39db3', 1, [0, 1, 3, 4]), ('8bc8159f', 1)],
  ecrire=[('C2', 1, ''), ('M1', 1, '')],
  note="8 de l'existant + 2 neufs → 10. Sans démonstration ni carte."),
 # ── Partie 2 : fonction inverse ───────────────────────────────────────────────────────────
 dict(p=P2, g='Fonction inverse : courbe, signe, variations', r='Fonction inverse', t='Cours',
  m=[('1048e462', 1, [0]), ('0cecc7f2', 1, [1])], ecrire=[
  ('C3', 1, "Carte « La fonction inverse » : définie sur ℝ \\ {0} par f(x) = 1/x (0 n'a pas d'inverse) ; courbe = hyperbole en deux branches, symétrique par rapport à l'origine ; 1/x a le signe de x ; décroissante sur ]−∞ ; 0[ et sur ]0 ; +∞[, mais pas sur ℝ \\ {0} (−1 < 1 et −1 < 1) — 2-335"),
  ('C4', 2, "Vrai ou faux : « la fonction inverse est décroissante sur ℝ \\ {0} » (faux) ; « si 0 < a < b, alors 1/a > 1/b » (vrai) ; « pour tout réel x non nul, 1/x > 0 » (faux) ; « l'inverse de 0 est 0 » (faux) ; « l'hyperbole est symétrique par rapport à l'origine » (vrai) (vrai/faux, 5 var.) — 2-335")],
  note="5 questions : carte et vrai/faux neufs ; reconnaître l'hyperbole et le signe de 1/x (« à savoir » à choix) en Cours."),
 dict(p=P2, g='Fonction inverse : courbe, signe, variations', r='Fonction inverse', t='Démonstrations',
  m=[('b0a94f05', 3)], ecrire=[],
  note="3 questions, la démonstration du BO (2-360). À compléter : b0a94f05 v0."),
 dict(p=P2, g='Fonction inverse : courbe, signe, variations', r='Fonction inverse', t='Applications',
  m=[('1048e462', 4, [1, 2, 3, 4]), ('0cecc7f2', 1, [3])], ecrire=[],
  note="5 questions : ensemble de définition, image d'une fraction et d'un décimal, tableau de variations (double barre), signe d'une image sans calcul. À compléter : 1048e462 v1, v2 (v3 : flèches, pas d'erreur prévue possible)."),
 dict(p=P2, g='1/x = k et 1/x < k', r='1/x = k, 1/x < k', t='Méthodes', m=[], ecrire=[
  ('M2', 2, "« 1/x = k, 1/x < k : que faire ? » : 1/x = k avec k ≠ 0 → une seule solution, 1/k ; 1/x = 0 → aucune ; 1/x < k avec k > 0 → la branche négative en entier, plus x > 1/k ; avec k < 0 → seulement entre 1/k et 0 ; 0 n'est jamais solution (pièges : oublier la branche négative, garder 0, inverser sans tenir compte du signe) (choix simple, 5 var.) — 2-466")],
  note="2 questions, sans calcul."),
 dict(p=P2, g='1/x = k et 1/x < k', r='1/x = k, 1/x < k', t='Applications',
  m=[('60207cfd', 1), ('2d4c0b35', 2), ('214f91c0', 2)], ecrire=[
  ('A2', 3, "« Résoudre 1/x = k » algébriquement : k entier, fraction (1/x = 3/4), décimal négatif (1/x = −0,2), k = 0 → ∅ (3 var., 3 erreurs prévues : k au lieu de 1/k, −1/k, {0}) — 2-464")],
  note="8 questions, les quatre points. A2 neuf : les deux modèles « Division (2) » (419887ff, b0ef6947, 2-464) écrivent l'équation « b/x = a » en ligne, à l'ancienne ; écartés. À compléter : 60207cfd, 2d4c0b35, 214f91c0."),
 dict(p=P2, g=None, r='Fonction inverse', t='Bilan',
  m=[('1048e462', 1, [1, 2, 4]), ('0cecc7f2', 1, [3]), ('60207cfd', 1), ('2d4c0b35', 1), ('214f91c0', 1)],
  ecrire=[('C4', 1, ''), ('M2', 1, ''), ('A2', 1, '')],
  note="5 de l'existant + 3 neufs → 8."),
 # ── Partie 3 : fonction valeur absolue ───────────────────────────────────────────────────
 dict(p=P3, g='Fonction valeur absolue : courbe, signe, variations', r='Fonction valeur absolue', t='Cours',
  m=[('b44e582b', 2, [0, 1]), ('23908ef7', 1, [0]), ('752c6c5e', 1, [3])], ecrire=[
  ('C5', 1, "Carte « La fonction valeur absolue » : |x| = x si x ⩾ 0, |x| = −x si x < 0 (distance de x à 0) ; courbe en V, pointe à l'origine, symétrique par rapport à l'axe des ordonnées ; |x| ⩾ 0, nul seulement en 0 ; décroissante sur ]−∞ ; 0], croissante sur [0 ; +∞[, minimum 0 en 0 — 2-333")],
  note="5 questions : carte neuve ; quatre « à savoir » à choix (reconnaître le V, |x| pour x < 0, tableaux de signes et de variations). Pas de vrai/faux : les choix existants le font."),
 dict(p=P3, g='Fonction valeur absolue : courbe, signe, variations', r='Fonction valeur absolue', t='Applications',
  m=[('b44e582b', 1, [2]), ('23908ef7', 2, [1, 2]), ('752c6c5e', 3, [0, 1, 2])], ecrire=[],
  note="6 questions : image d'un négatif ; |x| > 0 ; signe de −k|x| ; intervalles de variation, minimum. À compléter : b44e582b v2 ; 23908ef7 v1 ; 752c6c5e v0 à v2."),
 dict(p=P3, g='|x| = k et |x| < k', r='équations et inéquations', t='Applications',
  m=[('b807cc6c', 2), ('cbf00ce7', 2), ('80a87e34', 3)], ecrire=[
  ('A3', 2, "« Résoudre |x| = k » algébriquement : k entier ou fraction → {−k ; k} ; k = 0 → {0} ; k < 0 → ∅ (3 var., 3 erreurs prévues : {k} seul, {−k ; k} pour k < 0, ∅ pour k = 0) — 2-458")],
  note="9 questions, les quatre points. A3 neuf : 62b99aa7 (2-458) écrit « abs(x) = a » ; écarté. Pas de Méthodes : celles de la valeur absolue (distance, intervalle centré) sont au ch. 1. À compléter : b807cc6c, cbf00ce7, 80a87e34."),
 dict(p=P3, g=None, r='Fonction valeur absolue', t='Bilan',
  m=[('b44e582b', 1, [2]), ('23908ef7', 1, [1, 2]), ('752c6c5e', 1, [0, 1, 2]), ('b807cc6c', 1), ('cbf00ce7', 1), ('80a87e34', 1)],
  ecrire=[('A3', 1, '')],
  note="6 de l'existant + 1 neuf → 7."),
 # ── Partie 4 : fonctions racine carrée et cube ───────────────────────────────────────────
 dict(p=P4, g='Fonction racine carrée', r='Fonction racine carrée', t='Cours', m=[], ecrire=[
  ('C6', 1, "Carte « La fonction racine carrée » : définie sur [0 ; +∞[ par f(x) = √x ; courbe : demi-parabole couchée, partant de l'origine ; √x ⩾ 0 ; croissante sur [0 ; +∞[ ; pour k ⩾ 0, √x = k ⟺ x = k² ; √x = k sans solution si k < 0 ; √x < k → 0 ⩽ x < k² — 2-467"),
  ('C7', 2, "Vrai ou faux : « √x est défini pour tout réel x » (faux) ; « si 0 ⩽ a < b, alors √a < √b » (vrai) ; « l'équation √x = −2 a pour solution 4 » (faux) ; « les solutions de √x < 3 forment l'intervalle ]−∞ ; 9[ » (faux, [0 ; 9[) ; « √x = 5 a pour solution 25 » (vrai) (vrai/faux, 5 var.) — 2-469")],
  note="3 questions, toutes neuves : aucun Cours de la racine carrée comme fonction (le BO n'en demande que les équations et inéquations)."),
 dict(p=P4, g='Fonction racine carrée', r='Fonction racine carrée', t='Applications',
  m=[('1ac09759', 2), ('a371b402', 2), ('05e8453d', 3), ('cd8f96ba', 3)], ecrire=[],
  note="10 questions, les quatre points (2-343, 2-468, 2-467, 2-469). À compléter : les quatre."),
 dict(p=P4, g='Fonction cube', r='Fonction cube', t='Cours', m=[], ecrire=[
  ('C8', 1, "Carte « La fonction cube » : définie sur ℝ par f(x) = x³ ; courbe symétrique par rapport à l'origine ((−x)³ = −x³) ; x³ a le signe de x ; croissante sur ℝ ; x³ = k a une seule solution pour tout k ; x³ < k ⟺ x < la solution de x³ = k — 2-470"),
  ('C9', 2, "Vrai ou faux : « (−2)³ = 8 » (faux) ; « la fonction cube est croissante sur ℝ » (vrai) ; « l'équation x³ = −8 n'a pas de solution » (faux, −2) ; « x³ = 27 a deux solutions, −3 et 3 » (faux) ; « si a < b, alors a³ < b³ » (vrai) (vrai/faux, 5 var.) — 2-472")],
  note="3 questions, toutes neuves."),
 dict(p=P4, g='Fonction cube', r='Fonction cube', t='Applications',
  m=[('98892db9', 1), ('52e58bd6', 1), ('e7b37987', 3), ('811f6004', 2)], ecrire=[],
  note="7 questions, les quatre points (2-344, 2-471, 2-470, 2-472). À compléter : les quatre."),
 dict(p=P4, g='Pour aller plus loin', r='Fonction racine carrée', t='Applications',
  m=[('4014a007', 3)], ecrire=[],
  note="3 questions, l'approfondissement du BO (2-363) : relier les courbes de la racine carrée et du carré (symétrie d'axe y = x). Hors bilan. À compléter : 4014a007 v0."),
 dict(p=P4, g=None, r='Fonctions', t='Bilan',
  m=[('1ac09759', 1), ('a371b402', 1), ('05e8453d', 1), ('cd8f96ba', 1), ('98892db9', 1), ('52e58bd6', 1), ('e7b37987', 1), ('811f6004', 1)],
  ecrire=[('C7', 1, ''), ('C9', 1, '')],
  note="8 de l'existant + 2 neufs → 10. Rangé sous « Fonctions », nœud commun à « Fonction racine carrée » et « Fonction cube »."),
 # ── Partie 5 : comparer et modéliser ─────────────────────────────────────────────────────
 dict(p=P5, g='Signe et comparaison des images', r='Généralités sur les fonctions', t='Cours',
  m=[('0cecc7f2', 2, [0, 2])], ecrire=[
  ('C10', 1, "Carte « Le répertoire des courbes » : les cinq courbes (carré, inverse, valeur absolue, racine carrée, cube) côte à côte, avec leur signe et leur sens de variation ; comparer f(a) et f(b) sans calculer : sur un intervalle où f est croissante, l'ordre est conservé, où elle est décroissante, il est renversé ; pour le carré et la valeur absolue, de part et d'autre de 0, on compare les distances à 0 — 2-356"),
  ('C11', 2, "Vrai ou faux : « si a < b, alors a² < b² » (faux) ; « si 0 < a < b, alors 1/a > 1/b » (vrai) ; « si 0 ⩽ a < b, alors √a < √b » (vrai) ; « si a < b < 0, alors |a| < |b| » (faux) ; « si a < b, alors a³ < b³ » (vrai) (vrai/faux, 5 var.) — 2-356")],
  note="5 questions : signe de x² et de |x| (2-329, « à savoir » à choix) ; carte et vrai/faux neufs."),
 dict(p=P5, g='Signe et comparaison des images', r='Généralités sur les fonctions', t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Comparer f(a) et f(b) : que regarder ? » : carré, a et b positifs → croissante, l'ordre est conservé ; carré, a et b négatifs → décroissante, l'ordre est renversé ; carré ou valeur absolue, signes contraires → comparer les distances à 0 ; inverse, a et b de même signe → décroissante sur chaque branche ; inverse, signes contraires → le signe suffit (pièges : appliquer « décroissante » à deux nombres de signes contraires, garder l'ordre pour le carré de négatifs) (choix simple, 5 var.) — 2-356")],
  note="2 questions, sans calcul."),
 dict(p=P5, g='Signe et comparaison des images', r='Généralités sur les fonctions', t='Applications',
  m=[('5eec6d7d', 1), ('275cb665', 3), ('4f887f53', 4, [0, 1, 2, 3, 4, 5, 7, 8]), ('c7840c10', 2)], ecrire=[],
  note="10 questions : relier courbes et fonctions ; comparer f(a) et f(b) graphiquement (2-477) puis numériquement (2-356, sans la v6 affine, prise au ch. 8) ; ranger x, x², x³, √x. Aucune case d'écriture : rien à compléter."),
 dict(p=P5, g='Se ramener à une fonction de référence', r='équations et inéquations f(x) = k', t='Applications',
  m=[('2a249385', 3), ('d86c9577', 3)], ecrire=[],
  note="6 questions : f(x) = k et f(x) < k pour 2x² + 1, 3/x − 1, 2√x + 1, 2x³ + 3 (2-461 à 2-472 au-delà de la forme nue). À compléter : 2a249385 v0 à v3 ; d86c9577 v0 à v2."),
 dict(p=P5, g='Se ramener à une fonction de référence', r='équations et inéquations f(x) = k', t='Problèmes', m=[], ecrire=[
  ('P1', 3, "« Modéliser avec une fonction de référence » : côté d'un carré dont l'aire ne dépasse pas k cm² (x² ⩽ k, x ⩾ 0) ; temps de trajet t = d/v, vitesse pour arriver en moins de t minutes (inverse) ; arête d'un cube de volume donné (x³ = k) ; chute libre d = 5t², durée pour tomber de h mètres (4 var., 3 erreurs prévues par case d'écriture) — point à fixer en phase 0")],
  note="3 questions, toutes neuves : aucun problème de 2de sur les fonctions de référence (04f3fc54, Tle comp., mélange exponentielle et logarithme)."),
 dict(p=P5, g=None, r='Généralités sur les fonctions', t='Bilan',
  m=[('0cecc7f2', 1, [4]), ('5eec6d7d', 1), ('275cb665', 1), ('4f887f53', 1, [0, 1, 2, 3, 4, 5, 7, 8]), ('c7840c10', 1), ('2a249385', 1), ('d86c9577', 1)],
  ecrire=[('C11', 1, ''), ('M3', 1, ''), ('P1', 1, '')],
  note="7 de l'existant + 3 neufs → 10. Rangé sous « Généralités sur les fonctions », nœud commun lu en base à « signe », « variations » et « équations et inéquations f(x) = k »."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["4", "3"]) : modèles publiés du collège.
PREPARATION = [
 dict(titre='Carrés, racines carrées et inverses (4e, 3e)',
  m=[('4df558f0', 1), ('62eae788', 2, [0, 2]), ('7407f328', 2, [0, 1]), ('8cb2cdfd', 2, [0, 2])],
  note="7 questions : carré et racine carrée d'un nombre (4e) ; inverse d'un nombre, ne pas le confondre avec l'opposé (4e) ; courbe de la fonction carré et son tableau de valeurs (3e) ; résoudre x² = a graphiquement (3e). Aucun Cours du collège sur ces fonctions."),
]

QUESTIONS = [
 "Cinq parties, une par fonction (carré ; inverse ; valeur absolue ; racine carrée et cube) puis « Comparer et modéliser » ? Recommandation : oui (le BO laisse étudier chaque fonction « au moment le plus opportun » : le prof peut placer la partie « carré » seule). Autre choix : deux parties, « courbes, signe, variations » et « f(x) = k, f(x) < k », toutes fonctions mêlées (moins de séries, mais un bilan qui suppose les cinq fonctions vues).",
 "Préparation : une série « Carrés, racines carrées et inverses (4e, 3e) », niveauxPreparation: [\"4\", \"3\"] ? Recommandation : oui.",
 "Partie 4 : la « Pour aller plus loin » (relier les courbes de la racine carrée et du carré, 4014a007) en Applications, hors bilan ? Recommandation : oui.",
]

if __name__ == '__main__':
    import collections
    neufs = {}
    for s in S:
        for nom, q, _ in s['ecrire']:
            neufs.setdefault(nom, 0)
    total = 0
    for s in S:
        n = sum(x[1] for x in s['m']) + sum(e[1] for e in s['ecrire'])
        total += n
        print(f"{s['p'][:24]:24} | {(s['g'] or '—')[:45]:45} | {s['t']:15} | {n}")
    prep = sum(x[1] for p in PREPARATION for x in p['m'])
    print(f"{len(S)} séries, {total} questions ; Préparation : {len(PREPARATION)} série, {prep} questions ; {len(neufs)} modèles à écrire")

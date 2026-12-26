# Découpage et composition des séries de « Faire des parts égales : la division » (6e)
# m = (id8, quantité[, variations retenues, depuis 0]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-13) : 6-123, 6-124 → « division euclidienne » (Nombres et calculs › Entiers : division) ;
# 6-121, 6-122 → « division » (Nombres et calculs › Décimaux : calculs). Bilans : nœud commun de chaque partie.
P1, P2 = 'Division euclidienne', 'Division décimale'
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Division euclidienne', r='division euclidienne', t='Cours', m=[('c04b78f8', 1, [2])], ecrire=[
  "C1. Carte : la division euclidienne (dividende, diviseur, quotient, reste ; 47 = (5 × 9) + 2 avec 2 < 5 ; le reste est toujours plus petit que le diviseur) — 6-123",
  "C2. Vrai ou faux, 3 var. : « dans 47 = (5 × 9) + 2, le reste est 9 » (faux) ; « 50 = (7 × 6) + 8 est l'égalité de la division euclidienne de 50 par 7 » (faux : 8 > 7) ; « si le reste est 0, le diviseur divise le dividende » (vrai), nombres tirés ×2 — 6-123"],
  note="1 carte + 3 questions. c04b78f8 v2 (que représente ce nombre : dividende, diviseur, quotient, reste ?) est un « À savoir » à choix, donc en Cours."),
 dict(p=P1, g='Division euclidienne', r='division euclidienne', t='Méthodes', m=[], ecrire=[
  "M1. « Avant de poser 1 538 ÷ 7 : combien de chiffres aura le quotient ? » choix simple : 3, car 7 × 100 = 700 ≤ 1 538 < 7 × 1 000 (pièges : 4, autant que le dividende ; 1 ; on ne peut pas savoir sans poser), nombres tirés ×1 — 6-123",
  "M2. « On trouve 158 = (7 × 22) + 4. Comment vérifier que c'est la division euclidienne de 158 par 7 ? » choix simple : calculer 7 × 22 + 4 et vérifier que le reste 4 est plus petit que 7 (pièges : calculer 7 × 22 seulement ; vérifier que 22 + 4 = 26 ; vérifier que le reste est plus petit que le quotient), nombres tirés ×1 — 6-123"],
  note="2 questions : estimer le quotient avant de poser, contrôler par l'égalité et la condition sur le reste."),
 dict(p=P1, g='Division euclidienne', r='division euclidienne', t='Applications', m=[('c04b78f8', 2, [0, 1]), ('3c9284c5', 3)], ecrire=[],
  note="5 questions : compléter l'égalité (reste plus petit que le diviseur, puis égalité à corriger) ; poser la division (diviseur à un chiffre, à deux chiffres, zéro au quotient)."),
 dict(p=P1, g='Problèmes de division euclidienne', r='division euclidienne', t='Méthodes', m=[], ecrire=[
  "M3. « Que répondre ? » choix simple, 3 var. (158 œufs, boîtes de 12 : 158 = (12 × 13) + 2) : boîtes pleines → le quotient 13 ; boîtes pour tout ranger → le quotient + 1, 14 ; œufs qui restent → le reste 2 (pièges : les deux autres et 13,2), nombres tirés ×2 — 6-124",
  "M4. « Quelle division faut-il faire ? » choix simple, 2 var. : nombre de parts (158 élèves en équipes de 7 : combien d'équipes ?) et valeur d'une part (158 cartes distribuées à 7 joueurs : combien chacun ?) → division euclidienne de 158 par 7 (pièges : de 7 par 158 ; 158 × 7 ; 158 − 7), nombres tirés ×1 — 6-124"],
  note="2 + 1 questions : les deux sens de la division (BO : partition, quotition) et la réponse selon la question posée."),
 dict(p=P1, g='Problèmes de division euclidienne', r='division euclidienne', t='Problèmes', m=[('3f4bacc6', 6)], ecrire=[],
  note="6 questions, les 6 variations : boîtes pleines et reste, cars (quotient + 1), jours en semaines, perles qui manquent, colliers et reste, jour de la semaine dans N jours."),
 dict(p=P1, g=None, r='division euclidienne', t='Bilan', m=[('c04b78f8', 1, [0]), ('3c9284c5', 1, [1]), ('3f4bacc6', 3, [0, 1, 4])], ecrire=[],
  note="5 de l'existant + les 5 neufs évaluables de la partie (C2, M1, M2, M3, M4) → 10."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Diviser un décimal par un entier', r='division', t='Cours', m=[], ecrire=[
  "C3. Carte : diviser un décimal par un entier (on divise comme les entiers ; virgule au quotient quand on abaisse le chiffre des dixièmes ; reste non nul : on écrit des zéros, 7 = 7,0 = 7,00, et on continue ; on vérifie par une multiplication ; certains quotients ne s'arrêtent jamais, 10 ÷ 3 = 3,333… : on donne une valeur arrondie ; exemple 9,6 ÷ 4 = 2,4) — 6-121",
  "C4. Vrai ou faux, 3 var. : « 7 ÷ 4 = 1,3 car 7 = (4 × 1) + 3 » (faux : 1,75) ; « pour continuer 7 ÷ 4, on peut écrire 7 sous la forme 7,00 » (vrai) ; « en continuant assez loin, 10 ÷ 3 finit par tomber juste » (faux), nombres tirés ×2 — 6-121"],
  note="1 carte + 2 questions : le reste n'est pas la partie décimale, les zéros pour continuer, les quotients qui ne s'arrêtent pas."),
 dict(p=P2, g='Diviser un décimal par un entier', r='division', t='Méthodes', m=[], ecrire=[
  "M5. « 7 ÷ 4 : quotient 1, reste 3. Que faire pour continuer ? » choix simple : écrire 7,0, placer la virgule au quotient et diviser 30 dixièmes par 4 (pièges : écrire 1,3 ; s'arrêter à 1 ; ajouter 3 au quotient), nombres tirés ×1 — 6-121",
  "M6. « Calculer 9,6 ÷ 4 » : 4 étapes à ranger (9 ÷ 4 = 2, reste 1 ; abaisser le 6 et placer la virgule au quotient ; 16 ÷ 4 = 4 ; vérifier : 4 × 2,4 = 9,6), nombres tirés ×1 — 6-121",
  "M7. « Pour vérifier que 15,6 ÷ 6 = 2,6, quel calcul faire ? » choix simple : 6 × 2,6 (pièges : 15,6 × 6 ; 2,6 ÷ 6 ; 15,6 − 2,6), nombres tirés ×1 — 6-121"],
  note="3 questions : continuer après la virgule, l'ordre des étapes, le contrôle par la multiplication."),
 dict(p=P2, g='Diviser un décimal par un entier', r='division', t='Applications', m=[('7f0fbff0', 1), ('26aceb03', 3), ('d6415687', 2), ('dfb52584', 1)], ecrire=[],
  note="7 questions : quotient de tête (4,5 ÷ 5) ; diviser un décimal, un entier (quotient décimal), arrondir au centième ; poser la division (dividende décimal, dividende entier). d6415687 et dfb52584 sont de CM2 (`niveauxAcceptes: [\"CM2\"]`) : les seules divisions décimales posées dans l'outil « operation », cas du programme de 6e (diviseur à un chiffre)."),
 dict(p=P2, g='Problèmes de division décimale', r='division', t='Méthodes', m=[], ecrire=[
  "M8. « Division euclidienne ou division décimale ? » choix simple, 3 var. : 4 amis partagent 26 € (décimale : 6,50 €) ; 26 élèves en équipes de 4, combien d'équipes complètes (euclidienne) ; un ruban de 26 m coupé en 4 morceaux égaux (décimale), nombres tirés ×2 — 6-122",
  "M9. « Quel calcul donne la réponse ? » choix simple, 2 var. : 6 cahiers coûtent 10,20 €, prix d'un cahier → 10,20 ÷ 6 ; un cahier coûte 1,70 €, prix de 6 cahiers → 1,70 × 6 (pièges : les autres opérations, 6 ÷ 10,20), nombres tirés ×2 — 6-122"],
  note="4 questions : savoir quand le reste a un sens ; ne pas diviser par réflexe (une variation demande une multiplication)."),
 dict(p=P2, g='Problèmes de division décimale', r='division', t='Problèmes', m=[('87cfa41b', 5)], ecrire=[],
  note="5 questions, les 5 variations : partager une somme, couper un ruban, prix d'un objet, jus en centilitres arrondi, part arrondie au centime par excès."),
 dict(p=P2, g=None, r='division', t='Bilan', m=[('7f0fbff0', 1), ('26aceb03', 2, [0, 1]), ('87cfa41b', 3, [0, 3, 4])], ecrire=[],
  note="6 de l'existant (de 6e seulement) + les 6 neufs évaluables de la partie (C4, M5, M6, M7, M8, M9) → 12."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["CM1", "CM2"]).
PREPARATION = [
 dict(titre='La division au CM1 et au CM2', m=[('e55366fc', 2, [1, 2]), ('b3771f79', 1, [0]), ('4b666c28', 1), ('1f2d5097', 1), ('3437286f', 1)],
  note="6 questions de CM1-CM2 : partage exact (valeur d'une part, nombre de parts), partage avec un reste, poser une division euclidienne (diviseur à un chiffre), diviser par 4, moitié d'un décimal."),
]

# Écartés (relus, non retenus) : 590169c4 (÷ 10, 100, 1 000 : chapitre 1-2, automatisme) ; 36991abb (arrondir un
# quotient : ch. 5, 6-112) ; 2af325bb (schéma en barres, parts égales et un reste : ch. 11) ; égalités à trous de
# CM1-CM2 (4b1968b9, 651836d4, 45e06ece, 668b1fe6 : préfigurent a × x = b, ch. 5) ; 3b691903 (÷ 8, double 1f2d5097) ;
# edc5d7d4 (moitié, double 3437286f) ; multiples et diviseurs de CM1-CM2 (5e).

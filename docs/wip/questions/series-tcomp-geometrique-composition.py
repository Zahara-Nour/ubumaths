# Découpage et composition des séries de « Prévoir l'attente du premier succès : la loi géométrique » (Tle comp.)
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (W1…W10, décrits dans ECRIRE) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni algorithme,
# ni démonstration). Préparation : section « Préparation » (niveauxPreparation : ["2", "1_SPE"]).
P = 'Loi géométrique'
S = [
 dict(p=P, g='Définition et expression', r='loi géométrique', t='Cours',
  m=[('592249c4', 4), ('6ed30b1a', 1, [0])], ecrire=['W1'],
  note="6 questions : la carte, puis ce que compte X, ses valeurs, l'évènement {X = k} (k − 1 échecs puis un succès), {X = 1} au dé, et la formule de P(X = k) en choix."),
 dict(p=P, g='Définition et expression', r='loi géométrique', t='Méthodes',
  m=[], ecrire=['W4', 'W3'],
  note="7 questions, sans calcul : justifier qu'une variable suit une loi géométrique (étapes à ranger, ×2) ; quel calcul pour P(X = k), P(X ⩽ k), P(X > k), P(X ⩾ k), « sachant déjà m échecs » (×5)."),
 dict(p=P, g='Calculer des probabilités', r='loi géométrique', t='Applications',
  m=[('6ed30b1a', 3, [1, 2, 3]), ('13e2d419', 3)], ecrire=['W6'],
  note="9 questions : P(X = k) en fonction de k, P(X = 1), le quotient P(X = k + 1)/P(X = k) ; P(X = k), P(X ⩽ k), P(X > k) ; seuil par ln (×3). Le seuil vient ici : ln est au ch. 4, avant ce chapitre (choix de structure du 2026-12-12)."),
 dict(p=P, g='Représentation graphique', r='loi géométrique', t='Applications',
  m=[('162adccd', 4)], ecrire=[],
  note="4 questions (TCOMP-366) : lire p sur le diagramme, son allure, comparer deux paramètres, le bâton le plus haut."),
 dict(p=P, g='Identifier la loi', r='loi géométrique', t='Applications',
  m=[('ea8d7ae6', 1), ('30b597c3', 1, [1])], ecrire=['W5'],
  note="6 questions (TCOMP-368) : loi du nombre de lancers jusqu'au premier n ; tirage sans remise (aucune loi) ; binomiale, géométrique ou aucune ? (×4). 30b597c3 v0 (binomiale seule) écartée."),
 dict(p=P, g='Espérance', r='loi géométrique', t='Applications',
  m=[('76b4061b', 1), ('fea56448', 1, [1])], ecrire=['W7'],
  note="5 questions (TCOMP-365) : nombre moyen de tentatives ; coût moyen d'une réaction réussie ; E à partir de p, p à partir de E, comparer deux joueurs (×3). fea56448 : variation géométrique seulement (les autres sont au ch. 3)."),
 dict(p=P, g='Absence de mémoire', r='absence de mémoire', t='Cours',
  m=[('c8e91340', 4)], ecrire=['W2'],
  note="5 questions : la carte, puis la formule, son sens en mots, le « numéro en retard » à la roulette, un calcul direct."),
 dict(p=P, g='Absence de mémoire', r='absence de mémoire', t='Démonstrations',
  m=[('d3b10d41', 6)], ecrire=[],
  note="6 questions (TCOMP-307, démonstration possible du BO) : le sens direct en quatre étapes (dont l'ordre à ranger), puis la réciproque (u_{n+1} = q u_n, puis P(X = k))."),
 dict(p=P, g='Absence de mémoire', r='absence de mémoire', t='Applications',
  m=[('7d3632bb', 1)], ecrire=['W8'],
  note="4 questions (TCOMP-301) : durée de vie d'un composant ; absence de mémoire en situation (×3)."),
 dict(p=P, g='Simuler la loi géométrique', r='loi géométrique', t='Algorithmes',
  m=[('92efdd46', 1, [2])], ecrire=['W10'],
  note="3 questions : « Exemple d'algorithme » du thème d'étude « Temps d'attente » (simulation à partir du schéma de Bernoulli) : la fonction attente(k) de 2de (lancer un dé jusqu'à k), puis W10 (×2)."),
 dict(p=P, g="Temps d'attente", r='Autres lois', t='Problèmes',
  m=[('fea56448', 1, [4])], ecrire=['W9'],
  note="4 questions, thème d'étude « Temps d'attente » : crue centennale, appels, composant (×3) ; deux méthodes de réparation, laquelle coûte le moins en moyenne."),
 dict(p=P, g=None, r='Autres lois', t='Bilan',
  m=[('592249c4', 1), ('6ed30b1a', 1), ('13e2d419', 1), ('162adccd', 1), ('ea8d7ae6', 1), ('30b597c3', 1, [1]),
     ('76b4061b', 1), ('fea56448', 2, [1, 4]), ('c8e91340', 1), ('7d3632bb', 1)],
  ecrire=['W3', 'W4', 'W5', 'W6', 'W7', 'W8', 'W9'],
  note="18 questions : un exemplaire de chaque modèle évaluable de la partie, fea56448 deux fois (variations géométriques de deux séries). Ni carte, ni démonstration (d3b10d41), ni programme (92efdd46, W10)."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["2", "1_SPE"]) : modèles publiés de 2de et de 1re spé.
PREPARATION = [
 dict(titre='Probabilités conditionnelles et épreuves répétées (rappels)',
  m=[('526ea067', 2, [0, 2]), ('85f4e5b0', 2, [0, 3]), ('ad1e88e2', 1, [0]), ('b535b8fd', 1, [0]),
     ('f2ed0ea0', 1, [0]), ('d8c9cb60', 1, [1]), ('d5780995', 1)],
  note="9 questions : définition de P_A(B) (l'absence de mémoire est une probabilité conditionnelle), vrai ou faux, formule du produit ; probabilité d'un chemin d'épreuves indépendantes, « n − 1 échecs puis un succès » (c'est P(X = n)), « au moins un succès » (c'est 1 − P(X > n))."),
]

# Niveaux empruntés : T_SPE (ea8d7ae6, 76b4061b, 13e2d419, 7d3632bb, 30b597c3 sont T_SPE/T_COMP : rien à demander) ;
# 2 (92efdd46, Algorithmes).
NIVEAUX_ACCEPTES = ['2']

# Modèles retenus sans erreur prévue (question:specs, 2026-12-14) : à compléter dans le lot.
SANS_ERREUR = ['13e2d419', '76b4061b', '7d3632bb']

ECRIRE = {
 'W1': "Carte « loi géométrique » : X rang du premier succès dans la répétition identique et indépendante d'une épreuve de Bernoulli de paramètre p ; valeurs 1, 2, 3, … ; P(X = k) = (1 − p)^(k−1) p ; P(X > k) = (1 − p)^k ; P(X ⩽ k) = 1 − (1 − p)^k ; E(X) = 1/p — TCOMP-364",
 'W2': "Carte « absence de mémoire » : P_{X>m}(X > m + n) = P(X > n) ; en mots (les échecs passés ne changent rien) ; la loi géométrique est la seule loi à valeurs dans {1, 2, …} sans mémoire — TCOMP-294",
 'W3': "Méthode « quel calcul pour cette probabilité ? » : P(X = k) → (1 − p)^(k−1) p ; P(X ⩽ k) → 1 − (1 − p)^k ; P(X > k) → (1 − p)^k ; « au moins k essais » P(X ⩾ k) → (1 − p)^(k−1) ; « déjà m échecs, encore plus de n » → absence de mémoire, P(X > n) (choix simple, 5 var.) — TCOMP-298",
 'W4': "Méthode « justifier que X suit une loi géométrique » : épreuve à deux issues ; succès de probabilité p ; répétée de façon identique et indépendante jusqu'au premier succès ; X donne le rang du premier succès ; donc X ~ G(p) (étapes à ranger, 2 var. : dé, tirage avec remise) — TCOMP-368",
 'W5': "Binomiale, géométrique ou aucune ? nombre de succès en n essais (binomiale), nombre d'essais jusqu'au premier succès (géométrique), tirages sans remise jusqu'au premier succès (aucune), nombre d'échecs avant le premier succès (aucune des deux : c'est X − 1) (choix simple, 4 var.) — TCOMP-368",
 'W6': "Seuil par ln : plus petit n tel que P(X ⩽ n) ⩾ s, ou tel que P(X > n) < s ; (1 − p)^n < s ⇔ n > ln s / ln(1 − p) (case, 3 var.) ; erreurs : n − 1 (arrondi par défaut), inégalité non retournée (division par ln(1 − p) < 0), ln p au lieu de ln(1 − p) — TCOMP-298",
 'W7': "Espérance d'une loi géométrique : E à partir de p ; p à partir d'un nombre moyen d'essais ; lequel de deux joueurs attend le moins en moyenne (case, 3 var.) ; erreurs : p au lieu de 1/p, 1/(1 − p), (1 − p)/p — TCOMP-365",
 'W8': "Absence de mémoire en situation : déjà m échecs, probabilité de devoir faire plus de n essais supplémentaires ; probabilité de réussir au prochain essai ; composant qui a déjà fonctionné m jours (case, 3 var.) ; erreurs : (1 − p)^(m+n), (1 − p)^m, 1 − (1 − p)^n — TCOMP-301",
 'W9': "Problème « temps d'attente » : crue centennale (p = 0,01 : nombre moyen d'années, probabilité d'aucune crue en 30 ans), appels téléphoniques minute par minute, composant électronique jour par jour (cases, 3 var.) ; erreurs : 1/p pris pour une durée certaine, p^n au lieu de (1 − p)^n, exposant n − 1 — TCOMP-368",
 'W10': "Simuler la loi géométrique en Python : compléter la condition de la boucle de premier_succes(p) (while random() >= p) ; estimer E(X) par la moyenne de 1000 simulations et la comparer à 1/p (2 var., python à compléter puis choix) — TCOMP-293",
}

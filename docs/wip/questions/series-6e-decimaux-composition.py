# Découpage et composition des séries de « Écrire plus précis que l'unité : les nombres décimaux » (6e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = le groupe est le nœud).
P1, P2 = 'Écrire les nombres', 'Repérer, comparer, arrondir'
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Chiffres et rangs', r='Décimaux : numération', t='Cours', m=[('d7781eed', 2, [0, 2])], ecrire=[
  "C1. Carte : les rangs, du millier au millième, et les liens (1 unité = 10 dixièmes = 100 centièmes = 1 000 millièmes) — 6-102",
  "C2. Carte : un nombre décimal s'écrit avec une fraction décimale (347/100) ou avec une virgule (3,47) ; un entier est un décimal — 6-104",
  "C3. Vrai ou faux, 4 var. : « dans 3,52, le chiffre des centièmes est 5 » (faux) ; « 4,70 = 4,7 » (vrai) ; « 0,3 = 3/100 » (faux) ; « 4,07 = 4,7 » (faux) ×3 — 6-101"],
  note="2 cartes + 5 questions. d7781eed, variations 0 et 2 (« a/10ⁿ est-il décimal ? », « un entier est-il décimal ? ») : un « À savoir » à choix, donc en Cours."),
 dict(p=P1, g='Chiffres et rangs', r='Décimaux : numération', t='Méthodes', m=[], ecrire=[
  "M1. « Nombre de » ou « chiffre des » ? Pour trouver le nombre de dizaines de 4 567,8 (ou de dixièmes de 3,47), que faire ? garder tous les chiffres jusqu'à ce rang (pièges : lire le seul chiffre de ce rang ; compter les chiffres) (choix simple, 2 var.) ×2 — 6-101",
  "M3. Pour savoir si 7/20 est décimal, que chercher ? une fraction égale de dénominateur 10, 100 ou 1 000 (pièges : le numérateur est-il pair ; la division tombe-t-elle sur un entier) (choix simple, 2 var.) ×1 — 6-104"],
  note="3 questions, sans calcul : la confusion « nombre de / chiffre des » est l'erreur la plus fréquente du BO."),
 dict(p=P1, g='Chiffres et rangs', r='Décimaux : numération', t='Applications', m=[('4d825d44', 2), ('4bcbbaae', 2), ('2c5bae8f', 2), ('67954fbb', 1), ('e831225e', 2), ('111ba9c5', 1), ('d7781eed', 1, [1, 3, 4])], ecrire=[],
  note="11 questions, tous de 6e : chiffre d'un rang, nombre de dizaines ou de centièmes, liens entre unités, changer de rang (× ou ÷ par 10, 100…), recomposer, lire sur le matériel, reconnaître un décimal (fractions a/b, variations 1, 3, 4)."),
 dict(p=P1, g='Lire et écrire les nombres', r='Entiers : numération', t='Méthodes', m=[], ecrire=[
  "M2. Écrire en chiffres « trois mille quarante et un unités et cinq centièmes » : étapes à ranger (couper au mot « mille », écrire la classe des mille, la classe des unités sur trois chiffres, la partie décimale au bon rang) ×1 — 6-101",
  "M5. « 3 milliards 40 millions » : que faire d'une classe vide ? l'écrire 000 (pièges : la sauter ; écrire un seul 0) (choix simple, 2 var.) ×1 — 6-103"],
  note="2 questions : une petite série vaut mieux qu'une série remplie."),
 dict(p=P1, g='Lire et écrire les nombres', r='Entiers : numération', t='Applications', m=[('8166ccbf', 3), ('d9c8ff67', 2), ('8d7edbde', 3), ('e76ab26f', 1), ('b7d28fdd', 2)], ecrire=[],
  note="11 questions : lire et écrire un décimal jusqu'à 999 999,999 (lettres ↔ chiffres, orthographe), zéros inutiles, grands nombres jusqu'aux milliards, nombre mystère. e76ab26f est de CM2 et de 6e."),
 dict(p=P1, g=None, r='Nombres et calculs', t='Bilan', m=[('4d825d44', 1), ('4bcbbaae', 1), ('2c5bae8f', 1), ('67954fbb', 1), ('e831225e', 1), ('d7781eed', 1, [1, 3, 4]), ('8166ccbf', 1), ('d9c8ff67', 1), ('8d7edbde', 1), ('b7d28fdd', 1)], ecrire=[],
  note="10 de l'existant + les 5 neufs évaluables de la partie (C3, M1, M3, M2, M5) → 15. Notion = la branche : la partie couvre « Décimaux : numération » et « Entiers : numération »."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=None, r='droite graduée', t='Cours', m=[], ecrire=[
  "C5. Carte : demi-droite graduée (origine 0, unité reportée régulièrement, abscisse d'un point ; plus à droite = plus grand) — 6-108",
  "C6. Vrai ou faux, 3 var. : « plus un point est à droite, plus son abscisse est grande » (vrai) ; « un petit intervalle vaut toujours 0,1 » (faux) ; « entre 2 et 3 partagé en 10, chaque intervalle vaut 0,1 » (vrai) ×2 — 6-108"],
  note="1 carte + 2 questions."),
 dict(p=P2, g=None, r='droite graduée', t='Méthodes', m=[], ecrire=[
  "M6. Que vaut un petit intervalle ? l'écart entre deux nombres écrits divisé par le nombre d'intervalles (pièges : compter les traits ; toujours 0,1 ; l'écart lui-même) (choix simple, 2 var.) ×2 — 6-108",
  "M7. Placer 3,47 sur une droite graduée au dixième : que faire ? zoomer entre 3,4 et 3,5 et partager en 10 (pièges : le placer sur 3,4 ; sur 3,5 ; entre 3 et 4 au hasard) (choix simple) ×1 — 6-107"],
  note="3 questions, sans lire ni placer."),
 dict(p=P2, g=None, r='droite graduée', t='Applications', m=[('0ce253ea', 3), ('8adac6d1', 4), ('6dba93c8', 2)], ecrire=[],
  note="9 questions : placer (pas 0,1, 0,01, 1/4 ; graduations à déduire), repérer (7 variations), lire grâce à des zooms."),
 dict(p=P2, g='Comparer et ranger', r='ordre', t='Cours', m=[], ecrire=[
  "C7. Carte : comparer deux décimaux (parties entières d'abord, puis rang par rang depuis les dixièmes ; des zéros ajoutés à droite ne changent rien) — 6-109",
  "C8. Vrai ou faux, 3 var. : « 3,15 > 3,9 car 15 > 9 » (faux) ; « 2,5 = 2,50 » (vrai) ; « le nombre qui a le plus de chiffres est le plus grand » (faux) ×2 — 6-109"],
  note="1 carte + 2 questions, sur les deux erreurs classiques (partie décimale lue comme un entier, longueur du nombre)."),
 dict(p=P2, g='Comparer et ranger', r='ordre', t='Méthodes', m=[], ecrire=[
  "M8. Comparer 12,307 et 12,31 : étapes à ranger (parties entières égales, dixièmes égaux, centièmes 0 < 1, conclure) ×1 — 6-109",
  "M9. 4,7 ou 4,25 : quel raisonnement est juste ? 7 dixièmes > 2 dixièmes (pièges : 25 > 7 ; 4,25 a plus de chiffres) (choix simple, 2 var.) ×2 — 6-109"],
  note="3 questions."),
 dict(p=P2, g='Comparer et ranger', r='ordre', t='Applications', m=[('a1b46489', 5), ('92db5823', 3)], ecrire=[],
  note="8 questions : comparer (signe, vrai ou faux, zéros intercalés, 6 variations), ranger dans les deux sens."),
 dict(p=P2, g='Comparer et ranger', r='ordre', t='Problèmes', m=[], ecrire=[
  "P1. Classer en contexte, 3 var. : sauts en longueur (4,08 m, 4,8 m, 4,75 m) — qui gagne ? ; temps d'une course (12,35 s, 12,4 s…) — qui est premier ? ; prix au kilo — le moins cher ? (choix ou ranger) ×3 — 6-110"],
  note="3 questions : le BO demande de comparer et ranger « dans des situations »; aucun modèle publié ne le fait en contexte."),
 dict(p=P2, g='Arrondir et encadrer', r='Décimaux : numération', t='Cours', m=[], ecrire=[
  "C9. Carte : encadrer au dixième (3,4 < 3,47 < 3,5) ; l'arrondi est la borne la plus proche ; chiffre suivant 5 ou plus → borne du dessus ; entre deux décimaux on peut toujours en intercaler un — 6-111",
  "C10. Vrai ou faux, 3 var. : « l'arrondi au dixième de 5,96 est 5,10 » (faux, 6,0) ; « entre 3,4 et 3,5 il n'y a aucun nombre » (faux) ; « 3,4 < 3,47 < 3,5 est un encadrement au dixième » (vrai) ×3 — 6-111"],
  note="1 carte + 3 questions."),
 dict(p=P2, g='Arrondir et encadrer', r='Décimaux : numération', t='Méthodes', m=[], ecrire=[
  "M10. Pour arrondir 12,347 au dixième (à l'unité, au centième), quel chiffre regarder ? celui du rang juste après (pièges : celui du rang demandé ; le dernier chiffre) (choix simple, 3 var.) ×2 — 6-111",
  "M11. Intercaler un nombre entre 3,4 et 3,5 : que faire ? les écrire 3,40 et 3,50, puis prendre un nombre entre (pièges : « impossible, ils se suivent » ; ajouter 1 au dernier chiffre) (choix simple, 2 var.) ×1 — 6-202"],
  note="3 questions."),
 dict(p=P2, g='Arrondir et encadrer', r='Décimaux : numération', t='Applications', m=[('e75cb1a3', 4), ('030e3554', 2), ('2e982062', 3)], ecrire=[],
  note="9 questions : arrondir à l'unité, au dixième, au centième (dont 5,96 → 6,0 et une variation en contexte : cm, kg, €), encadrer à l'unité, au dixième, au centième, intercaler."),
 dict(p=P2, g=None, r='Décimaux : numération', t='Bilan', m=[('0ce253ea', 1), ('8adac6d1', 1), ('6dba93c8', 1), ('a1b46489', 1), ('92db5823', 1), ('e75cb1a3', 1), ('030e3554', 1), ('2e982062', 1)], ecrire=[],
  note="8 de l'existant + les 10 neufs évaluables de la partie (C6, M6, M7, C8, M8, M9, P1, C10, M10, M11) → 18."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["CM2"]).
PREPARATION = [
 dict(titre='Les nombres décimaux du CM2', m=[('25b269de', 2), ('bc2cc245', 1), ('4a2edffb', 1), ('fdf0418e', 1), ('e28629a0', 1)],
  note="6 questions de CM2 : unités, dixièmes, centièmes, millièmes ; lire et écrire ; repérer sur une demi-droite ; comparer ; arrondir à l'unité."),
]

ECARTES = {
 '9e3a862a': "labyrinthe du chiffre d'un rang (6e) : 4d825d44 fait la même chose en 20 s ; garder pour une autre série ?",
 '03c5df14': "placer un décimal (CM2) : 0ce253ea le fait en 6e",
 '8e1f6003': "valeur d'un chiffre (CM2) : 4d825d44",
 '5cc22ecd': "position décimale (CM2) : e831225e",
 'de29bf83': "ranger (CM2) : 92db5823",
 '6379fa20': "encadrer au centième (CM2) : 030e3554",
 '32724446': "encadrer au dixième (CM2) : 030e3554",
 'a733232c': "intercaler (CM2) : 2e982062",
 '36991abb': "arrondir un quotient, π (6-112) : point du ch. 5",
 '7deff4e0': "ordre de grandeur (6-119) : point du ch. 2",
 'forme fractionnaire (6-106, 6-105)': "points du ch. 8",
}

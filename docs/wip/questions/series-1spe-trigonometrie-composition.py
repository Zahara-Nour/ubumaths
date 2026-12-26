# Découpage et composition des séries de « Prolonger la notion d'angle : la trigonométrie » (1re spé)
# m = (id8, quantité) ; « ecrire » = modèles à écrire (lettre du lot, ce qu'il demande, point) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
P1, P2 = 'Le cercle trigonométrique', 'Cosinus et sinus'
CR, CS, AA, FT = 'cercle et radians', "cosinus et sinus d'un réel", 'angles associés', 'Fonctions trigonométriques'
S = [
 dict(p=P1, g="Radians et longueur d'arc", r=CR, t='Cours', m=[('aae5c0fc', 3)], ecrire=[
  "A1 · Radian : un angle au centre de 1 rad intercepte un arc de longueur le rayon ; π rad = 180° ; sur le cercle trigonométrique, l'arc de x rad mesure x (choix, 3 var.) — 1SPE-409",
  "A2 · Carte : cercle trigonométrique (rayon 1, sens direct, longueur 2π), radian, longueur d'arc — 1SPE-303"],
  note="~6 questions. aae5c0fc (rayon et longueur ; sens direct ; point associé à un multiple de π/2) ×3."),
 dict(p=P1, g="Radians et longueur d'arc", r=CR, t='Méthodes', m=[], ecrire=[
  "B1 · Convertir : quelle opération ? degrés → radians : multiplier par π/180 ; radians → degrés : remplacer π par 180 ; pièges 180/π, oubli de π (choix, 4 var.) — 1SPE-409",
  "B2 · Longueur d'un arc d'angle donné en degrés sur un cercle de rayon r : étapes à ranger (convertir en radians, ℓ = r × θ, calculer) — 1SPE-408"],
  note="Aucun modèle aujourd'hui : ~4 questions."),
 dict(p=P1, g="Radians et longueur d'arc", r=CR, t='Applications', m=[('4b3c1d88', 4), ('ac9b1868', 4)], ecrire=[],
  note="8 questions : conversions dans les deux sens, valeurs remarquables et autres (π/12, 5π/12…) ; longueur d'arc lue sur le cercle, entre deux points, réel atteint après un arc donné, quarts de tour. Rien à écrire."),
 dict(p=P1, g="Radians et longueur d'arc", r=CR, t='Algorithmes', m=[('4b607cdd', 3)], ecrire=[],
  note="3 questions : Archimède en Python (faire tourner, compléter), le seul exemple d'algorithme du BO. Hors bilan. Rien à écrire."),
 dict(p=P1, g="Image d'un réel sur le cercle", r=CR, t='Cours', m=[], ecrire=[
  "C1 · Enroulement : x et x + 2kπ ont la même image ; images de π, π/2, −π/2 ; mesure principale dans ]−π ; π] (choix, 3 var.) — 1SPE-304",
  "C2 · Carte : enroulement de la droite, image d'un réel, même point à 2π près — 1SPE-304"],
  note="Aucun modèle de cours aujourd'hui : ~4 questions (C1 ×3, carte ×1)."),
 dict(p=P1, g="Image d'un réel sur le cercle", r=CR, t='Méthodes', m=[], ecrire=[
  "D1 · Placer l'image de 17π/6 : étapes à ranger (retirer les tours : 17π/6 = 2π + 5π/6 ; 5π/6 = π − π/6 ; partir de I, sens direct ; placer) (2 var.) — 1SPE-306",
  "D2 · Deux réels ont-ils la même image ? Calculer leur différence et regarder si c'est un multiple de 2π (choix de la démarche, pièges : comparer les numérateurs, multiple de π) (3 var.) — 1SPE-304"],
  note="Aucun modèle aujourd'hui : ~4 questions."),
 dict(p=P1, g="Image d'un réel sur le cercle", r=CR, t='Applications', m=[('558c31a7', 2), ('aad6c700', 3), ('f7194c9d', 3), ('6a461989', 2)], ecrire=[],
  note="10 questions, quatre gestes : placer un point (et −x ou π − x), lire le réel d'un point, ramener dans ]−π ; π], ramener dans [0 ; 2π[. Rien à écrire."),
 dict(p=P1, g=None, r=CR, t='Bilan', m=[('aae5c0fc', 1), ('4b3c1d88', 1), ('ac9b1868', 1), ('558c31a7', 1), ('aad6c700', 1), ('f7194c9d', 1), ('6a461989', 1)], ecrire=[],
  note="7 de l'existant + les 4 neufs évaluables à choix (A1, B1, C1, D2) → ~11. Sans Archimède ni les cartes."),
 dict(p=P2, g=None, r=CS, t='Cours', m=[('5a89b292', 3)], ecrire=[
  "E1 · Définition : cos x abscisse, sin x ordonnée du point image ; −1 ⩽ cos x ⩽ 1 ; cos²x + sin²x = 1 (choix, 3 var.) — 1SPE-305",
  "E2 · Lien avec le triangle rectangle : pour x dans ]0 ; π/2[, dans le triangle OHM, cos x = OH/OM = côté adjacent / hypoténuse (choix, 2 var.) — 1SPE-305",
  "E3 · Signe de cos x et de sin x selon le quart de cercle où est le point (choix, 4 var.) — 1SPE-305",
  "E4 · Carte : cos et sin d'un réel, valeurs remarquables (tableau 0, π/6, π/4, π/3, π/2) — 1SPE-410"],
  note="~10 questions. 5a89b292 (valeurs exactes de cos et sin de 0, π/6, π/4, π/3, π/2) va en Cours : c'est un « à savoir » du BO (410)."),
 dict(p=P2, g=None, r=CS, t='Applications', m=[('ee4e2ac6', 4), ('7dba5a1d', 3)], ecrire=[
  "F1 · Cosinus et sinus des réels repérés sur les axes (π, −π/2, 3π/2, 5π, −3π…) lus sur le cercle (case, 4 var.) — 1SPE-410"],
  note="~9 questions : cos x connaissant sin x et l'intervalle (signe lu sur le cercle), et l'inverse ; F1 ×2."),
 dict(p=P2, g=None, r=CS, t='Démonstrations', m=[('66ecbb33', 4), ('0931c87e', 4)], ecrire=[],
  note="8 questions : les deux démonstrations du BO (π/4, π/3), chacune entière (4 étapes). Hors bilan. Rien à écrire."),
 dict(p=P2, g=None, r=AA, t='Cours', m=[], ecrire=[
  "G1 · Symétries du cercle : l'image de −x est la symétrique par rapport à l'axe des abscisses ; π − x, par rapport à l'axe des ordonnées ; π + x, par rapport à O (choix, 3 var.) — 1SPE-307",
  "G2 · Carte : les angles associés sur le cercle, cos et sin de −x, π − x, π + x (valeurs numériques) — 1SPE-307"],
  note="Aucun modèle de cours aujourd'hui : ~4 questions."),
 dict(p=P2, g=None, r=AA, t='Méthodes', m=[], ecrire=[
  "H1 · Pour calculer cos(5π/6) : quel réel remarquable et quelle symétrie ? (5π/6 = π − π/6, symétrie d'axe des ordonnées, le cosinus change de signe) (choix, 4 var.) — 1SPE-307",
  "H2 · Calculer cos(−2π/3) et sin(−2π/3) : étapes à ranger (placer le point, repérer le réel remarquable associé, lire les signes, conclure) — 1SPE-307"],
  note="Aucun modèle aujourd'hui : ~4 questions. Lecture sur le cercle seulement, valeurs numériques (l1s-3)."),
 dict(p=P2, g=None, r=AA, t='Applications', m=[('679a2e3e', 5)], ecrire=[],
  note="5 questions : cos et sin exacts de réels associés (5π/6, 7π/6, −2π/3, 11π/4…), les 5 variations. Rien à écrire (pas de minimum)."),
 dict(p=P2, g='Trigonométrie en situation', r=FT, t='Problèmes', m=[], ecrire=[
  "J1 · Roue de vélo de rayon r : distance parcourue en n tours, puis pour un angle donné en radians (case, 3 var.) — 1SPE-408",
  "J2 · Arc sur la Terre : deux villes du même méridien, latitudes en degrés, distance le long du méridien (R = 6 400 km) (case, 2 var.) — 1SPE-409",
  "J3 · Aiguille d'horloge de longueur ℓ : angle balayé en radians en m minutes, longueur parcourue par la pointe (case, 3 var.) — 1SPE-409",
  "J4 · Grande roue de rayon R, axe à hauteur R : hauteur de la nacelle repérée par un angle remarquable, h = R + R sin θ (case, 3 var.) — 1SPE-305"],
  note="Aucun modèle aujourd'hui : 4 à écrire, ~6 questions (validation 1, Q3)."),
 dict(p=P2, g=None, r=FT, t='Bilan', m=[('5a89b292', 1), ('ee4e2ac6', 1), ('7dba5a1d', 1), ('679a2e3e', 1)], ecrire=[],
  note="4 de l'existant + les 10 neufs évaluables à choix ou à case (E1, E2, E3, F1, G1, H1, J1–J4) → ~14. Ni démonstration, ni carte."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["2", "3", "6"]).
PREPARATION = [
 dict(titre='Cosinus et sinus dans un triangle rectangle', m=[('dbd5debf', 2), ('1e018c93', 1), ('57c73be1', 2), ('b30c4428', 2)],
  note="7 questions : écrire cos, sin, tan d'un angle (3e) ; quel calcul donne la longueur (3e) ; calculer une longueur ou un angle (3e) ; longueur exacte avec un angle remarquable (2de, prépare les valeurs remarquables)."),
 dict(titre='Périmètre du cercle et arcs', m=[('ccb4f5e5', 2), ('cfb4c692', 2), ('4343af4c', 1), ('8ac28cf5', 1)],
  note="6 questions : formule du périmètre (rayon, diamètre), le calculer, π périmètre d'un cercle de diamètre 1, périmètre d'une portion de disque (prépare la longueur d'arc). Modèles de 6e."),
]

ECARTES = {
 '174e202b': "angles associés, simplification littérale : hors l1s-3 (D17, 2026-10-29), brouillon en attente",
 'dc4b8d08': "angles associés, somme littérale : idem",
}

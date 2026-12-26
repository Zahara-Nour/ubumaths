# Automatismes du lycée, évolutions et variations : les fiches (phase 0)

> Copie des fiches de la page à cocher (lien dans le [journal](automatismes-lycee-evolutions-progress.md) § 4).
> Relevé : [automatismes-lycee-evolutions-releve.md](automatismes-lycee-evolutions-releve.md). Structure tranchée
> (§ 3) : renvois 2-366 (sept listes), 2-368 et 2-478 (six listes de 1re et Tle), aucun point ⚙.

Chaque variation : ses `testSpecs`, trois erreurs prévues par case (écriture ordinaire) et un coup de pouce.

## Modèles neufs

### N1 — Reconnaître les calculs d'une valeur finale ou initiale

- Proposé : Nouveau modèle de Seconde, 4 variations.
- Modèle : Nouveau : « Reconnaître les calculs d'une évolution en pourcentage », niveau suivant du nœud · point : 2-377 Exploiter la relation entre deux valeurs successives et leur taux d'évolution (nœud « variations en pourcentage »).
- Chez eux : E02-2 : écrire le calcul du prix après une baisse sans l'effectuer (P × 0,85, P × (1 − 15/100), P × 85/100 justes). E02-5, E02-6 : même chose pour retrouver le prix avant (X ÷ 0,9, X × 100/90 justes ; X × 1,1 ou X − 10 % de X faux).
- Chez nous : c4372fd8 et 1c443c35 (2-377) demandent toujours la valeur ; aucun modèle ne fait reconnaître l'écriture. Case choix à plusieurs bonnes réponses : cocher toutes les écritures justes (comme N2 du bloc des proportions). Erreurs prévues : le taux seul (P × 0,15) ; le mauvais sens (P × 1,15) ; pour l'initiale, l'évolution contraire appliquée (X × 1,1) ou réappliquée (X × 0,9).
- Variations :
  1. Valeur finale après une baisse de t % (2 à 70), P de 104 à 299 : cocher les écritures justes parmi cinq (P × 0,85 ; P × (1 − 15/100) ; P × 85/100 ; deux fausses tirées)
  2. Même chose après une hausse (P × 1,15 ; P × (1 + 15/100) ; P × 115/100)
  3. Valeur initiale avant une baisse : X ÷ 0,9 ; X × 100/90 ; X ÷ (1 − 10/100) justes ; X × 1,1, X × 0,9, X + X × 10/100 fausses
  4. Valeur initiale avant une hausse : X ÷ 1,2 ; X × 100/120 justes ; X × 0,8, X − X × 20/100 (le piège qui attire), X × 1,2 fausses
- Réponse : Case choix, plusieurs bonnes réponses.

### N2 — Reconnaître le calcul de deux évolutions successives

- Proposé : Nouveau modèle de Seconde, 2 variations.
- Modèle : Nouveau : « Reconnaître le calcul de deux évolutions successives », niveau suivant du nœud · point : 2-378 Calculer le taux d'évolution global à partir des taux successifs (nœud « évolutions successives et réciproque »).
- Chez eux : E02-3 : deux hausses de 20 % : P × 1,2² juste, P × (1 + 0,2²) et P × 1,4 faux. E04-3 : choisir parmi quatre produits de coefficients celui qui traduit l'énoncé.
- Chez nous : 36abc642 et 8b59ca4b (2-378) font calculer le coefficient global ; aucun ne fait reconnaître l'écriture. Erreurs prévues : taux additionnés (P × 1,4) ; taux élevé au carré (P × (1 + 0,2²)) ; coefficient du mauvais sens.
- Variations :
  1. Deux hausses (ou deux baisses) du même taux t (10, 20, 25, 30, 40, 50) : cocher les écritures justes (P × 1,2² ; P × 1,2 × 1,2 ; P × 1,44 ; fausses P × 1,4, P × (1 + 0,2²), P × 0,2²)
  2. Hausse de a % puis baisse de b % (ou l'inverse) : cocher les produits justes parmi 1,3 × 0,8 ; 0,7 × 1,2 ; 1,3 × 1,2 ; 0,3 × 0,2 et la valeur du produit
- Réponse : Case choix, plusieurs bonnes réponses.

### N3 — Plus haut, égal ou plus bas qu'au départ, sans calcul

- Proposé : Nouveau modèle de Seconde, 3 variations.
- Modèle : Nouveau : « Deux évolutions : plus haut, égal ou plus bas ? », niveau suivant du nœud · point : 2-378 (nœud « évolutions successives et réciproque »).
- Chez eux : E04-4 : « un prix diminue de 20 % puis augmente de 22 % » (le réciproque de − 20 %, + 25 %, est rappelé) : le prix final est inférieur, égal, supérieur, ou on ne peut pas savoir ? Et + t % puis − t % : toujours plus bas.
- Chez nous : Nos modèles calculent toujours le taux global ; aucun ne fait juger le sens sans calcul. Le cas « égal » est vraiment tiré (t = 25 après − 20 %). Erreurs prévues : « + t puis − t revient au départ » ; second taux comparé au premier au lieu du réciproque ; « on ne peut pas savoir sans le prix ».
- Variations :
  1. Hausse de t % puis baisse de t % (ou l'inverse), t de 10 à 90
  2. Baisse de 20 % puis hausse de t % (20 à 30), ou hausse de 25 % puis baisse de t % (15 à 25), réciproque rappelé dans l'énoncé
  3. Même chose sans le rappel, pour les couples à connaître : − 50 % / + 100 %, − 20 % / + 25 %, second taux tiré autour du réciproque
- Réponse : Case choix (quatre propositions, ordre fixe).

## Variations de modèles publiés

### P1 — Coefficient d'une hausse de 200 à 400 %

- Proposé : 1 variation de ccb51039.
- Modèle : ccb51039 Augmentation et coefficient multiplicateur (7 var.) · point : 4-057, 3-036 (inchangés).
- Chez eux : E01-1, troisième cas : « augmenter de 300 % revient à multiplier par … » (taux de 100 à 400 %).
- Chez nous : ccb51039 v6 va jusqu'à 190 % : le coefficient reste sous 2. Erreurs prévues : 3 pour + 300 % (le 1 oublié) ; 1,3 (virgule déplacée) ; 0,3.
- Variations :
  1. Augmenter une quantité de t % (200, 250, 300, 350, 400), c'est la multiplier par ?
- Réponse : Case nombre.

### P2 — Petits taux sur de grands nombres

- Proposé : 1 variation de c4372fd8.
- Modèle : c4372fd8 Appliquer une évolution en pourcentage (2 var.) · point : 2-377 (inchangé).
- Chez eux : E02-1 : une voiture de 10 000 à 20 000 € augmente ou baisse de 1 à 5 % ; calcul de tête par 1 %.
- Chez nous : c4372fd8 (2-377) tire 5 à 75 % sur 20 à 300 €. Erreurs prévues : t € retirés au lieu de t % ; 1 % pris pour 10 % ; mauvais sens.
- Variations :
  1. Une voiture à V € (10 000 à 20 000, multiple de 500) augmente ou baisse de t % (1 à 5) : nouveau prix
- Réponse : Case nombre, unité après la case.

### P3 — Valeur initiale hors des prix

- Proposé : 1 variation de 1c443c35.
- Modèle : 1c443c35 Retrouver la valeur initiale avant une évolution (2 var.) · point : 2-377 (inchangé).
- Chez eux : E02-7 : neuf situations (visiteurs d'un musée, licenciés d'un club, kWh, habitants…), hausse ou baisse de 20, 25, 50 %, valeurs choisies pour le calcul de tête.
- Chez nous : 1c443c35 (2-377) ne parle que de prix. Erreurs prévues : évolution contraire appliquée (480 × 0,8 au lieu de 480 ÷ 1,2) ; évolution réappliquée ; t % retirés de la valeur finale.
- Variations :
  1. Effectif ou consommation après une hausse ou une baisse de 20, 25 ou 50 % : valeur avant (ronde)
- Réponse : Case nombre, unité après la case.

### P4 — Taux d'une évolution dite en mots ; taux signé d'un coefficient

- Proposé : 2 variations de 60fbf773.
- Modèle : 60fbf773 Calculer un taux d'évolution entre deux valeurs (4 var.) · point : 2-367 (inchangé).
- Chez eux : E03-3 : « le prix a doublé (triplé, été divisé par 2, par 4) : de quel % ? » → + 100 %, + 200 %, − 50 %, − 75 %. E01-2 : « le taux associé au coefficient 0,85 est … » (− 15 %), hausse et baisse mêlées.
- Chez nous : 60fbf773 (2-367) donne toujours deux valeurs ; 2562438e et e05bb79b disent le sens dans l'énoncé. Erreurs prévues : « doublé = + 200 % » ; « divisé par 4 = − 25 % » ; 0,85 → − 85 %.
- Variations :
  1. « Le prix a doublé (triplé, quadruplé, été divisé par 2, 4, 5, 10) » : taux d'évolution en %, signe compris
  2. « Une grandeur est multipliée par c » (0,05 à 3, hausse ou baisse tirée) : son taux d'évolution, signe compris
- Réponse : Case nombre avec %, signe exigé pour une baisse.

### P5 — Deux baisses successives

- Proposé : 1 variation de 36abc642.
- Modèle : 36abc642 Composer deux évolutions successives (4 var.) · point : 2-378 (inchangé).
- Chez eux : E04-2 : deux baisses (ou hausses) successives du même taux. E04-1 : p₁ puis p₂, piège de la somme.
- Chez nous : 36abc642 (2-378) a « + puis − », « − puis + », « + puis + » : il manque « − puis − ». Erreurs prévues : − 40 % (somme) ; − 20 % ; 0,64 donné pour le taux.
- Variations :
  1. Une grandeur diminue de a % puis de b % (5 à 50) : coefficient global, puis taux global
- Réponse : Deux cases nombre (comme v1 à v3).

### P6 — Coefficient réciproque en fraction irréductible

- Proposé : 1 variation de 7a763528.
- Modèle : 7a763528 Coefficient multiplicateur réciproque (2 var.) · point : 2-478 (inchangé).
- Chez eux : E05-4 : après + 15 %, par quoi multiplier pour revenir au départ ? 20/23, fraction irréductible exigée (taux 5, 15, 35, 45, 55, 65, 85, 95).
- Chez nous : 7a763528 (2-478) ne tire que des coefficients à inverse décimal (1,25, 1,6, 2…). Erreurs prévues : 23/20 (non inversé) ; 1/0,15 ; 20/17 (sens contraire).
- Variations :
  1. Une grandeur est multipliée par 1,15 (ou 0,85, 1,35, 0,65…) : coefficient réciproque en fraction irréductible
- Réponse : Case nombre, fraction irréductible exigée.

## Idées laissées

### R — Déjà couvert, ou ailleurs

- Proposé : Rien.
- Modèle : — · point : —.
- Chez eux : E01-3 (P₁ → P₂ : multiplié par ?) : d727be44, ccb51039 v4. E03-1, E03-2 (taux entre deux valeurs, piège du dénominateur) : 60fbf773. E04-1 (p₁ puis p₂) : 36abc642. E05-1 (réciproque quelconque) : bbd511cb v3. E05-2 (+ 300 % ↔ − 75 %) : bbd511cb v1, v2. E05-3, E05-6 (1/1,35 ; 0,8 ↔ 1,25) : 7a763528, bbd511cb.
- Chez nous : E02-4 (club : N(n+1) = 0,97 × N(n)) relève des suites de 1re, hors des lignes du bloc ; b6753dff (1SPE-217) porte déjà l'idée.
- Réponse : —.

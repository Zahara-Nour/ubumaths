# Relevé — automatismes du lycée, bloc « calcul numérique et algébrique »

> Chantier `automatismes-lycee-calcul` ([journal](automatismes-lycee-calcul-progress.md)). Relevé du 2026-11-30 :
> prod en lecture seule (MCP) et rubrique « Calcul numérique et algébrique » des automatismes de 1re de l'autre
> plateforme (127 exercices, codes `1A-C01` à `1A-C15`, lus dans la copie locale ; idées seulement).
> BO : `src/lib/server/programmes/transcriptions/2.md` et `1_SPE.md`, § Automatismes.

Verdicts proposés (à trancher en phase 0) : ✅ couvert · 🔗 **renvoi à ajouter** vers un point antérieur existant ·
🟡 variations d'un modèle publié · ❌ modèle neuf · ⚙ point neuf (texte ou difficulté de lycée) · 🚀 hors programme
(pour aller plus loin).

## Constat d'ensemble

1. **Le programme de 2de a déjà, hors automatismes, les points du niveau lycée** que les listes d'automatismes
   n'utilisent pas : 2-260 (règles de calcul sur les puissances, 12 modèles), 2-270 (calculs avec puissances, 5),
   2-262 (expressions algébriques, fractionnaires, 11), 2-272 (écritures fractionnaires, 8), 2-264 (comparaison
   additive, 4), 2-425 (comparaison multiplicative, 1), 2-266 (inéquation ax + b > 0, 1). Les listes renvoient
   au collège (3-005, 3-052, 4-013…). Pour la 1re, ces points de 2de sont des **points antérieurs** : un renvoi
   suffit, sans point ⚙. Pour la liste de 2de, ce serait une auto-référence (précédent : décision C13).
2. La **double distributivité** (3-013, 4 modèles) n'est référencée par aucune liste, alors que la ligne
   « développer » la demande.
3. Les idées de l'autre plateforme sont souvent **plus fines** que nos modèles sur les réflexes (comparer à partir
   du signe d'une différence, égalités de la liste du BO une à une, estimations en puissances de 10) et sur les
   problèmes courts (fractions d'un reste, facture, électricité).

## Ligne par ligne

### L1 — Comparer deux nombres (différence ; quotient s'ils sont strictement positifs) — 2de, repris en 1re

- **Renvois** : 2-276, 2-277, 2-427, 2-428, 5-017.
- **Nos modèles** : `5ffcde13`, `52516a54`, `313ae1a2`, `1d25a492` (2 variations chacun) ; non référencés :
  `9660771f`, `3326ea25`, `51f08367`, `c7840c10` (2-264), `d8b9e814` (2-425).
- **Ailleurs** : C01-7, C01-8, C01-9 (déduire la comparaison du signe d'une différence ou d'un rapport :
  « a/b = 1,3 donc a … b ») ; C01-12 (comparer deux puissances par leur quotient : 0,3⁹ … 0,3¹⁰) ; C01-2, C01-4
  (ranger des écritures mixtes) ; C01-3 (comparer en notation scientifique) ; C01-1, C01-5, C01-6 (par les
  fonctions de référence : relève du bloc « fonctions »).
- **Proposé** : 🔗 2-264, 2-425 · 🟡 réflexes « signe de a − b », « a/b > 1 » · ❌ comparer deux puissances par
  le quotient, ranger des écritures mixtes.

### L2 — Opérations et comparaisons entre fractions simples — 2de

- **Renvois** : 4-013, 5-025, 6-133.
- **Nos modèles** : `a270c7aa` (4 var.), comparaisons de 5e et 6e ; non référencés : 2-272 (8 modèles, dont
  `46b95c39` « une fraction du reste »).
- **Ailleurs** : C02-2 (a / (b − p/q)), C02-5 (l'égalité vraie parmi 4, erreurs classiques), C02-6 à C02-9
  (priorités, entier − fraction), C04-4 (« le tiers d'un quart »), C01-10, C01-11 (comparer un calcul à 1),
  C15-1, C15-2, C15-3, C15-8 (problèmes : reste, crédit, partage, paiements égaux).
- **Proposé** : 🔗 2-272 · 🟡 `a270c7aa` (entier − fraction, a / (b − p/q)), `46b95c39` (paiements, partage) ·
  ❌ comparer un calcul de fractions à un nombre.

### L3 — Opérations sur les puissances — 2de

- **Renvois** : 3-005, 3-052 (8 modèles de 3e).
- **Non référencés** : 2-260 (12 modèles : bases cachées, puissance d'un produit, d'un quotient, signe…),
  2-270 (5 : écriture scientifique, préfixes).
- **Ailleurs** : C03-2, C03-12, C03-14 (règles, exposants négatifs) ; C03-3 à C03-9, C03-15, C03-16 (**exposant
  littéral** : (3ⁿ)², 2ⁿ + 2ⁿ, (−1)ⁿ⁺², 4ⁿ + 4ⁿ = 2¹³) ; C03-1 (10⁴/5² = … × 10²) ; C03-13 (pile de feuilles).
- **Proposé** : 🔗 2-260, 2-270 · ❌ exposant littéral (point à trancher : 2-260 si ses bornes l'admettent,
  sinon ⚙ de 1re, utile aux suites géométriques).

### L4 — Passer d'une écriture d'un nombre à une autre (décimale, fractionnaire, pourcentage) — 2de

- **Renvoi** : 6-106 (7 modèles de 6e) ; brouillon `23751c95` (niveau 2de, tagué 6-106), qui attend aussi l'idée
  « proportions de moins de 1 % » (`idees-ailleurs-repartition.md`, idées en attente).
- **Ailleurs** : C04-6, C04-11 (décimal ↔ %, jusqu'à 0,01 %), C04-9 (2,75 = 11/4 irréductible), C04-1, C04-2,
  C04-5 (sommes de fractions décimales), C04-10 (3 − 3/4 en décimal), C03-10 (écriture scientifique → décimale).
- **Proposé** : ⚙ 2de (même texte, difficulté de lycée : pourcentages < 1 %, décimaux > 1, écriture
  scientifique) portant `23751c95` complété.

### L5 — Estimer un ordre de grandeur — 2de

- **Renvoi** : 6-119 (`7deff4e0`, 6e). Non référencés : `ca1a1201`, `9f01ca57` (2-254, chiffres significatifs).
- **Ailleurs** (la rubrique la plus riche) : C05-1 (39 % de 4 926 ≈ 2 000), C05-2 (10²⁵ + 10⁻¹³), C05-3
  (101 × 99), C05-7 (puissance de 10 la plus proche), C05-8 (4 800 000 × 0,0031), C05-9, C05-10 (estimations
  de situations), C05-12 (« combien de fois plus » en puissance de 10), C05-4 (pourcentage de remise).
- **Proposé** : ⚙ 2de (ordre de grandeur en puissances de 10 et pourcentages, niveau lycée) · ❌ 3 à 4 modèles.

### L6 — S'assurer de la vraisemblance, de la cohérence d'un résultat — 2de

- **Renvoi** : aucun (jugé « transversal » au seed de 2de). Nos modèles : `eb5ecee6` (5-001), `ca1a1201` (2-254).
- **Ailleurs** : C05-11 (la calculatrice « oublie la virgule » : la placer), C05-5, C07-6 (unité vraisemblable).
- **Proposé** : à trancher — 🔗 5-001, ou ⚙ 2de, ou rester transversal.

### L7 — Conversions d'unités (longueurs, aires, volumes, contenances, durées, vitesses, masses) — 2de

- **Renvois** : CM1-068, 6-150, 5-051, CE2-052, 6-159, 4-052, CE2-047, 5-129 (nombreux modèles du primaire et du
  collège ; vitesses : `1dd4d0ea`, `6b44d220`).
- **Ailleurs** : C07-1, C07-2 (heures décimales ; chez nous `ee8d7130`), C07-3 (3 km en 12 min → km/h),
  C07-5 (aire d'un carré de côté 5 m, en dm²), C07-4 (J → kWh), C03-13, C15-5 (coût d'un appareil), C15-9
  (750 mL d'huile → kg).
- **Proposé** : ✅ dans l'ensemble · 🟡 `6b44d220` (vitesse en km/h depuis des minutes) · ❌ conversions
  composées (aire avec côté converti ; énergie et coût).

### L8 — Calcul littéral élémentaire (−(a + b), x/a = (1/a)x, 1/(1/a), (a/b) ÷ (c/d)…) — 2de

- **Renvois** : 3-011 (3 modèles), 2-489 (`36a37542`, 4 var.), 5-039. Non référencé : 2-262 (11 modèles).
- **Ailleurs** : C08-3 (16 réflexes, chacun une égalité de la liste du BO), C04-3 (« l'inverse du double de 7 »),
  C08-1 (« x, son triple et son carré »), C02-3 (1/4 − (3x + 2)/x en une fraction), C02-4 (1/R = 2 + 3/4),
  C03-11 (6x³ / (2/x⁴)), C08-6, C08-7 (deux lettres : −(3a + 5b)).
- **Proposé** : 🔗 2-262 · 🟡 `36a37542` (les égalités du BO manquantes : 0/a, ab/c, (a/b)/c, −(a − b)) ·
  ❌ traduire une phrase en expression (point à trancher).

### L9 et 1re — Développer, factoriser, réduire une expression algébrique simple — 2de et 1re

- **Renvois** : 3-016 (5), 3-058 (3), 4-022 (2), 4-070 (6), 5-039 (3). Non référencés : 3-013 (double
  distributivité, 4), 2-262 (`9c51a729`).
- **Ailleurs** : C09-1, C09-2, C09-4, C09-12 (au niveau de nos modèles) ; C09-3 ((ax + b)(cx + d)) ;
  C09-7 (−2(x − 3)² + 1 développé) ; C09-10 ((2x + 1)² − (x − 3)²) ; C09-11 ((ax + b)² − (ax + b)(cx + d)) ;
  C09-6 (reconnaître la forme factorisée d'un développé) ; C09-8 (21² − 20²) ; C09-5 (f(x + 3) pour f affine) ;
  C08-4, C08-5, C08-8, C08-9 (coefficients fractionnaires, deux lettres).
- **Proposé** : 🔗 3-013 · ⚙ 1re (même texte, difficulté de 1re : forme canonique développée, A² − B² de
  binômes, facteur commun non apparent) avec 3 à 4 modèles · 🚀 C09-6, C09-8.

### L10 — Résoudre x² = a, ax + b = cx + d, a/x = b, une inéquation du premier degré — 2de

- **Renvois** : 3-008 (`3806ee3d`, 5 var.), 4-025 (2), 3-014 (2), 2-269 (`9ed8c72e`), 2-280 (2). Non référencés :
  2-266 (`75439740`), 2-463 (`8bc8159f`, x² < k).
- **Ailleurs** : C10-1 (3x² − 27 = 0, racines non entières), C10-2 ((x + a)² = k), C10-7 (nombre de solutions),
  C10-8 (k(ax + b) = cx + d, solution fraction), C10-9, C10-10 (a/x = b, a + b/x = c), C10-11 à C10-14
  (solutions fractionnaires, intervalles), C10-15 (tester une solution), C10-16 (si 5x + 3 = 14, que vaut
  7x − 2 ?), C10-17 (seuil entier), C10-3 à C10-6 (x² < a, 1/x < a, √x < a : bloc « fonctions »).
- **Proposé** : 🔗 2-266 · 🟡 `3806ee3d` (nombre de solutions), `779ee55a` (solutions fractionnaires) ·
  ❌ a/x = b en réflexe (2-269) · 🚀 C10-16, C10-17, (x + a)² = k.

### L11 — Isoler une variable dans une égalité qui en comporte plusieurs — 2de

- **Renvois** : 2-273 (`ec690625`, 9 var.), 2-274 (`d7aa3f33`, 2 var.).
- **Ailleurs** : C11-1 (ax + by = c), C11-2 (a = b − cd, a = (b + c)/d…), C11-4 (Fahrenheit, taux de marge),
  C11-5 (v = √(aR), C = (1 + t)²), C11-3 (1/x + 2/y = 3/u).
- **Proposé** : 🟡 `ec690625` (Fahrenheit, carré et racine), `d7aa3f33` (plus de cas) · 🚀 C11-3.

### L12 — Application numérique d'une formule — 2de

- **Renvois** : 2-496 (⚙, `c1c9cfc3`, 6 var.), 5-035 (3).
- **Ailleurs** : C12-1 (valeurs fractionnaires), C12-2 (°C → °F), C12-3 (R = U²/P), C02-1 (programme sur deux
  nombres), C15-5 (coût électrique).
- **Proposé** : 🟡 `c1c9cfc3` (Fahrenheit, R = U²/P, valeurs fractionnaires).

### 1re — Déterminer les solutions d'une équation produit nul

- **Renvoi** : 2-267 (`bb3b8e76`, 6 var.).
- **Ailleurs** : C13-1 (produit des solutions), C13-2 (3x² − 5x + 2 = 2).
- **Proposé** : ✅ · 🟡 `bb3b8e76` (ax² + bx + c = c).

### 1re — Signe d'une expression du premier degré, d'une expression factorisée du second degré

- **Renvois** : 2-328 (`0f673c27`, `bba95c2d`), 2-329 (`0cecc7f2`), 2-330 (`f0163416`), 1SPE-251 (`afe51ac4`).
- **Ailleurs** : C14-1, C14-2 (tableaux), C14-4 (inéquation produit), C14-3, C14-5 (retrouver une fonction
  affine d'après son signe : toute réponse compatible acceptée).
- **Proposé** : ✅ · 🟡 retrouver une fonction affine d'après son signe (réponse non unique : vérifier que notre
  case sait la juger, sinon `outils-manquants.md`).

## Ce que leur format fait et pas le nôtre (à vérifier avant la phase 0)

- Réponse **non unique jugée par propriété** (C14-3, C14-5 : toute fonction affine qui a ce signe).
- Saisie d'un **symbole de comparaison** entre deux membres (C01) : chez nous, case choix `<`, `>`, `=`.
- Les deux versions saisie / QCM d'un même exercice : chez nous, la case choix (ADR 0033) ou la saisie, au choix
  du modèle.

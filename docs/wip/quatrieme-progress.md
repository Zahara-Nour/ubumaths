# Chantier `quatrieme` — modèles de chapitre de 4e

## Reprendre ici

_Mis à jour le 2026-12-18 : découpage validé, script de création remis à David._

- **État** : découpage en 15 chapitres validé (ordre, structure, titres recommandés) ; aucun modèle `4` en prod
  encore · **Prochaine action** : après le passage du script, relire en lecture seule (15 modèles, ordre, six
  sections chacun), noter les ids (§ Création en prod), puis proposer la répartition des points (validation 2) ·
  **En attente de David** : passer le script de création dans l'éditeur SQL de Supabase · **Pièges en cours** :
  aucun · **Worktree / branche** : aucun (journal sur `main`).

---

Skill `chapitres-niveau`, niveau `4` (clé de `src/lib/types/grades.ts`).

## Existant (prod, lecture seule, 2026-12-17)

Aucun modèle de chapitre `4`. Aucun fichier `scripts/series/chapitres/4-*.json`.

82 points `4` non archivés :

| Rubrique                                                | Points | Premier code |
| ------------------------------------------------------- | ------ | ------------ |
| Nombres et calculs › Opérations sur les relatifs (aut.) | 1      | 4-082        |
| Nombres et calculs › Opérations sur les relatifs        | 5      | 4-001        |
| Nombres et calculs › Nombres rationnels                 | 11     | 4-005        |
| Nombres et calculs › Puissances                         | 4      | 4-015        |
| Nombres et calculs › Racine carrée                      | 2      | 4-019        |
| Nombres et calculs › Calcul littéral et algébrique      | 9      | 4-021        |
| Espace et géométrie › Représentation de l'espace        | 4      | 4-027        |
| Espace et géométrie › Parallélogrammes et translations  | 3      | 4-030        |
| Espace et géométrie › Triangles                         | 7      | 4-033        |
| Données et probabilités › Statistiques                  | 9      | 4-039        |
| Données et probabilités › Probabilités                  | 7      | 4-046        |
| Proportionnalité, fonctions › Proportionnalité          | 9      | 4-052        |
| Proportionnalité, fonctions › Fonctions                 | 6      | 4-060        |
| La pensée informatique (transversale)                   | 5      | 4-065        |

Le BO (`src/lib/server/programmes/transcriptions/cycle-4/4-*.md`) ne donne ni durées ni ordre. Liens qu'il
indique : la racine carrée naît de l'aire d'un carré (prolongement) ; la droite des milieux et le théorème de
Varignon (parallélogramme) ; l'enchaînement d'opérations est lu « dans un programme de calcul ».

Le journal de 3e (`troisieme-progress.md`, « Préparations à revoir ») attend des Cours de 4e : programmes de
calcul, moyenne et médiane, équations, Pythagore, racine carrée, volumes. Les séries de 4e les fourniront.

## Découpage validé (2026-12-18)

Ordre, structure et titres recommandés (le premier de chaque ligne) validés par David (« je valide »).

| #   | Période       | Titres proposés (1er = recommandé)                                                                                                   | Contenu du BO                                                        | Sem. |
| --- | ------------- | ------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------- | ---- |
| 1   | Sept.         | Prévoir le signe : multiplier et diviser les relatifs · Calculer avec les signes : les nombres relatifs                              | Opérations sur les relatifs (+ automatisme), vocabulaire des calculs | 2,5  |
| 2   | Sept. – oct.  | Prendre une part d'une part : multiplier des fractions · Calculer avec des quotients : les nombres rationnels                        | Rationnels : simplifier, rationnel, opposé, produit, fraction de     | 2,5  |
| 3   | Oct.          | Faire glisser une figure : la translation · Déplacer sans tourner : translations et parallélogrammes                                 | Parallélogrammes et translations                                     | 2    |
| 4   | Nov.          | Diviser par une fraction : l'inverse · Calculer avec toutes les fractions : division et expressions                                  | Rationnels : inverse, division, expressions, problèmes               | 2    |
| 5   | Nov.          | Abréger un produit répété : les puissances · Écrire les produits répétés : les puissances                                            | Puissances                                                           | 2    |
| 6   | Déc.          | Suivre et remonter un calcul : les programmes de calcul · Relier deux grandeurs : programmes de calcul et formules                   | Fonctions (programmes de calcul, dépendance)                         | 2    |
| 7   | Janv.         | Calculer une longueur dans un triangle rectangle : le théorème de Pythagore · Prouver un angle droit : Pythagore et la racine carrée | Triangles (Pythagore, réciproque, contraposée) + Racine carrée       | 3    |
| 8   | Janv. – févr. | Transformer une expression : développer et factoriser · Prouver avec des lettres : le calcul littéral                                | Calcul littéral (formules, distributivité, démonstrations)           | 2,5  |
| 9   | Févr.         | Comparer des séries : moyenne, médiane, étendue · Résumer des données : les indicateurs statistiques                                 | Statistiques                                                         | 2    |
| 10  | Mars          | Trouver l'inconnue : les équations du premier degré · Mettre un problème en équation : les équations                                 | Calcul littéral (équations, mise en équation, conjectures)           | 2,5  |
| 11  | Mars          | Démontrer avec les milieux : droite des milieux et cercle circonscrit · Raisonner dans un triangle : milieux et triangle rectangle   | Triangles (droite des milieux, cercle circonscrit, rectangles)       | 2    |
| 12  | Avr.          | Comparer par un rapport : ratios et grandeurs quotients · Partager équitablement : rapports et proportionnalité                      | Proportionnalité (grandeurs quotients, ratios, 4e proport., partage) | 2    |
| 13  | Avr. – mai    | Faire évoluer une quantité : les pourcentages · Augmenter et diminuer : le coefficient multiplicateur                                | Proportionnalité (pourcentages, coefficient multiplicateur)          | 2    |
| 14  | Mai           | Calculer ses chances : les probabilités · Décrire le hasard : évènements et probabilités                                             | Probabilités                                                         | 2    |
| 15  | Mai – juin    | Construire en pointe : pyramides et cônes · Remplir une pointe : volumes de la pyramide et du cône                                   | Représentation de l'espace                                           | 2    |

Total 33 semaines ; juin : révisions. Tous neufs.

Raisons de l'ordre :

- relatifs d'abord : le signe d'un produit sert aux rationnels (opposé, produit), aux puissances ((−3)², −3²) et
  au calcul littéral ;
- multiplier les fractions (ch. 2) avant l'inverse et la division (ch. 4) : diviser, c'est multiplier par l'inverse ;
- puissances (ch. 5) avant Pythagore (ch. 7) : carrés ; et avant le calcul littéral (x × x = x², 3x × 2x = 6x²) ;
- programmes de calcul (ch. 6) avant le calcul littéral (ch. 8) : appliquer un programme à x donne l'expression
  à développer ; et avant les équations (ch. 10) : remonter un programme, c'est résoudre ax + b = c ;
- développer (ch. 8) avant les équations (ch. 10) : ax + b = cx + d avec parenthèses ;
- Pythagore (ch. 7) avant la droite des milieux et le cercle circonscrit (ch. 11) : deux autres façons de
  reconnaître un triangle rectangle, et les rectangles sans équerre (corde 3-4-5 ou diagonales) ;
- ratios (ch. 12) avant les pourcentages (ch. 13) : le coefficient multiplicateur est un rapport ;
- statistiques (ch. 9) avant les probabilités (ch. 14) : fréquences et distributions fréquentielles ;
- espace en dernier (ch. 15) : volume de la pyramide et du cône = fraction (1/3), carré (r²), et hauteur
  calculée par Pythagore ;
- géométrie et données intercalées entre les chapitres de nombres (ch. 3, 7, 9, 11, 14, 15).

## Choix de structure (validés)

- Nombres rationnels (11 points) coupé en deux : multiplier (ch. 2), diviser par l'inverse (ch. 4), comme le
  produit puis la division dans le BO.
- Calcul littéral (9 points) coupé en deux : transformer (ch. 8), résoudre (ch. 10), comme en 3e.
- Triangles (7 points) coupé en deux : Pythagore (ch. 7), droite des milieux et cercle circonscrit (ch. 11).
- Proportionnalité (9 points) coupé en deux : rapports et partages (ch. 12), pourcentages (ch. 13).
- Réunion : Racine carrée + Pythagore (ch. 7) : en 4e, la racine carrée sert d'abord à calculer une longueur par
  Pythagore (« le côté d'un carré d'aire 20 », c² = 20). Autre choix écarté : la racine carrée au ch. 5, avec
  les carrés des puissances.
- Pensée informatique : pas de chapitre, points répartis (validation 2). Automatisme 4-082 (somme des opposés)
  → ch. 1.

## Création en prod

Script (une transaction) remis à David le 2026-12-18 : 15 modèles `draft`, `grades = {4}`, ordre porté par
`created_at` (2026-12-18 21:00:01 → 21:00:15 UTC), six sections chacun. En attente de passage.

# Chantier `series-seconde-reference` — séries « Je vérifie que j'ai compris », Fonctions de référence (2de)

## Reprendre ici

_Mis à jour le 2026-12-15. Chantier clos, journal archivé._

- **État** : 17 modèles neufs publiés, 31 publiés complétés ; 29 séries du chapitre (28 + 1 de Préparation)
  enregistrées et rattachées au modèle de chapitre (`2-fonctions-de-reference.json`) ; Préparations de 1re spé
  (« Fonction carré ») et de Tle spé (« Fonctions de référence ») ouvertes par des Cours du chantier · **Prochaine
  action** : aucune (chapitre suivant : `/series-chapitre 2`, ch. 11) · **En attente de David** : rien · **Pièges en
  cours** : modèle de chapitre en `draft`, lié à aucune classe (publié et lié par David avec les autres) ; V294 au
  registre · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Se faire un répertoire de courbes : les fonctions de référence »**,
  `aef53772-76b8-44d2-a2a4-0bd695ced66c`, grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée.
- 34 points reliés (ADR 0055) : définitions et courbes 2-333 (valeur absolue), 2-334 (carré), 2-335 (inverse) ; signe
  2-329, 2-475, 2-476 ; variations 2-354, 2-355 ; f(x) = k et f(x) < k, graphiquement et algébriquement, pour la valeur
  absolue (2-340, 458, 459, 460), le carré (2-341, 461, 462, 463), l'inverse (2-342, 464, 465, 466), la racine carrée
  (2-343, 467, 468, 469) et le cube (2-344, 470, 471, 472) ; comparer f(a) et f(b) 2-356 (numériquement), 2-477
  (graphiquement) ; **démonstrations** 2-358 (y = x et y = x²), 2-359 (variations du carré), 2-360 (variations de
  l'inverse) ; **approfondissement** 2-363 (relier les courbes de la racine carrée et du carré).
- Rangement : chaque fonction est une notion de « Fonctions » (« Fonction carré », « Fonction inverse », « Fonction
  valeur absolue », « Fonction racine carrée », « Fonction cube »), avec ses sous-notions (définition et courbe,
  variations, « x² = k, x² < k »…) ; 2-329, 2-476 sur « Généralités › signe » ; 2-356, 2-477 sur « Généralités ›
  variations ».
- BO : pas de point « définition et courbe » pour la racine carrée ni pour le cube (seulement leurs équations et
  inéquations) ; « Fonctions valeur absolue, carré : signe et variations » ; « l'étude de chaque fonction de référence
  intervient au moment le plus opportun ».

## Inventaire (prod, publiés, 2026-12-15)

~60 modèles lus (nœuds des cinq fonctions, tous niveaux ; « Généralités › signe » et « variations » ; titres « carré »,
« inverse », « racine », « cube », « valeur absolue »), 62 exportés et lus variation par variation (scratchpad).
En 2de, **un ou plusieurs modèles par point** (f(x) = k et f(x) < k compris, les trois démonstrations et
l'approfondissement) ; **aucun Cours ni aucune Méthode** sur les fonctions de référence, à aucun niveau ; aucun modèle
sur les courbes de la racine carrée et du cube ; aucun problème de modélisation.

Écartés : 419887ff, b0ef6947 (« Division (2) », 1/x = k écrit « b/x = a » en ligne) et 62b99aa7 (« abs(x) = a ») :
anciens, remplacés par deux modèles neufs ; ac9579d6, 0d18da49, 3cf9da89 (x² = a, déjà au ch. 7) ; les modèles de
« Valeur absolue › définition et distance » (ch. 1) ; 4f887f53 v6 (affine, prise au ch. 8) ; 04f3fc54 (Tle comp.,
exponentielle et logarithme) ; b34c8c9b, a6fa11c8 (Tle techno, asymptotes et limites).

Publiés retenus **sans erreur prévue** sur une case d'écriture (compte lu dans les fichiers exportés, à confirmer par
`question:specs` en phase 0) : `602bd8d7` (v1, v2), `a1cd5403` (v0 à v2), `71c7933f` (v2), `a3f25691` (v0),
`d28706b9` (v0), `9c4f6b4f`, `08c059b8` (v0, v1), `37f39db3` (v0, v1), `8bc8159f`, `1048e462` (v1, v2), `b0a94f05`
(v0), `60207cfd`, `2d4c0b35`, `214f91c0`, `b44e582b` (v2), `23908ef7` (v1), `752c6c5e` (v0 à v2), `b807cc6c`,
`cbf00ce7`, `80a87e34`, `1ac09759`, `a371b402`, `05e8453d`, `cd8f96ba`, `98892db9`, `52e58bd6`, `e7b37987`,
`811f6004`, `4014a007` (v0), `2a249385`, `d86c9577` : **31 à compléter**.

Alertes de la page à cocher : `5eec6d7d` (« Relier une courbe à sa fonction de référence ») **sans point** ; blocs
`associer` et `ranger` non dessinés par la page (5 fiches), à voir dans l'aperçu.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-seconde-reference-composition.py`](../../wip/questions/series-seconde-reference-composition.py)
(28 séries + 1 de Préparation, 174 + 7 questions comptées par script). Page à cocher, composition en tête puis une
fiche par modèle publié retenu (41) : https://claude.ai/artifact/58hMkE4WYvTr3afSabAyVs

| Partie                          | Groupe                                              | Notion                            | Types                                 |
| ------------------------------- | --------------------------------------------------- | --------------------------------- | ------------------------------------- |
| Fonction carré                  | Fonction carré : courbe, signe, variations          | Fonction carré                    | Cours · Démonstrations · Applications |
| Fonction carré                  | x² = k et x² < k                                    | x² = k, x² < k                    | Méthodes · Applications               |
| Fonction carré                  | —                                                   | Fonction carré                    | Bilan (10)                            |
| Fonction inverse                | Fonction inverse : courbe, signe, variations        | Fonction inverse                  | Cours · Démonstrations · Applications |
| Fonction inverse                | 1/x = k et 1/x < k                                  | 1/x = k, 1/x < k                  | Méthodes · Applications               |
| Fonction inverse                | —                                                   | Fonction inverse                  | Bilan (8)                             |
| Fonction valeur absolue         | Fonction valeur absolue : courbe, signe, variations | Fonction valeur absolue           | Cours · Applications                  |
| Fonction valeur absolue         | \|x\| = k et \|x\| < k                              | équations et inéquations          | Applications                          |
| Fonction valeur absolue         | —                                                   | Fonction valeur absolue           | Bilan (7)                             |
| Fonctions racine carrée et cube | Fonction racine carrée                              | Fonction racine carrée            | Cours · Applications                  |
| Fonctions racine carrée et cube | Fonction cube                                       | Fonction cube                     | Cours · Applications                  |
| Fonctions racine carrée et cube | Pour aller plus loin                                | Fonction racine carrée            | Applications (hors bilan)             |
| Fonctions racine carrée et cube | —                                                   | Fonctions                         | Bilan (10)                            |
| Comparer et modéliser           | Signe et comparaison des images                     | Généralités sur les fonctions     | Cours · Méthodes · Applications       |
| Comparer et modéliser           | Se ramener à une fonction de référence              | équations et inéquations f(x) = k | Applications · Problèmes              |
| Comparer et modéliser           | —                                                   | Généralités sur les fonctions     | Bilan (10)                            |

**17 modèles à écrire** : 6 cartes (carré ; inverse ; valeur absolue ; racine carrée ; cube ; répertoire des courbes et
comparaison des images), 5 vrai/faux (carré ; inverse ; racine carrée ; cube ; comparer), 3 Méthodes (x² = k ; 1/x =
k ; comparer f(a) et f(b)), A2 (1/x = k algébriquement), A3 (|x| = k algébriquement), P1 (modéliser avec une fonction
de référence). Préparation : « Carrés, racines carrées et inverses (4e, 3e) » (7 questions). Aucun emprunt à un autre
niveau dans les séries (pas de `niveauxAcceptes`).

### Questions posées à David

1. Cinq parties, une par fonction (carré ; inverse ; valeur absolue ; racine carrée et cube) puis « Comparer et
   modéliser » ? Recommandation : oui (le BO laisse étudier chaque fonction « au moment le plus opportun »). Autre
   choix : deux parties, « courbes, signe, variations » et « f(x) = k, f(x) < k », toutes fonctions mêlées.
2. Préparation : une série « Carrés, racines carrées et inverses (4e, 3e) », `niveauxPreparation: ["4", "3"]` ?
   Recommandation : oui.
3. « Pour aller plus loin » de la partie 4 (4014a007, relier les courbes de la racine carrée et du carré) en
   Applications, hors bilan ? Recommandation : oui.

**Réponse de David (2026-12-15)** : « je valide » : composition et trois recommandations (cinq parties ; Préparation
« Carrés, racines carrées et inverses (4e, 3e) » avec `niveauxPreparation: ["4", "3"]` ; « Pour aller plus loin » en
Applications, hors bilan).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-15)

Tous `grades: ['2']`, un point chacun, **sur le nœud du modèle ou sur sa notion** (`node_id` des points lu en prod).
Titres sur la règle des Cours de 2de ; aucun déjà en prod (vérifié le 2026-12-15 : voisins « La fonction carré »,
« La fonction inverse »… sans « Cours : »). Cartes, vrai/faux et choix simples : pas d'erreur prévue (cases écrites par
l'auteur, outil n° 124), le piège de chaque option dans la correction. A2, A3, P1 : trois erreurs prévues par case
d'écriture, parcourues sur les tirages. Contenu : celui de la composition validée.

| N   | Série                            | Titre proposé                                       | Forme                | Point | Nœud                           |
| --- | -------------------------------- | --------------------------------------------------- | -------------------- | ----- | ------------------------------ |
| C1  | Carré : courbe… · Cours          | Cours : la fonction carré                           | carte                | 2-334 | carré › définition et courbe   |
| C2  | Carré : courbe… · Cours          | Cours : la fonction carré, vrai ou faux             | vrai/faux, 5 var.    | 2-355 | carré › variations             |
| M1  | x² = k · Méthodes                | Méthode : x² = k ou x² < k, que faire ?             | choix simple, 5 var. | 2-463 | carré › x² = k, x² < k         |
| C3  | Inverse : courbe… · Cours        | Cours : la fonction inverse                         | carte                | 2-335 | inverse › définition et courbe |
| C4  | Inverse : courbe… · Cours        | Cours : la fonction inverse, vrai ou faux           | vrai/faux, 5 var.    | 2-335 | inverse › définition et courbe |
| M2  | 1/x = k · Méthodes               | Méthode : 1/x = k ou 1/x < k, que faire ?           | choix simple, 5 var. | 2-466 | inverse › 1/x = k, 1/x < k     |
| A2  | 1/x = k · Applications           | Résoudre 1/x = k par le calcul                      | saisie, 3 var.       | 2-464 | inverse › 1/x = k, 1/x < k     |
| C5  | Valeur absolue : courbe… · Cours | Cours : la fonction valeur absolue                  | carte                | 2-333 | valeur absolue › courbe        |
| A3  | \|x\| = k · Applications         | Résoudre \|x\| = k par le calcul                    | saisie, 3 var.       | 2-458 | valeur absolue › équations…    |
| C6  | Racine carrée · Cours            | Cours : la fonction racine carrée                   | carte                | 2-467 | racine › √x = k, √x < k        |
| C7  | Racine carrée · Cours            | Cours : la fonction racine carrée, vrai ou faux     | vrai/faux, 5 var.    | 2-469 | racine › √x = k, √x < k        |
| C8  | Cube · Cours                     | Cours : la fonction cube                            | carte                | 2-470 | cube › x³ = k, x³ < k          |
| C9  | Cube · Cours                     | Cours : la fonction cube, vrai ou faux              | vrai/faux, 5 var.    | 2-472 | cube › x³ = k, x³ < k          |
| C10 | Signe et comparaison · Cours     | Cours : le répertoire des courbes de référence      | carte                | 2-356 | Généralités › variations       |
| C11 | Signe et comparaison · Cours     | Cours : comparer des images, vrai ou faux           | vrai/faux, 5 var.    | 2-356 | Généralités › variations       |
| M3  | Signe et comparaison · Méthodes  | Méthode : comparer f(a) et f(b), que regarder ?     | choix simple, 5 var. | 2-356 | Généralités › variations       |
| P1  | Se ramener à… · Problèmes        | Problème : modéliser avec une fonction de référence | saisie, 4 var.       | 2-495 | Généralités › f(x) = k         |

Points hors du chapitre : P1 sur 2-495 (« modéliser par des fonctions », ch. 2), seul point de modélisation, sur la
notion « Généralités sur les fonctions » de son nœud. C6 et C8 sur un point d'équation : le BO ne donne ni définition
ni courbe de la racine carrée et du cube. C5 rangé sous « valeur absolue › courbe » (nœud vide), point 2-333 sur la
notion. `5eec6d7d` (« Relier une courbe à sa fonction de référence »), publié sans point : relié à 2-329 par la
migration de rangement (David, 2026-12-15).

**Erreurs prévues de 31 modèles publiés** (`export-question-templates.ts`, puis `update-published-questions.ts
--publier` lancé par David) : confirmés par `question:specs` le 2026-12-15 (variations depuis 0 ; `70828a15` et
`0cecc7f2` déjà complets). Trois par case d'écriture, parcourues sur les tirages ; un avertissement gardé seulement avec
sa raison écrite ici. Lots confiés par partie à des agents `pedagogy-expert`. Pistes :

| Modèle   | Variations      | Pistes d'erreurs                                                                                 |
| -------- | --------------- | ------------------------------------------------------------------------------------------------ |
| 602bd8d7 | v1, v2          | −a² ; 2a ; décimal : 0,3² = 0,9, signe gardé                                                     |
| a1cd5403 | v0 à v2         | intervalles échangés ; ℝ ; bornes ouvertes ; minimum et abscisse échangés                        |
| 71c7933f | v2 (case 2)     | −a ; 0 ; a²                                                                                      |
| a3f25691 | v0              | b − a ; a − b ; b² + a² (démonstration, hors bilan)                                              |
| d28706b9 | v0              | x + 1 ; 1 − x ; x                                                                                |
| 9c4f6b4f | v0, v1          | {r} seul ; {k} ; {−k ; k} ; ∅ ↔ {0}                                                              |
| 08c059b8 | v0, v1          | ]−∞ ; r[ ; entre ↔ en dehors ; crochets ; ∅ ↔ ℝ                                                  |
| 37f39db3 | v0, v1          | solution positive seule ; p²/q² non racinés ; décimal : 0,12 pour √1,44                          |
| 8bc8159f | v0 à v3         | ]−∞ ; n[ ; entre ↔ en dehors ; crochets ; ∅ ↔ ℝ ; ℝ \ {0} ↔ {0}                                  |
| 1048e462 | v1, v2          | ℝ ; ]0 ; +∞[ ; −q/p (opposé) ; p/q (même nombre)                                                 |
| b0a94f05 | v0              | b − a ; 1/(a − b) ; a + b (démonstration, hors bilan)                                            |
| 60207cfd | v0              | {k} ; {−1/k} ; {−r ; r}                                                                          |
| 2d4c0b35 | v0, v1          | branche négative oubliée ; 0 gardé ; sens inversé                                                |
| 214f91c0 | v0, v1          | même chose, algébriquement ; k au lieu de 1/k                                                    |
| b44e582b | v2              | −a ; 0 ; a²                                                                                      |
| 23908ef7 | v1              | ℝ ; ]0 ; +∞[ ; ℝ⁺                                                                                |
| 752c6c5e | v0 à v2         | comme a1cd5403                                                                                   |
| b807cc6c | v0, v1          | {k} seul ; {−k ; k} pour k < 0 ; ∅ ↔ {0}                                                         |
| cbf00ce7 | v0, v1          | ]−∞ ; k[ ; entre ↔ en dehors ; crochets ; ∅ ↔ ℝ                                                  |
| 80a87e34 | v0 à v2         | comme cbf00ce7 ; {0} ↔ ℝ \ {0}                                                                   |
| 1ac09759 | v0, v1          | {√k} ; {k} ; {−k² ; k²} ; {0} ↔ ∅                                                                |
| a371b402 | v0, v1          | ]−∞ ; k²[ (sans x ⩾ 0) ; [0 ; k[ ; ∅ ↔ [0 ; +∞[                                                  |
| 05e8453d | v0 à v3         | {√k} ; {2k} ; {k} ; {k²} pour k < 0                                                              |
| cd8f96ba | v0 à v3         | ]−∞ ; k²[ ; [0 ; k[ ; sens inversé ; ∅ ↔ [0 ; +∞[                                                |
| 98892db9 | v0              | {k} ; {k/3} ; {−r ; r}                                                                           |
| 52e58bd6 | v0              | ]−∞ ; k[ ; sens inversé ; ]−r ; r[                                                               |
| e7b37987 | v0 à v2         | {k/3} ; {−r ; r} ; √k ; décimal : 0,02 pour 0,008                                                |
| 811f6004 | v0, v1          | ]−∞ ; k[ ; sens inversé ; ]−r ; r[                                                               |
| 4014a007 | v0 (deux cases) | coordonnées non échangées ; (−a ; a²) ; (a ; −a²)                                                |
| 2a249385 | v0 à v3         | k − c non divisé ; solution positive seule ; a/(k + c) ; (k − c)/a non élevé au carré ou au cube |
| d86c9577 | v0 à v2         | comme 2a249385, et sens inversé                                                                  |

Pas de migration de déplacement : aucun modèle du chapitre rangé sous un autre chapitre. La migration de rangement de
la PR du lot range les 17 neufs (question d'accès : aucune, seul le rangement de modèles change).

## Journal

- 2026-12-15 : chapitre retrouvé, 34 points relevés, ~60 modèles lus ; découpage et composition publiés sur une seule
  page.
- 2026-12-15 : composition et trois recommandations validées par David (« je valide ») ; 31 publiés à compléter
  confirmés par `question:specs` ; phase 0 du lot proposée (17 neufs, 31 publiés).
- 2026-12-15 : phase 0 validée par David (« oui »), avec le lien de `5eec6d7d` à 2-329. Worktree
  `../ubumaths-wt-series-seconde-reference` ouvert ; 31 publiés exportés dans `scripts/questions/2-series-reference-publies/`,
  lot `series-2de-reference` inscrit dans `update-published-questions.ts` ; quatre agents `pedagogy-expert` (C1–C11 ;
  M1–M3, A2, A3, P1 ; publiés carré et inverse ; publiés valeur absolue, racine, cube, comparer).
- 2026-12-15 : lot écrit par les quatre agents, relu. **17 neufs** (`series-seconde-reference-cours.py` : C1–C11 ;
  `series-seconde-reference.py` : M1–M3, A2, A3, P1 → `scripts/questions/2-series-reference/`) : specs vertes, aucun
  avertissement ; A2, A3, P1 : 3 erreurs par case, 134 tirages parcourus, 0 collision (arête 6 retirée de P1 v2). Écarts :
  C3, exemple réécrit (« 1/(−1) = −1 < 1/1 = 1, l'ordre est conservé ») ; A2 v2 tire k = 0 ou un décimal négatif ; A3 v2
  (k = 0) : ∅, ℝ, [0 ; +∞[ (les deux dernières faibles) ; P1 v1 « en m minutes au plus ». Simulation `create-questions` :
  17 à créer, 0 en base. **31 publiés** (`series-seconde-reference-publies-a.py` : carré, inverse ;
  `-publies-b.py` : valeur absolue, racine, cube, comparer → `scripts/questions/2-series-reference-publies/`, lot
  `series-2de-reference`) : `--tirages` 0 collision ; seuls `expectedErrors` et les specs ajoutées changent (contrôle par
  script contre l'export) ; simulation : 31 cibles, 298 preuves rouges, aucun refus. Avertissements gardés, avec raison :
  `a1cd5403` v2 et `752c6c5e` v2 (minimum et abscisse valent 0 tous deux : aucune erreur d'élève ne se prévoit) ;
  `37f39db3` v2, hors des séries (écartée par `variations`). Écarts aux pistes : `b0a94f05` 1/(a − b) remplacé par 0
  (la case est un numérateur) ; `4014a007` troisième erreur = symétrie par rapport à y = −x ; quelques erreurs ajoutées
  (« k pris positif », crochets, signe).
- 2026-12-15 : essai en base locale sur une copie (scratchpad) : 17 brouillons créés, relance « 0 créés, 17 déjà en
  base ». Aperçu admin `pnpm voir --petit` de C10, A2, A3, P1, M1 : 0 erreur de console. Joués dans Chrome : A2
  (1/x = −4/7 : {−4/7} refusé avec son message, {−7/4} juste), A3 (|x| = 2/3 : {2/3} refusé avec son message,
  {−2/3 ; 2/3} juste), P1 v1 (60 km en 45 min au plus : ]0 ; 80] refusé, message de la fonction inverse ; [80 ; +∞[
  juste), M1 (x² < 16 : A refusé, B donnée juste). Sous l'erreur prévue, un second message générique (« La valeur de
  la borne est incorrecte. », « Il manque une partie de la réunion ») : V294 au registre. C10 sous WebKit : verso en
  miroir, déjà E108 ; recto correct sous Chrome.
- 2026-12-15 : PR #4120 mergée (CI : « Garde SECURITY DEFINER » rouge une fois, port 54322 pris sur la machine de la
  CI, vert à la relance du job).
- 2026-12-15 : `create-questions --publier` (David) : 17 brouillons en prod ; `update-published-questions --publier`
  (David) : 31 publiés complétés. `5eec6d7d` refusé par `migration-rangement.ts` (2-329 sur « signe », modèle sur la
  notion) : David choisit de le déplacer sous « signe » puis de le relier ; migration écrite à la main sur le modèle de
  `20261214113828`. `security-auditor` : aucun bloquant ; quatre remarques faibles sur le générateur et le modèle de
  migration → L199, C69.
- 2026-12-15 : PR #4124 mergée (CI : `deploy-prod.test.ts` hors délai une fois, vert à la relance). `db:migrate` non
  lancé : deux migrations de `series-3e-fonctions-affines` sont en attente aussi.
- 2026-12-15 : `db:migrate` lancé par David : les 4 migrations (dont les 2 de `series-3e-fonctions-affines`) en prod.
  Série de relecture des 31 publiés écrite, dans l'ordre des parties ; simulation verte.
- 2026-12-15 : série de relecture enregistrée en prod par David : `7bf25d64-17c2-4480-9308-f86365709495`.
- 2026-12-15 : #4131 mergée (série de relecture). Relecture validée par David (« je valide », en conversation ; aucun
  verdict en base) ; `publier-lot --publier` (David) : 17/17 publiés. Fichier des séries
  `scripts/series/chapitres/2-fonctions-de-reference.json`, écrit par
  `docs/wip/questions/series-seconde-reference-fichier.py` (29 séries, 181 questions). Simulation prod : un refus, titre
  « 2nde · Pour aller plus loin · Applications » déjà pris → titre avec la partie, comme le prévoit le skill ; puis 29
  prêtes. Essai local (chapitre d'essai dans « Seconde Locale », 17 neufs publiés en local) : 29 enregistrées,
  rattachées, publiées ; relance : 0 écriture ; page prof (`pnpm voir --ordi`) : Préparation dans sa section, cinq
  parties, groupes, bilans en fin de partie, « Non classé » vide, 0 erreur de console. `creer-series-chapitre
--publier` (David) : 29 enregistrées, 29 rattachées, 0 publication (0 chapitre lié) ; vérifié en prod (aucune sans
  notion ni partie, 1 en Préparation).
- 2026-12-15 : Préparations des années suivantes relues ; validé par David (« oui ») : 2 Cours du carré en tête de
  « 1ère Spé · Préparation · Fonction carré », 4 cartes (carré, inverse, racine carrée, cube) en tête de « Term Spé ·
  Préparation · Fonctions de référence » ; `--publier` par David, vérifié en prod. Rien à verser dans `docs/systeme/` ;
  aucun piège neuf pour le skill. Journal archivé.

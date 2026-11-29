---
title: Modèles « construis l'étape suivante » (bloc ```motif) pour 6-143, CM1-066, CM2-069
date: 2026-11-29
status: ouvert, lot écrit
---

# Chantier `motifs-construire`

## Reprendre ici

_Mis à jour le 2026-11-29, PR de rangement._

- **État** : #3391 mergée ; brouillons créés en prod par David (`557f32a9` CM1, `dcb448fb` CM2, `974dd27b` 6e). PR de rangement (JSON avec id, migration générée `20261129161339_questions_motifs_construire_rangement_tags.sql` + fixture) : test d'intégration vert.
- **Prochaine action** : PR de rangement mergée → `pnpm check:migrations --pr <n>` avant, puis `db:migrate` depuis le dépôt principal (`migration list --linked` d'abord) → vérifier nœud et tags en prod → relecture par David dans `/dev/modeles?titre=construire%20l'étape` → publication (`publier-lot.ts`, lancée par David).
- **En attente de David** : rien avant le merge de la PR de rangement ; ensuite la relecture.
- **Pièges en cours** : les 3 JSON avec id sont aussi modifiés (non commités) dans le dépôt principal, copie faite d'ici ; la règle de lot (gros lot, tout d'un coup, cf. mémoire « gros lots de modèles ») ; relecture dans `/dev/modeles` (série de relecture), pas la page à cocher seule.
- **Worktree / branche** : `../ubumaths-wt-motifs-construire-rangement`, `feat/motifs-construire-rangement`.

## Contexte

L'outil n° 72 est livré (#3354 jetons et allumettes, #3361 cubes ; journal
`docs/archive/wip/outil-motif-suivant-progress.md`, syntaxe dans `docs/systeme/ubumark.md` § Motif à
continuer, fiche `/aide-ecriture/blocs/motif`). Règle 5 d'`outils-lots.md` : les modèles qui s'en
servent reviennent aux sessions de contenu.

Modèles déjà là (aucun ne fait construire l'étape) :

- **6-143** (chantier `idees-6e-algebre`, archivé) : F6 b407006d « Motif répétitif », F8 048246da
  « Ce nombre est-il dans la suite ? », F7 39bafe0e « Motif évolutif : trouver la régularité ».
- **CM1-066** (`questions-cm1`, archivé, lignes 6t-7, 6t-8) : « Motif évolutif : les trois étapes
  suivantes », « Motif évolutif : choisir la règle ».
- **CM2-069** (`questions-cm2`, archivé, ligne 12-3) : « Motif évolutif : les étapes suivantes ».

Démarche : skill `couvrir-niveau` (brouillons en prod, nœud + tag par migration, relecture dans
`/dev/modeles`, publication).

## Relevé (2026-11-29)

MCP de prod refusé (jeton absent) : relevé fait sur les fichiers de `scripts/questions/`, qui portent
l'`id` des modèles créés. Nœud de tous : Algèbre > Premiers pas algébriques > suites de motifs.

| Point   | Modèle                                                   | Niveau | Ce que fait l'élève                   |
| ------- | -------------------------------------------------------- | ------ | ------------------------------------- |
| CM1-066 | `37dd213b` Motif évolutif : les trois étapes suivantes   | 1      | compte (3 cases : étapes 4, 5, 6)     |
| CM1-066 | `ac5fcd5c` Motif évolutif : choisir la règle             | 1      | choisit une phrase                    |
| CM2-069 | `4baa1364` Motif évolutif : les étapes suivantes         | 1      | compte (3 cases)                      |
| 6-143   | `39bafe0e` Motif évolutif : trouver la régularité        | 1      | compte, étape lointaine, quelle étape |
| 6-143   | `b407006d` Motif répétitif : la forme d'un rang lointain | 3      | frise répétitive                      |
| 6-143   | `048246da` Ce nombre est-il dans la suite ?              | 4      | suite de nombres                      |

Aucun ne fait **dessiner** l'étape suivante. Bornes : CM1-066 « nombre d'éléments aux trois étapes
suivantes ; règle exprimée à partir de l'étape précédente » ; CM2-069 et 6-143 sans borne propre.
Tous les motifs d'aujourd'hui sont des ` ```figure ` ; le bloc ` ```motif ` est sur une grille
carrée (pas de triangles d'allumettes), 8 jetons de large et 10 rangées au plus, 7 × 8 carrés
d'allumettes, 6 × 6 piles de 6 cubes.

## Phase 0 (proposée le 2026-11-29)

Trois **modèles neufs**, un par point (un modèle = un seul point), « Motif évolutif : construire
l'étape suivante ». Trois étapes dessinées, l'élève construit l'étape 4 dans la grille (une case).
Juste où qu'il la pose ; faux avec les messages du bloc (« Il manque 1 jeton. », « 2 allumettes de
trop. », « La bonne forme, mais tournée… », « Le bon nombre de jetons, mais pas la bonne forme. »).
Une case de geste n'a pas d'erreurs prévues (`couvrir-un-niveau.md` § 5) : les messages du bloc en
tiennent lieu. Un coup de pouce par variation (« Regarde ce qui change de l'étape 2 à l'étape 3. »,
puis précisé par motif), jamais l'étape. Corrigé : ce qu'on ajoute à chaque étape, puis l'étape 4.

### CM1-066, niveau 1 — le motif grandit dans un seul sens

- V1 **colonnes de 3 jetons** : 1, 2, 3 colonnes → 4 colonnes (12 jetons).
- V2 **escalier de jetons** : 1, 3, 6 → 10 (étape 3 ci-dessous ; l'élève ajoute une colonne de 4).
  ```
  . . o
  . o o
  o o o
  ```
- V3 **carrés d'allumettes accolés** : 1, 2, 3 carrés → 4 carrés (13 allumettes).
- V4 **escalier de cubes** : piles `1`, `1 2`, `1 2 3` → `1 2 3 4` (10 cubes).

Exemple d'élève (V3) : il pose 4 carrés séparés, chacun de ses 4 allumettes (16) → « 3 allumettes
de trop. » ; il en pose 12, oubliant le dernier côté → « Il manque 1 allumette. »

### CM2-069, niveau 1 — le motif grandit dans plusieurs sens

- V1 **croix de jetons** : 1, 5, 9 → 13 (bras de 3, 7 × 7). Le modèle de comptage part de 5 ; ici
  de 1, sinon l'étape 4 a 9 jetons de large (limite 8).
- V2 **L de jetons** : 3, 5, 7 → 9 (un jeton de plus à chaque bras).
- V3 **rectangle de jetons** : 1 × 2, 2 × 3, 3 × 4 → 4 × 5 (20 jetons ; l'ajout grandit).
- V4 **deux étages de carrés d'allumettes** : 1, 2, 3 carrés par étage → 4 (22 allumettes).
- V5 **mur de cubes** : `1`, `2 2`, `3 3 3` → `4 4 4 4` (plus large ET plus haut).

Exemple d'élève (V3) : il ajoute une seule colonne (3 × 5 = 15) → « Il manque 5 jetons. » ; il
pose 5 × 4 debout → « La bonne forme, mais tournée… ».

### 6-143, niveau 2 — repérer la structure

- V1 **carré creux de jetons** : bords de 3 × 3, 4 × 4, 5 × 5 (8, 12, 16) → 6 × 6 creux (20).
- V2 **croix en X** (diagonales) : 1, 5, 9 → 13 (7 × 7).
- V3 **escalier de carrés d'allumettes** : 1, 3, 6 carrés → 10 carrés (4 colonnes de 1 à 4).
- V4 **coin de cubes** : `1` ; `2 1 / 1 .` ; `3 2 1 / 2 1 . / 1 . .` → 4 × 4 en escalier (20 cubes).

Exemple d'élève (V1) : il remplit le carré 6 × 6 (36) → « 16 jetons de trop. » ; il construit
5 × 5 creux de nouveau → « Il manque 4 jetons. »

### Questions à David

- **Q1** — Trois modèles neufs (un par point), plutôt que des variations ajoutées aux modèles
  publiés ? (Reco : **neufs**. Les modèles publiés font compter en trois cases ; une variation
  « dessine l'étape 4 » demanderait autre chose, en une case, dans le même modèle.)
- **Q2** — Dessins **fixes** par variation (le bloc ne tire pas un motif au hasard ; seuls les
  cubes pourraient tirer des hauteurs) : un élève qui retombe sur une variation revoit le même
  motif. D'accord, avec 4 ou 5 variations par modèle ? (Reco : oui.)
- **Q3** — Niveaux : CM1 1, CM2 1 (comme les modèles du même point), 6e 2. D'accord ?
- **Q4** — Les motifs ci-dessus te vont-ils (à retirer, à changer, à ajouter) ?

Question d'accès de la migration (nœud + tag) : **personne ne gagne d'accès** ; trois modèles sont
rangés sous un nœud existant et tagués à un point existant, comme les lots précédents.
Livraison : un seul lot (13 variations), brouillons en prod, relecture dans `/dev/modeles`.

**Tranchée par David le 2026-11-29** (« je te suis ») : Q1 trois modèles neufs ; Q2 dessins fixes,
4 ou 5 variations ; Q3 niveaux CM1 1, CM2 1, 6e 2 ; Q4 motifs tels que proposés.

## Lot écrit (2026-11-29)

- Script `docs/wip/questions/motifs-construire.py` : les dessins sont calculés (jetons, carrés
  d'allumettes, hauteurs), les specs aussi (juste, juste décalée, étape 3 refaite, trois erreurs
  typiques, vide). Toutes les réponses fausses tiennent dans la grille de l'élève.
- Titre du CM2 changé en « Motif qui grandit dans plusieurs sens : construire l'étape suivante » :
  même titre et même niveau que le CM1 refusés par `create-questions` (homonyme).
- `create-questions` en simulation : 3 modèles, 91 specs, tout vert. Message de chaque réponse
  fausse relu (manque N, N de trop, tournée, pas la bonne forme) : tous ceux attendus. Seule
  surprise : CM1 V3 « 4 carrés en carré » (12 allumettes) reçoit « Il manque 1 allumette. »
  (le juge compte avant la forme), gardé.
- Base locale (copie du dossier, pour ne pas écrire d'id local dans les fichiers) : créés, vus
  dans `/dev/modeles?titre=construire l'étape` (13 variations dessinées, 0 erreur de console) ;
  alertes « sans point / sans nœud » seulement, levées par la migration.

## Brouillons et rangement (2026-11-29)

- David a lancé `create-questions --publier` : CM1 `557f32a9`, CM2 `dcb448fb`, 6e `974dd27b`.
- `migration-rangement.ts` : les trois → « Algèbre > Premiers pas algébriques > suites de motifs »,
  points CM1-066, CM2-069, 6-143. Test d'intégration (`migrations-rangement-tags`) vert.

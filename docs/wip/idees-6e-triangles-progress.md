# Chantier `idees-6e-triangles` — idées reprises d'ailleurs, rubrique « Triangles » de 6e

## Reprendre ici

_Mis à jour le 2026-11-29, après #3404._

- **État** : 10 variations EN PROD (#3404 mergée, `db:migrate` joué, vérifié : 4/5/7/12 variations) ; série de
  relecture `scripts/series/6-relecture-idees-6e-triangles-publies.json` (4 modèles) simulée, pas encore écrite ·
  **Prochaine action** : David publie la série (commande `!` avec le chemin absolu du worktree), commit de l'id,
  PR ; puis relecture par David dans `/dev/modeles`, lecture des verdicts « À revoir », corrections, levée des
  réservations (modèles et rubrique) · **En attente de David** : la commande `--publier` de la série, puis la
  relecture · **Pièges en cours** : croquis à main levée = `rendu: croquis` dans l'en-tête ; texte à
  `ancre="droite"` près du bord coupé · **Worktree / branche** : `ubumaths-wt-idees-6e-triangles-relecture` ·
  `feat/idees-6e-triangles-relecture`.

## Phase 0 (2026-11-29)

16 exercices lus : 5 ✅ (6G6A, 6G6A-3, 6G6A-5, 6G6A-9, 6G6C-1, la mesure de contrôle mise à part), 11 🟡
(voir le [relevé](idees-6e-triangles-releve.md)). Aucun modèle neuf : 10 variations ajoutées à 4 modèles publiés.
Question d'accès de la migration : **personne ne gagne d'accès**, on ajoute des variations à des modèles publiés
du prof.

### Fiches

- **F1 — Construire un triangle d'après sa nature** (3 variations ajoutées à f06e45e8, publié, 6-173). Chez eux
  (6G6A-1 cas 4, 6 et 7, 6G6A-2, 6G6A-4) : un croquis à main levée codé, l'élève déduit la longueur qui manque.
  Chez nous : rien en 6e (rectangles au CE2 et au CM seulement). Un croquis (`rendu="croquis"`, codes et longueurs)
  au-dessus de la figure à compléter, papier uni. (a) isocèle en $C$ : $[AB]$ de $a$ cm tracé ($a$ de 4 à 7),
  $BC = b$ cm ($b$ de 4 à 7, $2b > a$) : `triangle ABC : AC = b cm ; BC = b cm` ; (b) équilatéral de côté $[AB]$
  ($a$ de 4 à 7 cm) : `AC = a cm ; BC = a cm` ; (c) rectangle en $A$, $AB = a$ cm tracé, $AC = l$ cm (3 à 6) :
  `CAB = 90 ; AC = l cm`, angle droit codé sur le croquis. Erreurs : les messages du juge (« Ton côté [AC] mesure
  4 cm au lieu de 6 cm » quand on prend AB pour AC).
- **F2 — Un côté et deux angles adjacents, dont un obtus** (1 variation ajoutée à f06e45e8, 6-173). Chez eux
  (6G6A-6) : un angle de 90 à 140°. Chez nous : v3 n'a que des angles aigus (30 à 65°). (d) `triangle ABC :
CAB = a ; ABC = b`, l'obtus en $A$ ou en $B$ (95 à 120°), l'autre de 20 à 35°, leur somme au plus 145°. Erreur typique : la mauvaise
  graduation du rapporteur (message du juge).
- **F3 — La nature d'un triangle d'après deux de ses angles** (1 variation ajoutée à e4b77481, publié, 6-174).
  Chez eux (6G6D-1) : tableau, l'angle qui manque et une liste déroulante. Chez nous : v3 donne déjà les angles
  égaux. Deux mesures données, l'élève trouve la troisième et choisit : quelconque, rectangle, isocèle, rectangle
  et isocèle, équilatéral (cas : 90 et 35..55 ; 70 et 40 ; 60 et 60 ; 45 et 90 ; deux angles sans particularité).
  Case choix (la nature, un seul nom : le plus précis). Pas de deuxième case pour l'angle (une case par variation).
- **F4 — Le triangle rectangle : 45° et 90°** (2 variations ajoutées à e4b77481, 6-174). Chez eux (6G6D cas 4,
  6G6C) : rectangle isocèle ; « la somme des angles aigus d'un triangle rectangle est égale à 90° ». (e) triangle
  rectangle isocèle en $A$ (figure codée) : $\widehat{ABC}$ ? Saisie, 45. Erreurs prévues : 90 (« l'angle droit
  est en A, pas en B »), 60 (« 60°, c'est le triangle équilatéral »), 135 (« tu as retiré seulement l'angle droit :
  partage ce qui reste entre les deux angles égaux »). (f) « Dans un triangle rectangle, la somme des deux angles
  aigus vaut … » : 90°, 180°, 45°, ça dépend du triangle. Case choix.
- **F5 — Problèmes d'angles : un angle obtus, un angle double de l'autre** (2 variations ajoutées à 7a3e2bc9,
  publié, 6-176). Chez eux (6G6D cas 14 et 6 à 8) : un angle obtus et un aigu ; rectangle dont un angle aigu est
  le double, le quadruple ou le quintuple de l'autre. Chez nous : v1 donne deux angles aigus. (d) $\widehat{ABC}$
  de 95 à 130°, $\widehat{ACB}$ de 15 à 35° : $\widehat{BAC}$ ? Erreurs prévues : $180 - b$ (un angle oublié),
  $b + c$, $360 - b - c$. (e) rectangle en $A$, $\widehat{ABC}$ est le double (le quadruple, le quintuple) de
  $\widehat{ACB}$ : $\widehat{ACB}$ ? (30, 18, 15). Erreurs prévues : $90 / k$, $180 / (k + 1)$, $\widehat{ABC}$
  donné à la place. Saisie.
- **F6 — Le plus court chemin** (1 variation ajoutée à 4a86db27, publié, 6-160). Chez eux (6G6A-8) : quatre
  points alignés, un hors de la droite ; comparer $XY + YZ$ et $XZ$. Chez nous : v1 et v2 (C sur ou hors de
  [AB]), sans le « recul ». (d) figure (quatre points alignés de 1,8 à 3,2 cm d'écart, un point au-dessus) ;
  « Compare $XY + YZ$ et $XZ$ » : $<$, $=$, $>$ ; trois cas : Y entre X et Z (=), Y hors de la droite (>), Y
  aligné mais pas entre X et Z (>). Case choix. Le point 6-160 (définition de la distance) plutôt que 6-173 :
  rien n'y construit un triangle.
- **Rien** : 6G6A-9 et 6G6A (f06e45e8 v4, v5, v7, v8) ; 6G6C-1 (4e98c2d6 v2) ; 6G6A-3, 6G6A-5, 6G6A-7 pour la
  construction ; 6G6F-1 rectangle (0ecb0f0e k = 3).
- **Outils proposés** (à `outils-manquants.md` si David les veut) :
  - **O1 — Triangle rectangle dont l'hypoténuse est donnée** : `triangle ABC : CAB = 90 ; BC = 7 cm` (équerre en
    A, compas piqué en B ouvert sur la règle). 6G6A-1 cas 2 et 5, 6G6A-4. 6-173.
  - **O2 — Construire puis mesurer** : une longueur ou un angle de la figure de l'élève, tapé sous la figure
    (milieu M de [AB] puis [MC] ; les deux côtés qui restent ; le troisième angle). 6G6A-1 à -6. 6-173, 6-169.
  - **O3 — Enchaîner le triangle et son cercle circonscrit** dans une même figure (aujourd'hui
    `cercle_circonscrit` ne se mêle à aucune autre vérification). 6G6F, 6G6F-1. 6-207.

## Journal

- 2026-11-29 : rubrique réservée (e8e61c63ec), relevé et phase 0 écrits.
- 2026-11-29 : David valide toutes les fiches (« je valide »). Modèles réservés et outils 96 à 98 ajoutés
  (b86e26cbc9). Lot écrit. Écarts à la phase 0 : F2, angle obtus de 95 à 120° et l'autre de 20 à 35°, somme au plus
  145° (sinon C sort de la fenêtre) ; F1 a, isocèle avec b de 4 à 6 (à 7, C sort des deux côtés) ; F1 c, C toujours
  au-dessus ; F5 e, l'erreur « 180 ÷ 3 » vaut l'autre angle pour le double, remplacée par 90 (l'angle droit).
  Essai en base locale (copies « — essai »), vu dans l'aperçu : croquis passé en `rendu: croquis` dans l'en-tête,
  libellé coupé déplacé, case de F4 e mise dans une seule formule.
- 2026-11-29 : #3402 mergée (fichiers du lot seuls, CI verte).
- 2026-11-29 : migration de contenu fabriquée (`migration-contenu.ts`, relevé en prod : 4 migrés, 0 refusé). Test d'intégration `migrations-contenu-publie` vert (523), rouge sans le fichier de migration ; `security-auditor` : aucun finding bloquant (contenu attendu = md5 de la prod).
- 2026-11-29 : #3404 mergée, `db:migrate` joué (seule migration en attente), 4 modèles vérifiés en prod. Série de
  relecture des 4 modèles simulée.

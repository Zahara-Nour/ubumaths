# Chantier `idees-6e-symetrie` — idées reprises d'ailleurs, rubrique « Symétrie axiale » de 6e

## Reprendre ici

_Mis à jour le 2026-11-29, après #3389._

- **État** : migrations de rangement et de contenu jouées en prod (`db:migrate` du 2026-11-29) ; 4 brouillons
  (62f506d2, e9b966de, e781301f, 44b44f53) sur « Symétrie axiale », 6-180 ; 59694d66 publié à 5 variations ;
  aucun worktree · **Prochaine action** : lire les verdicts « À revoir » (`question_template_reviews`, `reviewed_at`
  du lot) et corriger ; puis `publier-lot.ts --dir scripts/questions/idees-6e-symetrie-neufs` en simulation, David
  `--publier` ; enfin rubrique « publiée » dans le tableau, réservation de 59694d66 levée, journal versé ·
  **En attente de David** : relecture dans `/dev/modeles?point=6-180` (4 brouillons + variations 4 et 5 de
  59694d66) · **Pièges en cours** : équerre dans une spec = `droite(A ; A + (−uy ; ux))` ; réponses d'un associer =
  positions affichées · **Worktree / branche** : aucun (à créer pour des corrections).

## Phase 0 (2026-11-29)

13 exercices lus : 1 ✅, 2 🟡, 10 ❌ (voir le relevé). Question d'accès de la migration : **personne ne gagne
d'accès**, on range des modèles du prof et on ajoute des variations à un modèle publié. Points : 6-179 (définition)
et 6-180 (propriétés, constructions) ; borne de 6-180 : supports quadrillé, pointé, uni, instruments imposés.
Nœud de rangement : « Symétrie axiale » (4ca0318e, sous Géométrie), celui des trois modèles de 6e.

Si tout est oui : **2 variations** ajoutées à 59694d66, **4 modèles neufs** (17 variations), **3 outils** à ajouter
à `outils-manquants.md`. Chaque variation : `testSpecs` (justes et erreurs typiques), erreurs prévues, coup de pouce.

### Variation d'un modèle publié

- **F1 — Construire le symétrique d'une figure : aide et figure coupée par l'axe** (2 variations ajoutées à
  59694d66, publié, 6-180, à réserver dans le tableau). Chez eux (6G7B-11, 6G7B-2) : aides au choix
  (perpendiculaires à (d) en pointillés, cercles centrés sur (d), quadrillage), figure de part et d'autre de l'axe
  (option de 6G7A et 6G7B-10). Chez nous : v1 quadrillage, v2 équerre et compas, v3 compas seul, figure toujours
  d'un seul côté. (d) papier uni, perpendiculaires à (d) par A, B, C tracées en pointillés, compas pour reporter
  (`symetrique A ; B ; C par d`, pour que les guides ne soient pas à transformer) ; (e) quadrillage, triangle que
  l'axe coupe (un sommet de l'autre côté). Erreurs prévues : messages du juge (figure glissée, axe oblique pris pour
  vertical, partie manquante).

### Modèles neufs

- **N1 — Placer les symétriques de points** (6 variations, 6-180). Chez eux : 6G7A (1 à 5 points, quatre aides),
  6G7B (numéro du symétrique sur un quadrillage numéroté), 6G7B-1 (papier quadrillé, légère pente), 6G7B-3 (papier
  uni, cible pour s'auto-corriger), 6G7B-4 (compléter un nuage de points). Chez nous : rien en 6e ne fait placer des
  symétriques de points ; `verifier: point A' = symetrie(A, d) ; …` les juge (messages « [AA'] doit être
  perpendiculaire à l'axe », « même distance de l'axe ») et, sur papier uni, refuse le point placé à l'œil. Placer
  vaut mieux qu'un numéro (6G7B) ; notre juge remplace la cible (6G7B-3). Variations : (a) quadrillage, axe
  horizontal ou vertical, 3 points A, B, C à 1 à 6 carreaux de l'axe, des deux côtés ; (b) quadrillage, axe sur une
  diagonale du quadrillage, 3 points ; (c) papier uni, axe oblique, perpendiculaires à (d) tracées en pointillés,
  2 points (compas) ; (d) papier uni, cercles en pointillés centrés sur (d) passant par A et B, 2 points (équerre) ;
  (e) papier uni, rien, 2 points, équerre et compas ; (f) quadrillage, compléter un ensemble de points non nommés
  pour que (d) en soit un axe de symétrie (3 ou 4 points manquants). Erreurs prévues : messages du juge.
- **N2 — Propriétés de la symétrie axiale** (4 variations, 6-180). Chez eux (6G7B-9, base 5G3B-2) : longueur d'un
  segment ; longueur parmi d'autres ; alignement ; mesure d'un angle. Chez nous : seulement en symétrie centrale
  (b05fcd29, 5e). Variations : (a) [A'B'] symétrique de [AB], AB = a cm (2 à 9, au mm) : longueur de [A'B'] ;
  (b) triangle DEF symétrique de ABC (noms sans primes, D image de A…), trois côtés donnés : longueur de EF ;
  (c) angle $\widehat{ABC} = g°$ (25 à 155) : mesure de $\widehat{DEF}$ ; (d) A, B, C alignés ou non, D, E, F leurs
  images : case choix avec la raison (« oui, la symétrie conserve l'alignement », « non… », « on ne peut pas
  savoir »), pas de Oui / Non nu. Erreurs prévues : la longueur d'un autre côté (mauvaise correspondance) ; le double
  de AB ; 180 − g ; « on ne peut pas savoir ».
- **N3 — Nommer l'image d'un segment, d'une droite, d'un angle** (3 variations, 6-180). Chez eux (6G7B-10) : 24
  points et leurs images, noms quelconques ; « quel est le symétrique du segment, de la droite, de la demi-droite, du
  triangle, de l'angle … ? », notation tapée. Chez nous : rien ; une notation tapée ($[EF]$ ou $[FE]$) se juge mal,
  d'où un bloc `associer` (objets → leurs images, un intrus). Variations : (a) segments et droites ; (b) demi-droites
  et angles (l'ordre compte : $[AB)$ → $[EF)$, intrus $[FE)$) ; (c) triangles et un angle (intrus : un sommet faux).
  Erreurs prévues : l'intrus (ordre inversé, sommet faux), un point pris pour son voisin.
- **N4 — Retrouver l'image d'une figure dans un pavage** (4 variations, 6-180). Chez eux : 6G7B-5, -6, -7 (pavages
  numérotés, triangles, carrés, hexagones…, numéro de l'image par (d1), (d2), (d3)), 6G7B-8 (suite de symétries
  dans un damier). Chez nous : rien ; case du numéro. Variations : (a) pavage carré numéroté, axe vertical ou
  horizontal ; (b) pavage carré, axe sur une diagonale ; (c) pavage de triangles équilatéraux ; (d) deux symétries
  de suite (image par (d1) puis par (d2)). Erreurs prévues : la case glissée au lieu de retournée ; l'image par
  l'autre axe ; (d) l'image après la première symétrie seulement.

### Outils (à ajouter à `docs/wip/outils-manquants.md`)

- **O1 — Image d'une droite, d'une demi-droite, d'un cercle** dans `symetrique par d` (6G7B-11) : le juge ne lit que
  les segments (`construction/symmetry.ts`). À ranger avec le n° 1 (contrôles de la figure à compléter).
- **O2 — Papier pointé triangulaire et hexagonal** (6G7B-4) : compléter le n° 30 (papier pointé, carré seulement
  aujourd'hui) ; le BO de 6e nomme le papier pointé.
- **O3 — Coder la construction d'un symétrique** (6G7B-1, -2 : « coder la figure ») : angle droit au pied de [AA']
  sur l'axe et marques égales sur ses deux moitiés ; nos codes (#3369) ne marquent que les côtés et les angles droits
  d'un polygone.

### Idées laissées

- 6G7B-3 (cible d'auto-correction) : notre juge corrige le placement, la cible ne sert plus (repris dans N1 e).
- 6G7B-2 (triangle sur quadrillage) : déjà 59694d66 v1.

## Lot écrit (2026-11-29)

Validation : « je valide » de David, page à cocher sans verdict : toutes les fiches telles qu'écrites.
Scripts : `docs/wip/questions/idees-6e-symetrie-neufs.py` (N1 à N4) et `idees-6e-symetrie-publies.py` (F1).
Niveaux dans le nœud (relevés en prod) : 6e déjà aux niveaux 1, 1, 3 → N1 niveau 2, N3 et N4 niveau 4, N2 niveau 5.

Écarts aux fiches et décisions d'écriture :

- F1 (d) : la variation garde l'outil Segment et le Compas, perpendiculaires `perpendiculaire(A, d)` en pointillés ;
  (e) : axe sur une diagonale du quadrillage (comme la v1 du modèle), trois configurations fixes.
- N1 : (a) et (b) tirées au hasard (axe vertical / horizontal, puis y = x / y = 10 − x) ; (c), (d), (e) trois
  configurations fixes sur papier uni, 2 points ; (d) cercles d'aide centrés sur d à 1,2 unité du pied de la
  perpendiculaire (un cercle de la figure est un trait construit : vérifié par les specs) ; (f) trois cas, 3 points
  à placer chacun (même en-tête de bloc, sinon la case n'est pas trouvée), points nommés et étiquetés (les messages
  du juge les nomment).
- N2 : erreurs prévues à 2 par case pour (a) et (b), 1 pour (c) (180 − g) : pas de troisième erreur réaliste
  inventée ; (d) choix à raison, ordre fixe.
- N3 : deux jeux de noms (k) ; les deux triangles tracés sur la figure ; intrus de (c) = l'angle de sommet
  l'image de B.
- N4 : (a) et (d) deux axes tracés (d verticale, d' horizontale), (b) les deux diagonales (numéros en haut des
  pièces, sinon barrés par les axes), (c) hexagone de 24 triangles, six configurations fixes (axe sur une ligne
  du pavage), erreur prévue = le demi-tour.

## Journal

- 2026-11-29 : rubrique choisie par David (Symétrie axiale, 6G7) ; réservation retenue pendant le `deploy:prod`
  (verrou « deploy »), faite après ; relevé et fiches de phase 0 écrits ; page à cocher publiée.
- 2026-11-29 : phase 0 validée ; 59694d66 réservé ; lot écrit, specs vertes, vu à l'écran en base locale ;
  outils O1 à O3 versés dans `outils-manquants.md`.
- 2026-11-29 : #3386 mergée (fichiers du lot) ; en attente du `create-questions --publier` de David.
- 2026-11-29 : `create-questions --publier` lancé par David ; ids commités ; migrations de rangement et de contenu
  générées ; `migrations-rangement-tags` et `migrations-contenu-publie` verts avec, rouges sans (rangement : 5
  échecs, tous sur elle ; contenu : la suite refuse de charger, fixture sans migration).
- 2026-11-29 : `security-auditor` : aucun finding bloquant (4 ids et 59694d66 seuls, ni policy ni grant ; anciennes
  variations 0 à 2 et 13 specs identiques en tête ; rollback comparé par script).
- 2026-11-29 : #3389 mergée ; seules en attente (`migration list --linked`) ; `db:migrate` ; vérifié au MCP : 4
  brouillons sur « Symétrie axiale » avec 6-180, 59694d66 publié à 5 variations. En attente de la relecture de David.

# Chantier « automatismes-lycee-fonctions » — automatismes officiels du lycée, bloc « fonctions et représentations »

> Quatrième bloc de la couverture des automatismes officiels de 2de, 1re et Tle, sur le modèle du bloc du calcul
> ([journal archivé](../archive/wip/automatismes-lycee-calcul/automatismes-lycee-calcul-progress.md)). Skill
> `automatismes` ; idées reprises d'ailleurs : rubrique « Fonctions et représentations » des automatismes de 1re
> (codes `1A-F`, 58 exercices), réservée le 2026-12-01 dans [idees-ailleurs-repartition.md](idees-ailleurs-repartition.md).

## Reprendre ici

_Mis à jour le 2026-12-01, après #3551._

- **État** : PR de référentiel #3551 mergée, migration `20261201100514` jouée en prod, vérifiée par MCP (36
  renvois : 6 points × 6 listes) ; worktree retiré · **Prochaine action** : gros lot de modèles (étape 5 de la
  skill `automatismes`), d'après les fiches validées (`automatismes-lycee-fonctions-fiches.md`), dans un worktree
  neuf `../ubumaths-wt-automatismes-lycee-fonctions-lot` · **En attente de David** : rien · **Pièges en cours** :
  `6897aa8b`, `9414e0a3`, `0d43f797`, `0612be84`, `15ddcc75` sont de 3e · **Worktree / branche** : aucun.

## 1. Cadrage

Celui des automatismes du lycée, déjà tranché : [couvrir-un-niveau.md § 3, « Automatismes du
lycée »](../pratiques/couvrir-un-niveau.md) (2de, 1re et Tle d'un coup ; ligne du BO par ligne ; verdicts ✅
renvoi / ⚙ point neuf / hors programme / rien ; un seul niveau par modèle ; un seul gros lot ; fiche
d'automatismes hors chantier). Rien n'est recopié ici.

## 2. Relevé

En cours (2026-12-01) : [automatismes-lycee-fonctions-releve.md](automatismes-lycee-fonctions-releve.md)
(brouillon : rapports bruts des agents pour les 58 exercices `1A-F01` à `1A-F08`).

Mis en forme le 2026-12-01, ligne du BO par ligne. Vérifiés en prod : `17809937` (5 var. : deux ou trois
antécédents, un seul ou aucun, nombre de solutions), `6897aa8b` (algébrique, 3e), `7efd2e76` (dont deux droites),
`718b7183`, `ddc60d24` (abscisses négatives et fractionnaires), `9414e0a3` (toutes les écritures de F07-1),
`6e074f0e`, `39154ac5`, `bcfbf5f8`, `2a98fb0b` (2-280, sept listes).

## 3. Structure tranchée (David, 2026-12-01, « je te suis »)

- **S1 — renvois** : 2-338, 2-453 (L4), 2-350, 2-473 (L5), 2-439, 2-442 (L7) dans les six listes de 1re et Tle
  (comme 2-336, 2-349 : 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP, T_TECHNO). Pas 2-313 (doublon par 1SPE-434),
  ni 2-441, ni 2-319. Question d'accès : à poser en phase 0.
- **S2 — modèles neufs** : N2 au-dessus ou en dessous (2-331), N3 famille d'une courbe (fonctions de
  référence), N4 signes de m et p. N1 « combiner deux images » devient des variations de `cc88ebd3` et
  `15ddcc75`.
- **S3 — F02-5** (image de −5/4 par un trinôme) : simple variation de `ddc60d24` (2-447 fait déjà calculer avec
  une abscisse fractionnaire, v3) ; aucun point ⚙ dans ce bloc (David, « je valide tout »).
- **S4 — lot** : 3 modèles neufs et environ 15 modèles publiés complétés.

## 4. Phase 0 (2026-12-01)

Page à cocher : <https://claude.ai/artifact/3R6gMxzSKUr6Lr2mHi6CR8> (base `verdicts`, une entrée par fiche) ;
copie : [automatismes-lycee-fonctions-fiches.md](automatismes-lycee-fonctions-fiches.md), générée avec la page
par `questions/automatismes-lycee-fonctions-fiches.py`. N1 au-dessus, sur ou en dessous (2-331, 3 var.) · N2
famille d'une courbe (2-327, 2 var.) · N3 signes de m et p (2-348, 3 var.) · P1 à P14 : 23 variations de 14
modèles publiés · R rien. Question d'accès : personne ne gagne d'accès (listes = contenu du BO, déjà publiques).
Vérifié en écrivant les fiches : `17809937` v2 couvre déjà « k au sommet », `5397c20f` v1 la parabole,
`f381c646` v2 « relier droites et équations » (F03-3, F03-4, F03-10).

Verdict de David (2026-12-01) : « je valide », les 18 fiches telles quelles, question d'accès comprise
(personne ne gagne d'accès). La base `verdicts` de la page est restée vide.

## 5. PR de référentiel (2026-12-01)

Migration `20261201100514_automatismes_lycee_fonctions_renvois.sql` : 2-338, 2-453, 2-350, 2-473, 2-439, 2-442
dans les six listes de 1re et Tle (36 lignes), gardes « présents, non archivés, sans référence », rollback en
commentaire. Prod relue par MCP avant : les six points actifs, 0 référence. Test
`automatismes-lycee-fonctions-renvois.test.ts` vu rouge sans l'`insert` (2 échecs), vert avec ; fixtures des
six seeds à jour, compteurs 1gen 155 → 161, ttechno 130 → 136. Bornes inchangées (rangées par point). Revues : `security-auditor` (Opus) et `code-reviewer`
(Sonnet), aucun finding.

PR #3551 mergée le 2026-12-01 ; `db:migrate` joué (seule migration en attente), 36 renvois vérifiés en prod par MCP.

## 6. Gros lot (2026-12-01)

- Worktree `../ubumaths-wt-automatismes-lycee-fonctions-lot`, branche `feat/automatismes-lycee-fonctions-lot`.
- Quatorze publiés réservés dans `idees-ailleurs-repartition.md` (390baca90b) et exportés de prod (lecture
  seule) : `scripts/questions/automatismes-lycee-fonctions-publies/`.
- Rangement des neufs (relevé MCP) : N1 (2-331) et N2 (2-327) sous « Fonctions > Généralités sur les fonctions >
  appartenance à une courbe » ; N3 (2-348) sous « Fonctions > Fonctions affines > variations et signe ».
- Quatre agents `pedagogy-expert` (Sonnet), un script chacun : `-neufs-a` (N1, N2), `-neufs-b` (N3),
  `-publies-a` (P1 à P7), `-publies-b` (P8 à P14).

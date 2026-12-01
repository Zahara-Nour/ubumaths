# Chantier « automatismes-lycee-evolutions » — automatismes officiels du lycée, bloc « évolutions et variations »

> Troisième bloc de la couverture des automatismes officiels de 2de, 1re et Tle, sur le modèle du bloc du calcul
> ([journal archivé](../archive/wip/automatismes-lycee-calcul/automatismes-lycee-calcul-progress.md)). Skill
> `automatismes` ; idées reprises d'ailleurs : rubrique « Évolutions et variations » des automatismes de 1re
> (codes `1A-E`, 22 exercices), réservée le 2026-12-01 dans [idees-ailleurs-repartition.md](idees-ailleurs-repartition.md).

## Reprendre ici

_Mis à jour le 2026-12-01, après #3520._

- **État** : phase 0 validée (10 fiches, § 4) ; renvois 2-366, 2-368, 2-478 en prod (#3520, `db:migrate` fait,
  vérifié par MCP) · **Prochaine action** : gros lot (étape 5 de la skill `automatismes`) dans un worktree neuf
  `../ubumaths-wt-automatismes-lycee-evolutions` sur `origin/main` : scripts
  `docs/wip/questions/automatismes-lycee-evolutions-*.py` d'après les fiches validées
  ([fiches](automatismes-lycee-evolutions-fiches.md)) · **En attente de David** : rien · **Pièges en cours** :
  aucun · **Worktree / branche** : aucun (celui de #3520 retiré).

## 1. Cadrage

Celui des automatismes du lycée, déjà tranché : [couvrir-un-niveau.md § 3, « Automatismes du
lycée »](../pratiques/couvrir-un-niveau.md) (2de, 1re et Tle d'un coup ; ligne du BO par ligne ; verdicts ✅
renvoi / ⚙ point neuf / hors programme / rien ; un seul niveau par modèle ; un seul gros lot ; fiche
d'automatismes hors chantier). Rien n'est recopié ici.

## 2. Relevé

Fait le 2026-12-01 : [automatismes-lycee-evolutions-releve.md](automatismes-lycee-evolutions-releve.md) (une ligne
de 2de, quatre de 1re ; 22 exercices de l'autre plateforme lus par 2 agents, verdicts décisifs relus dans le code).
Les cinq lignes ont des modèles publiés (18) ; 2-366, 2-368, 2-478 et 2-365 (2de) ne sont dans aucune liste.

Questions de structure posées à David (S1 renvois, S2 aucun point ⚙, S3 taille du lot).

## 3. Structure tranchée (David, 2026-12-01)

- **S1 — renvois** : 2-366 (coefficient multiplicateur) dans les sept listes (2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE,
  T_COMP, T_TECHNO) ; 2-368 (produit des coefficients) et 2-478 (inverse des coefficients) dans les six listes de
  1re et Tle. 2-365 (variation absolue) : rien. Question d'accès : personne ne lit rien de neuf.
- **S2 — aucun point ⚙** ; rien de hors programme.
- **S3 — lot** : 3 modèles neufs et environ 8 variations de publiés.

## 4. Phase 0 (2026-12-01)

Page à cocher : <https://claude.ai/artifact/9qVtRtvKsNjnV1u9KizctU> (base `verdicts`, une entrée par fiche) ;
copie : [automatismes-lycee-evolutions-fiches.md](automatismes-lycee-evolutions-fiches.md). N1 reconnaître les
calculs d'une valeur finale ou initiale (2-377, 4 var.) · N2 reconnaître le calcul de deux évolutions (2-378,
2 var.) · N3 plus haut, égal ou plus bas sans calcul (2-378, 3 var.) · P1 `ccb51039` (1) · P2 `c4372fd8` (1) ·
P3 `1c443c35` (1) · P4 `60fbf773` (2) · P5 `36abc642` (1) · P6 `7a763528` (1) · R rien.
**Verdict (David, 2026-12-01, « je valide »)** : les 10 fiches telles qu'écrites.

## 5. PR de référentiel (2026-12-01)

- Migration `20261201005115_automatismes_lycee_evolutions_renvois` : 2-366 dans les sept listes, 2-368 et 2-478
  dans les six listes de 1re et Tle (19 références) ; gardes (trois points présents, sans référence avant) ;
  rollback écrit.
- Test `automatismes-lycee-evolutions-renvois.test.ts` (7 cas) ; vu rouge en retirant T_TECHNO de 2-478 dans la
  migration (fichier restauré d'une copie). Migration inscrite dans `later-migrations.ts` ; fixtures des sept
  seeds de lycée complétées, comptes de 1gen (155) et ttechno (130). Aucun point neuf : bornes inchangées.
- Revues : `security-auditor` sans bloquant ni moyen (policies inchangées, lecture publique voulue : contenu du
  BO ; deux mineurs sans correction : `set local` sans effet sous `db push`, rollback qui efface aussi une
  référence ajoutée à la main plus tard, déjà dit dans la migration). `code-reviewer` sans défaut (fixtures,
  comptes 155 et 130, aucun autre test ne compte ces références ; `passe-points-lycee`, `scission`,
  `nettoyage-facettes` rejoués verts).

- #3520 mergée le 2026-12-01 (CI verte) ; `db:migrate` le même jour (seule migration en attente), vérifié par
  MCP : 2-366 dans sept listes, 2-368 et 2-478 dans six.

## 6. Gros lot (2026-12-01)

- Worktree `../ubumaths-wt-automatismes-lycee-evolutions`, branche `feat/automatismes-lycee-evolutions-lot`.
- Six publiés réservés dans `idees-ailleurs-repartition.md` (a5791c4ba8) et exportés de prod (lecture seule) :
  `scripts/questions/automatismes-lycee-evolutions-publies/` (ccb51039, c4372fd8, 1c443c35, 60fbf773, 36abc642,
  7a763528).
- Deux agents `pedagogy-expert` (Sonnet) : `-neufs.py` (N1 à N3) et `-publies.py` (P1 à P6).
